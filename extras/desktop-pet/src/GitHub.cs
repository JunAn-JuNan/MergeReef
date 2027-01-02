using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using System.Net;
using System.Net.Http;
using System.Text.RegularExpressions;
using System.Threading;
using System.Threading.Tasks;
using System.Web.Script.Serialization;

namespace MergeWildPet
{
    internal sealed class Notice
    {
        public string Kind, Text, Url;
        internal DateTimeOffset At;
    }

    internal sealed class PollResult
    {
        public string Status;
        public bool Success;
        public bool CiChecked;
        public int RetrySeconds;
        public Notice Ci;
        public List<Notice> Events = new List<Notice>();
    }

    // One anonymous, in-memory session per repository. Changing repositories
    // starts a fresh baseline. Nothing in a response is treated as a URL.
    internal sealed class RepoMonitor
    {
        readonly string api, web, runs;
        readonly HttpClient client;
        readonly SemaphoreSlim gate = new SemaphoreSlim(1, 1);
        readonly HashSet<long> merged = new HashSet<long>(), approved = new HashSet<long>();
        long? issueWatermark;
        DateTimeOffset? since;
        string lastRun;
        int failures;

        public static bool ValidRepo(string value)
        {
            return value != null && Regex.IsMatch(value,
                @"\A[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/(?!\.{1,2}\z)[A-Za-z0-9_.-]{1,100}\z");
        }

        public static bool ValidBranch(string value)
        {
            if (String.IsNullOrEmpty(value)) return true;
            if (!Regex.IsMatch(value, @"\A[\p{L}\p{M}\p{Nd}._+@/#-]{1,160}\z") ||
                value[0] == '-' || value == "@" || value.Contains("..") || value.EndsWith(".")) return false;
            return value.Split('/').All(s => s.Length > 0 && s[0] != '.' &&
                !s.EndsWith(".lock", StringComparison.OrdinalIgnoreCase));
        }

        static readonly Lazy<HttpClient> Shared = new Lazy<HttpClient>(() => {
            var handler = new HttpClientHandler {
                AllowAutoRedirect = false, UseCookies = false, UseDefaultCredentials = false,
                AutomaticDecompression = DecompressionMethods.GZip | DecompressionMethods.Deflate,
                SslProtocols = System.Security.Authentication.SslProtocols.Tls12
            };
            return new HttpClient(handler) { Timeout = TimeSpan.FromSeconds(12), MaxResponseContentBufferSize = 4194304 };
        });

        public RepoMonitor(string repo, string branch) : this(repo, branch, Shared.Value) {}

        internal RepoMonitor(string repo, string branch, HttpClient http)
        {
            if (!ValidRepo(repo) || !ValidBranch(branch)) throw new ArgumentException("仓库或分支格式无效");
            client = http;
            api = "https://api.github.com/repos/" + repo;
            web = "https://github.com/" + repo;
            runs = "/actions/runs?per_page=1" +
                (String.IsNullOrEmpty(branch) ? "" : "&branch=" + Uri.EscapeDataString(branch));
        }

        // Keep only the fields necessary for deduplication, state and local links.
        // Some fields have incompatible shapes across GitHub endpoints.
        // In particular, issue status can be an object while CI status is text.
        sealed class RunPage { public Run[] workflow_runs { get; set; } }
        sealed class Run
        {
            public long id { get; set; }
            public int run_attempt { get; set; }
            public string status { get; set; }
            public string conclusion { get; set; }
            public string updated_at { get; set; }
        }
        sealed class Issue
        {
            public long number { get; set; }
            public string created_at { get; set; }
            public object pull_request { get; set; }
        }
        sealed class Pull
        {
            public long number { get; set; }
            public string state { get; set; }
            public string merged_at { get; set; }
        }
        sealed class Review
        {
            public long id { get; set; }
            public string state { get; set; }
            public string submitted_at { get; set; }
        }

        sealed class Round
        {
            public readonly PollResult Result = new PollResult();
            public DateTimeOffset ServerTime;
            public string Error;
            public bool Stop;
        }

