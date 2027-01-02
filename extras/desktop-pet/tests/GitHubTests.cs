// Offline tests. Every request goes through a local handler with fictional data.
using System;
using System.Collections.Generic;
using System.Linq;
using System.Net;
using System.Net.Http;
using System.Threading;
using System.Threading.Tasks;
using MergeWildPet;

static class GitHubTests
{
    static int checks;
    static void Check(bool condition, string message)
    {
        if (!condition) throw new Exception(message);
        ++checks;
    }

    sealed class Fake : HttpMessageHandler
    {
        public int Calls;
        public bool Offline;
        public string Run = "in_progress";
        public string Issues = "[{\"number\":3,\"status\":{\"name\":\"On track\"}}]";
        public string Pulls = "[{\"number\":2,\"state\":\"open\"},{\"number\":1,\"merged_at\":\"2026-01-01T00:00:00Z\"}]";
        public string Reviews = "[{\"id\":1,\"state\":\"APPROVED\",\"submitted_at\":\"2026-01-01T00:00:00Z\"}]";
        public int RunStatus = 200;
        public bool NoBudget;
        public int Attempt = 1;

        protected override Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancel)
        {
            Calls++;
            Check(request.Method == HttpMethod.Get && request.Headers.Authorization == null &&
                  !request.Headers.Contains("Cookie"), "anonymous GET only");
            string path = request.RequestUri.AbsoluteUri;
            const string root = "https://api.github.com/repos/coral/lagoon/";
            Check(path.StartsWith(root, StringComparison.Ordinal), "origin locked");
            if (Offline) throw new HttpRequestException("offline");
            string json;
            int code = 200;
            string endpoint = path.Substring(root.Length);
            if (endpoint == "actions/runs?per_page=1&branch=demo%2F%23%2B")
            {
                code = RunStatus;
                json = "{\"workflow_runs\":[{\"id\":65432109876,\"updated_at\":\"2026-01-02T00:00:03Z\"," +
                    "\"html_url\":\"https://unrelated.invalid/tip\",\"run_attempt\":" + Attempt +
                    ",\"status\":\"" + (Run == "in_progress" ? Run : "completed") +
                    "\",\"conclusion\":\"" + Run + "\"}]}";
            }
            else if (endpoint.StartsWith("issues?")) json = Issues;
            else if (endpoint.StartsWith("pulls?")) json = Pulls;
            else if (endpoint.StartsWith("pulls/2/reviews?")) json = Reviews;
            else throw new Exception("unexpected URL " + endpoint);
            var response = new HttpResponseMessage((HttpStatusCode)code) { Content = new StringContent(json) };
            var now = new DateTimeOffset(2026, 1, 2, 0, 0, 0, TimeSpan.Zero);
            response.Headers.Date = now;
            if (NoBudget)
            {
                response.Headers.Add("X-RateLimit-Remaining", "0");
                response.Headers.Add("X-RateLimit-Reset", (now.ToUnixTimeSeconds() + 1500).ToString());
            }
            if (code == 429) response.Headers.Add("Retry-After", "800");
            return Task.FromResult(response);
        }
    }

    static PollResult Read(RepoMonitor monitor)
    {
        return monitor.PollAsync(CancellationToken.None).GetAwaiter().GetResult();
    }

    public static void Main()
    {
        Check(RepoMonitor.ValidRepo("coral-lab/lagoon_2.1") && RepoMonitor.ValidRepo("a/.github"), "valid slug");
        foreach (var name in new [] {"", "x/..", "a/b/c", "a/b\n", "a/test#hash", "a/r?name", "evil.invalid/a", "file:///tmp"})
            Check(!RepoMonitor.ValidRepo(name), "invalid slug " + name);
        foreach (var name in new [] {"", "功能/试用-1", "demo/#+", "release.1_0"})
            Check(RepoMonitor.ValidBranch(name), "valid branch " + name);
        foreach (var name in new [] {"a?x=y", "../../..", "foo.lock", "feature//a", "/a", "-foo", "a/.", "hi\n"})
            Check(!RepoMonitor.ValidBranch(name), "invalid branch " + name);
        // Exercise production handler construction, but never send a network request.
        new RepoMonitor("coral/lagoon", "");
        var fake = new Fake();
        using (var http = new HttpClient(fake))
        {
            var monitor = new RepoMonitor("coral/lagoon","demo/#+",http);
            var first = Read(monitor);
            Check(first.Success && first.CiChecked && first.Ci.Kind == "running" && first.Events.Count == 1, "initial baseline");
            Check(first.Ci.Url == "https://github.com/coral/lagoon/actions/runs/65432109876", "safe CI link");
            Check(fake.Calls == 4 && Read(monitor).Events.Count == 0, "stable sample");
            fake.Issues = "[{\"number\":5,\"pull_request\":{}},{\"number\":4,\"created_at\":\"2026-01-02T00:00:02Z\"}]";
            fake.Pulls = "[{\"number\":1,\"merged_at\":\"2026-01-01T00:00:00Z\"},{\"number\":2,\"state\":\"open\"}," +
                "{\"number\":5,\"merged_at\":\"2026-01-02T00:00:04Z\"}]";
            fake.Reviews = "[{\"id\":6,\"state\":\"APPROVED\",\"submitted_at\":\"2026-01-02T00:00:05Z\"}," +
                "{\"id\":7,\"state\":\"APPROVED\",\"submitted_at\":\"2026-01-01T12:00:00Z\"}]";
            fake.Run = "failure";
            var second = Read(monitor);
            Check(second.Events.Select(n=>n.Kind).SequenceEqual(new[]{"approved","merged","failure","issue"}), "newest first");
            Check(second.Events[0].Url == "https://github.com/coral/lagoon/pull/2#pullrequestreview-6", "review link");
            Check(second.Events[1].Url.EndsWith("/pull/5") && second.Events[3].Url.EndsWith("/issues/4"), "record links");
            Check(Read(monitor).Events.Count == 0 && fake.Calls == 16, "no duplicated notices");
            fake.Attempt++;
            Check(Read(monitor).Events.Single().Kind == "failure", "retry of same run");
            fake.Run = "success";
            Check(Read(monitor).Events.Single().Kind == "success", "success");
            fake.Run = "cancelled";
            var cancelled = Read(monitor);
            Check(cancelled.CiChecked && cancelled.Ci == null, "cancelled is not failure");
            fake.RunStatus = 404;
            fake.Pulls = "not JSON";
            fake.Issues = "[{\"number\":6},{\"number\":6}]";
            var partial = Read(monitor);
            Check(partial.Success && !partial.CiChecked && partial.Events.Single().Kind == "issue" && partial.Status.Contains("部分"), "recoverable error");
            int count = fake.Calls;
            fake.RunStatus = 429;
            Check(Read(monitor).RetrySeconds >= 800 && fake.Calls == count+1, "retry-after");
            fake.RunStatus = 403;
            Check(Read(monitor).RetrySeconds >= 360 && fake.Calls == count+2, "bare forbidden");
            fake.NoBudget = true;
            Check(Read(monitor).RetrySeconds >= 1500 && fake.Calls == count+3, "limit reset");
            fake.Offline = true;
            Check(Read(monitor).RetrySeconds == 360 && Read(monitor).RetrySeconds == 720 && fake.Calls == count+5, "offline backoff");
            try
            {
                monitor.PollAsync(new CancellationToken(true)).GetAwaiter().GetResult();
                throw new Exception("cancelled monitor was polled");
            }
            catch (OperationCanceledException) { Check(fake.Calls == count+5, "cancel without I/O"); }
        }
        Console.WriteLine("GitHub offline checks passed ({0} assertions)", checks);
    }
}
