/* Shared by the standalone page and the Node exporter. No DOM or network required. */
(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.ReefCore = api;
})(globalThis, () => {
  'use strict';

  const MAX_PULLS = 10000;
  const LOGIN = /^[a-z\d](?:[a-z\d-]{0,38})(?:\[bot\])?$/i;
  const FILE_VERSION = 'mergereef/1';
  const COMMIT_VERSION = 'mergereef/commits/1';
  const FORK_VERSION = 'mergereef/forks/1';
  const STAR_VERSION = 'mergereef/stars/1';
  const FORMATS = { pulls: FILE_VERSION, commits: COMMIT_VERSION, forks: FORK_VERSION, stars: STAR_VERSION };

  class ReefError extends Error {
    constructor(code, detail) {
      super(code);
      this.name = 'ReefError';
      this.code = code;
      this.detail = detail;
    }
  }

  /** Only canonical GitHub names leave this boundary, never arbitrary URLs. */
  function slug(input) {
    const name = String(input ?? '').trim()
      .replace(/^https?:\/\/(?:www\.)?github\.com\//i, '')
      .replace(/\/$/, '').replace(/\.git$/i, '');
    const match = /^([a-z\d][a-z\d-]{0,38})\/([a-z\d_.-]{1,100})$/i.exec(name);
    if (!match || /^\.{1,2}$/.test(match[2])) throw new ReefError('invalidRepo');
    return name;
  }

  function plain(value, limit) {
    return typeof value === 'string'
      ? Array.from(value.replace(/[\x00-\x1f\x7f-\x9f\u202a-\u202e\u2066-\u2069]/g, ' ').trim())
        .slice(0, limit).join('') : '';
  }

  function identity(row, key, error) {
    const { author, bot } = row ?? {};
    const date = row?.[key];
    if (typeof author !== 'string' || !LOGIN.test(author) || typeof date !== 'string' ||
        !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,3})?Z$/.test(date) ||
        !Number.isFinite(Date.parse(date))) throw new ReefError(error);
    return { author, [key]: new Date(date).toISOString(), bot: bot === true || /\[bot\]$/i.test(author) };
  }

  function pull(row) {
    if (!Number.isSafeInteger(row?.number) || row.number < 1) throw new ReefError('invalidPull');
    return { number: row.number, title: plain(row.title, 180), ...identity(row, 'mergedAt', 'invalidPull') };
  }

  /** A snapshot contains only explicit, displayable merged PR fields. */
  function snapshot(repo, rows) {
    if (!Array.isArray(rows) || rows.length > MAX_PULLS) throw new ReefError('invalidFile');
    const seen = new Map();
    for (const row of rows) {
      const item = pull(row);
      if (!seen.has(item.number)) seen.set(item.number, item);
    }
    const pulls = [...seen.values()].sort((a, b) =>
      b.mergedAt.localeCompare(a.mergedAt) || b.number - a.number);
    return { format: FILE_VERSION, repo: slug(repo), pulls };
  }

  function parseFile(text) {
    let file;
    try { file = JSON.parse(text); } catch { throw new ReefError('invalidFile'); }
    let data;
    switch(file?.format) {
      case COMMIT_VERSION: data=commitSnapshot(file.repo,file.commits);break;
      case FORK_VERSION: data=forkSnapshot(file.repo,file.forks);break;
      case STAR_VERSION: data=starSnapshot(file.repo,file.stars);break;
      case FILE_VERSION: data=snapshot(file.repo,file.pulls);break;
      default: throw new ReefError('invalidFile');
    }
    // A fictional login must not turn into a real profile link on re-import.
    if(file.demo===true)data.demo=true;
    return data;
  }

  function fromGitHub(repo, items) {
    if (!Array.isArray(items)) throw new ReefError('badResponse');
    return snapshot(repo, items
      .filter(row => row?.state === 'closed' && row.merged_at && row.user?.login)
      .map(row => ({
        author: row.user.login, number: row.number, title: row.title,
        mergedAt: row.merged_at, bot: row.user.type === 'Bot'
      })));
  }

  /** Git authors can exist without a GitHub login. Never synthesize a profile URL. */
  function commitSnapshot(repo, rows) {
    if (!Array.isArray(rows) || rows.length > MAX_PULLS) throw new ReefError('invalidFile');
    const seen = new Map();
    for (const row of rows) {
      if (typeof row?.sha !== 'string' || !/^[0-9a-f]{40}$/i.test(row.sha)) {
        throw new ReefError('invalidCommit');
      }
      const person = identity(row, 'committedAt', 'invalidCommit');
      const sha = row.sha.toLowerCase();
      if (!seen.has(sha)) seen.set(sha, { sha, ...person, title: plain(row.title, 180), local: row.local === true });
    }
    const commits = [...seen.values()].sort((a, b) =>
      b.committedAt.localeCompare(a.committedAt) || b.sha.localeCompare(a.sha));
    return { format: COMMIT_VERSION, repo: slug(repo), commits };
  }

  function fromCommits(repo, items) {
    if (!Array.isArray(items)) throw new ReefError('badResponse');
    return commitSnapshot(repo, items.filter(item => item?.commit?.author).map(item => {
      const person = item.commit.author;
      const local = !item.author?.login;
      const name = plain(person.name, 80);
      // Do not copy emails, arbitrary display names, or full commit bodies into a snapshot.
      const unlinked = LOGIN.test(name) ? name : 'git-' + seed(name).toString(16);
      return {
        sha: item.sha, local, author: local ? unlinked : item.author.login,
        title: String(item.commit.message ?? '').split(/\r?\n/)[0],
        committedAt: item.commit.committer?.date || person.date, bot: item.author?.type === 'Bot'
      };
    }));
  }

  function forkSnapshot(repo, rows) {
    if (!Array.isArray(rows) || rows.length > MAX_PULLS) throw new ReefError('invalidFile');
    const seen = new Map();
    for (const row of rows) {
      const person = identity(row, 'createdAt', 'invalidFork');
      const fork = slug(row.fork);
      const key = fork.toLowerCase();
      if (key.split('/')[0] !== person.author.toLowerCase()) throw new ReefError('invalidFork');
      if (!seen.has(key)) seen.set(key, { fork, ...person });
    }
    const forks = [...seen.values()].sort((a,b) => b.createdAt.localeCompare(a.createdAt));
    return { format: FORK_VERSION, repo: slug(repo), forks };
  }

  function fromForks(repo, rows) {
    if (!Array.isArray(rows)) throw new ReefError('badResponse');
    return forkSnapshot(repo, rows.filter(row => row?.owner?.login && !row.private).map(row => ({
      author: row.owner.login, bot: row.owner.type === 'Bot', fork: row.full_name, createdAt: row.created_at
    })));
  }

  // Stars are an aggregate. No request for stargazer identities, even for a small count.
  function starSnapshot(repo, stars) {
    if (!Number.isSafeInteger(stars) || stars < 0) throw new ReefError('invalidStars');
    return { format: STAR_VERSION, repo: slug(repo), stars };
  }

  function kind(data) {
    return Object.keys(FORMATS).find(k => FORMATS[k] === data.format);
  }

  function records(data) {
    if (kind(data) === 'stars') return [];
    return data[kind(data)];
  }

  function clusters(stars) {
    const n = Math.min(stars, 15, Math.ceil(3*Math.log2(stars+1)));
    const base = Math.floor(stars/(n || 1));
    const extra = stars % (n || 1);
    return Array.from({ length:n }, (_, i) => {
      const start = 1 + i*base + Math.min(i,extra);
      const weight = base + Number(i<extra);
      const end = start + (weight-1);
      return { author: '★ ' + (weight === 1 ? start : start + '–' + end),
        seed: seed('star/' + i), star: true, weight, start, end, entries: [] };
    });
  }

  // An intentionally small non-cryptographic seed for reproducible sprites and paths.
  function seed(text) {
    let h = 2166136261;
    for (const letter of text.toLowerCase()) h = Math.imul(h ^ letter.charCodeAt(0), 16777619);
    return h >>> 0;
  }

  function school(data, includeBots = false) {
    if (kind(data) === 'stars') return clusters(data.stars);
    const groups = new Map();
    for (const entry of records(data)) {
      if (entry.bot && !includeBots) continue;
      const key = (entry.local ? 'git:' : '') + entry.author.toLowerCase();
      if (!groups.has(key)) {
        groups.set(key, { author: entry.author, local: Boolean(entry.local), seed: seed(key),
          bot: entry.bot, entries: [] });
      }
      groups.get(key).entries.push(entry);
    }
    return [...groups.values()];
  }

  function profile(person, demo=false) {
    if (demo || person.local || person.bot || person.star || !LOGIN.test(person.author)) return null;
    return 'https://github.com/' + person.author;
  }

  // PR numbers are allocated on submission within a repository. Merging
  // an older PR later must not bring it in front of a newer submission.
  // Return indices only: paging, credits and keyboard order stay unchanged.
  function paintOrder(people) {
    const ranks=people.map(p=>(p.merges??p.entries??[]).reduce(
      (max,row)=>Math.max(max,row.number??0),0));
    if(!ranks.some(Boolean))return null;
    return people.map((_,i)=>i).sort((a,b)=>ranks[a]-ranks[b]);
  }

  // The same short credit fits a hover card, SVG and GitHub's native image title.
  function credit(person) {
    const name=(person.local||person.star?'':'@')+person.author;
    const records=person.entries || [];
    const pulls=person.merges || records.filter(r=>r.number);
    const ids=pulls.slice(0,3).map(r=>'#'+r.number).join(' ');
    const count=pulls.length;
    const detail=count ? 'PR '+ids+(count>3?' +'+(count-3):'')
      : records[0]?.sha ? 'Commit '+records[0].sha.slice(0,7) : '';
    return {name,detail,count,latest:pulls[0]||records[0]};
  }

  return { FILE_VERSION, COMMIT_VERSION, FORK_VERSION, STAR_VERSION, MAX_PULLS, ReefError, slug, profile,
    snapshot, parseFile, fromGitHub, commitSnapshot, fromCommits, records, school, seed, credit,
    kind, forkSnapshot, fromForks, starSnapshot, paintOrder };
});