        static DateTimeOffset Time(string stamp)
        {
            DateTimeOffset time;
            return DateTimeOffset.TryParse(stamp, CultureInfo.InvariantCulture, DateTimeStyles.AssumeUniversal,
                out time) ? time : DateTimeOffset.MinValue;
        }

        static void CheckLimit(HttpResponseMessage response, Round round)
        {
            var headers = response.Headers;
            IEnumerable<string> values;
            bool hasBudgetHeader = headers.TryGetValues("X-RateLimit-Remaining", out values);
            bool exhausted = hasBudgetHeader && values.FirstOrDefault() == "0";
            // A restricted endpoint with available quota need not stop the
            // other feeds. A bare 403 may be a secondary rate limit.
            bool limited = (int)response.StatusCode == 429 ||
                (!hasBudgetHeader && response.StatusCode == HttpStatusCode.Forbidden);
            if (!exhausted && !limited && headers.RetryAfter == null) return;
            double seconds = 0;
            if (headers.RetryAfter != null)
            {
                var delay = headers.RetryAfter.Delta ?? (headers.RetryAfter.Date.Value - round.ServerTime);
                seconds = delay.TotalSeconds;
            }
            long reset;
            if (exhausted && headers.TryGetValues("X-RateLimit-Reset", out values) &&
                Int64.TryParse(values.FirstOrDefault(), out reset))
                seconds = Math.Max(seconds, reset - round.ServerTime.ToUnixTimeSeconds());
            round.Result.RetrySeconds = seconds > 0 ? (int)Math.Min(86400, Math.Ceiling(seconds) + 2) : 3600;
            round.Error = "GitHub 请求受限，稍后重试";
            round.Stop = true;
        }

        async Task<T> Read<T>(string path, Round round, CancellationToken cancel) where T : class
        {
            if (round.Stop) return null;
            try
            {
                using (var request = new HttpRequestMessage(HttpMethod.Get, api + path))
                {
                    request.Headers.UserAgent.ParseAdd("MergeWildPet/0.1");
                    request.Headers.Accept.ParseAdd("application/vnd.github+json");
                    using (var response = await client.SendAsync(request, cancel).ConfigureAwait(false))
                    {
                        round.ServerTime = response.Headers.Date ?? DateTimeOffset.UtcNow;
                        CheckLimit(response, round);
                        if (!response.IsSuccessStatusCode)
                        {
                            if (!round.Stop)
                                round.Error = response.StatusCode == HttpStatusCode.NotFound ?
                                    "仓库或部分数据不可见" : "GitHub 返回 " + (int)response.StatusCode;
                            return null;
                        }
                        var text = await response.Content.ReadAsStringAsync().ConfigureAwait(false);
                        cancel.ThrowIfCancellationRequested();
                        var serializer = new JavaScriptSerializer { MaxJsonLength = 4194304, RecursionLimit = 48 };
                        T parsed = serializer.Deserialize<T>(text);
                        if (parsed == null) throw new FormatException();
                        return parsed;
                    }
                }
            }
            catch (OperationCanceledException)
            {
                cancel.ThrowIfCancellationRequested();
                round.Error = "GitHub 请求超时";
                round.Stop = true;
            }
            catch (HttpRequestException)
            {
                round.Error = "暂时连不上 GitHub";
                round.Stop = true;
            }
            catch (Exception ex)
            {
                if (!(ex is ArgumentException || ex is InvalidOperationException || ex is FormatException ||
                    ex is OverflowException || ex is InvalidCastException || ex is MissingMethodException)) throw;
                round.Error = "部分数据格式异常";
            }
            return null;
        }

        void ReadCi(RunPage page, Round round)
        {
            if (page == null) return;
            if (page.workflow_runs == null) { round.Error = "运行记录格式异常"; return; }
            var run = page.workflow_runs.FirstOrDefault();
            if (run == null) { round.Result.CiChecked = round.Result.Success = true; return; }
            if (run.id <= 0 || String.IsNullOrEmpty(run.status)) { round.Error = "运行记录格式异常"; return; }
            round.Result.CiChecked = round.Result.Success = true;
            string kind, text;
            if (run.status != "completed") { kind = "running"; text = "CI 正在运行"; }
            else if (run.conclusion == "success") { kind = "success"; text = "CI 已通过"; }
            else if (new[] {"failure","timed_out","startup_failure","action_required"}.Contains(run.conclusion))
                { kind = "failure"; text = "CI 需要检查"; }
            else return; // Cancelled, skipped and neutral outcomes are not failures.
            string key = run.id + "/" + run.run_attempt + "/" + kind;
            var ci = new Notice { Kind = kind, Text = text, At = Time(run.updated_at), Url = web + "/actions/runs/" + run.id };
            round.Result.Ci = ci;
            if (key != lastRun) round.Result.Events.Add(ci);
            lastRun = key;
        }

        async Task<PollResult> Check(CancellationToken cancel)
        {
            var round = new Round();
            var result = round.Result;
            ReadCi(await Read<RunPage>(runs, round, cancel).ConfigureAwait(false), round);
            // Issues share a number sequence with PRs. An edited old issue
            // cannot become a fresh notification through a changed title.
            var issues = await Read<Issue[]>("/issues?state=all&sort=created&direction=desc&per_page=30",
                round, cancel).ConfigureAwait(false);
            if (issues != null)
            {
                result.Success = true;
                long highest = issueWatermark ?? 0;
                foreach (var item in issues.Where(x => x != null && x.number > 0).OrderBy(x => x.number))
                {
                    if (item.number <= highest) continue;
                    highest = item.number;
                    if (issueWatermark.HasValue && item.pull_request == null)
                        result.Events.Add(new Notice {Kind="issue", Text="新 Issue #" + item.number,
                            Url=web + "/issues/" + item.number, At=Time(item.created_at)});
                }
                issueWatermark = highest;
            }
            var pulls = await Read<Pull[]>("/pulls?state=all&sort=updated&direction=desc&per_page=10",
                round, cancel).ConfigureAwait(false);
            if (pulls != null)
            {
                result.Success = true;
                bool first = !since.HasValue;
                if (first) since = round.ServerTime;
                foreach (var item in pulls.Where(x=>x!=null && x.number>0 && x.merged_at!=null))
                {
                    var time = Time(item.merged_at);
                    if (merged.Add(item.number) && !first && time > since.Value)
                        result.Events.Add(new Notice {Kind="merged", Text="PR #" + item.number + " 已合并",
                            Url=web + "/pull/" + item.number, At=time});
                }
                // One active PR keeps this poll within four public requests.
                var open = pulls.FirstOrDefault(x=>x!=null && x.number>0 && x.state=="open");
                if (open != null)
                {
                    var reviews = await Read<Review[]>("/pulls/" + open.number + "/reviews?per_page=100",
                        round, cancel).ConfigureAwait(false);
                    if (reviews != null)
                    {
                        foreach (var review in reviews.Where(x=>x!=null && x.id>0 && x.state=="APPROVED"))
                        {
                            var time = Time(review.submitted_at);
                            if (approved.Add(review.id) && !first && time > since.Value)
                                result.Events.Add(new Notice {Kind="approved", Text="PR #" + open.number + " 获批准",
                                    Url=web + "/pull/" + open.number + "#pullrequestreview-" + review.id, At=time});
                        }
                    }
                }
            }
            cancel.ThrowIfCancellationRequested();
            result.Events = result.Events.OrderByDescending(n=>n.At).ToList();
            if (result.Success) failures = 0;
            else if (!round.Stop || result.RetrySeconds == 0)
                result.RetrySeconds = 360 << Math.Min(failures++, 3);
            result.Status = round.Error != null ? (result.Success ? "部分更新 · " : "") + round.Error :
                result.Ci != null ? result.Ci.Text : "暂无 CI 动态";
            return result;
        }

        public async Task<PollResult> PollAsync(CancellationToken cancel)
        {
            await gate.WaitAsync(cancel).ConfigureAwait(false);
            try { return await Check(cancel).ConfigureAwait(false); }
            finally { gate.Release(); }
        }
    }
}
