/* Read-only GitHub REST adapter. The browser never needs a token. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./core.js'));
  else root.ReefGitHub = factory(root.ReefCore);
})(globalThis, core => {
  'use strict';
  const PAGE_SIZE = 100;
  const MAX_PAGES = 10;

  function pageLimit({ pages = 1 }) {
    if (!Number.isInteger(pages) || pages < 1 || pages > MAX_PAGES) {
      throw new core.ReefError('invalidPages');
    }
    return pages;
  }

  async function read(repo, path, { signal, request = globalThis.fetch, timeout = 20000 }) {
    if (signal?.aborted) throw new core.ReefError('cancelled');
    const controller = new AbortController();
    const cancel = () => controller.abort();
    signal?.addEventListener('abort', cancel, { once: true });
    const timer = setTimeout(cancel, timeout);
    try {
      const response = await request('https://api.github.com/repos/' + repo + path, {
        signal: controller.signal, credentials: 'omit', referrerPolicy: 'no-referrer',
        headers: { Accept: 'application/vnd.github+json' }
      });
      if (response.status === 404) throw new core.ReefError('notFound');
      if (response.status === 409 && path.startsWith('/commits?')) return { rows: [], hasMore: false };
      if (response.status === 409 && path.startsWith('/compare/')) throw new core.ReefError('noHistory');
      if (response.status === 429 || response.status === 403) {
        throw new core.ReefError('limited', response.headers.get('x-ratelimit-reset'));
      }
      if (!response.ok) throw new core.ReefError('badResponse', response.status);
      const rows = await response.json();
      controller.signal.throwIfAborted();
      return { rows, hasMore: /rel="next"/.test(response.headers.get('link') || '') };
    } catch (err) {
      if (signal?.aborted) throw new core.ReefError('cancelled');
      if (controller.signal.aborted) throw new core.ReefError('timeout');
      if (err instanceof core.ReefError) throw err;
      throw new core.ReefError(err instanceof SyntaxError ? 'badResponse' : 'network');
    } finally {
      clearTimeout(timer);
      signal?.removeEventListener('abort', cancel);
    }
  }

  // Rebuild each path locally. A pagination Link is only a hint to continue.
  async function list(repo, mode, pages, options, consume) {
    const endpoint = {
      commits: '/commits?per_page=' + PAGE_SIZE,
      forks: '/forks?sort=newest&per_page=' + PAGE_SIZE,
      pulls: '/pulls?state=closed&per_page=' + PAGE_SIZE + '&sort=updated&direction=desc'
    }[mode];
    let scanned = 0, hasMore = false;
    for (let page = 1; page <= pages; page++) {
      const result = await read(repo, endpoint + '&page=' + page, options);
      if (!Array.isArray(result.rows)) throw new core.ReefError('badResponse');
      scanned += result.rows.length;
      consume(result.rows);
      hasMore = result.hasMore;
      if (!hasMore) break;
    }
    return { scanned, hasMore };
  }

  async function load(input, options = {}) {
    const { mode = 'pulls' } = options;
    if (!['pulls', 'commits', 'forks', 'stars'].includes(mode)) throw new core.ReefError('invalidMode');
    const pages = pageLimit(options);
    const repo = core.slug(input);
    if (mode === 'stars') {
      const { rows } = await read(repo, '', options);
      return { data: core.starSnapshot(repo, rows?.stargazers_count), scanned: 1, hasMore: false };
    }
    // GitHub orders by updated_at, not merged_at. Filter after pagination.
    const records = [];
    const normalize = { pulls: core.fromGitHub, commits: core.fromCommits, forks: core.fromForks }[mode];
    const { scanned, hasMore } = await list(repo, mode, pages, options, rows => {
      records.push(...core.records(normalize(repo, rows)));
    });
    const pack = { pulls: core.snapshot, commits: core.commitSnapshot, forks: core.forkSnapshot }[mode];
    return { data: pack(repo, records), scanned, hasMore };
  }

  async function reef(repo, options = {}) {
    if (options.mode && options.mode !== 'auto') return load(repo, options);
    const result = await load(repo, { ...options, mode: 'pulls' });
    if (core.school(result.data, options.bots).length) return result;
    const commits = await load(repo, { ...options, mode: 'commits' });
    return { ...commits, fallback: true, checked: result.scanned };
  }

  function branch(value) {
    // A compare ref is one path component, including any slashes in its name.
    if (typeof value !== 'string' || !value || /[\s:\x00-\x1f\x7f]|\.\./.test(value)) {
      throw new core.ReefError('badResponse');
    }
    return value;
  }

  function world(row) {
    if (row?.private !== false || (row.visibility && row.visibility !== 'public')) return null;
    const repo = core.slug(row.full_name);
    const owner = row.owner?.login;
    if (repo !== row.full_name ||
        (row.owner && (typeof owner !== 'string' || owner.toLowerCase() !== repo.split('/')[0].toLowerCase()))) {
      throw new core.ReefError('badResponse');
    }
    const createdAt = row.created_at ?? null;
    if (createdAt !== null && (typeof createdAt !== 'string' || !Number.isFinite(Date.parse(createdAt)))) {
      throw new core.ReefError('badResponse');
    }
    return { repo, branch: branch(row.default_branch), createdAt };
  }

  // Only the selected repository, its immediate parent and its direct children.
  // "source" can identify a more distant ancestor in a multi-level fork network.
  async function worlds(input, options = {}) {
    const pages = pageLimit(options);
    const { rows } = await read(core.slug(input), '', options);
    const home = world(rows);
    if (!home) throw new core.ReefError('notFound');
    const parent = rows.fork ? world(rows.parent) : null;
    const forks = [];
    const seen = new Set([home.repo.toLowerCase(), parent?.repo.toLowerCase()]);
    if (rows.forks_count === 0) return { home, parent, forks, hasMore: false };
    const { hasMore } = await list(home.repo, 'forks', pages, options, items => {
      for (const item of items) {
        const fork = world(item);
        if (!fork || item.fork === false || seen.has(fork.repo.toLowerCase())) continue;
        seen.add(fork.repo.toLowerCase());
        forks.push(fork);
      }
    });
    return { home, parent, forks, hasMore };
  }

  // A compare response contains only head-side commits. Do not estimate these
  // from timestamps: a fork also carries older commits copied from upstream.
  function difference(fork, payload, upstream = fork) {
    const { ahead_by: ahead, behind_by: behind, commits, merge_base_commit: ancestor, base_commit: tip } = payload ?? {};
    if (![ahead, behind].every(n => Number.isSafeInteger(n) && n >= 0) ||
        !Array.isArray(commits) || commits.length > ahead) throw new core.ReefError('badResponse');
    if (!ancestor) throw new core.ReefError('noHistory');
    const sha = row => {
      if (typeof row?.sha !== 'string' || !/^[a-f0-9]{40}$/i.test(row.sha)) throw new core.ReefError('badResponse');
      return row.sha.toLowerCase();
    };
    const base = sha(ancestor);
    const upstreamHead = tip ? sha(tip) : null;
    const inherited = new Set([base, upstreamHead]);
    if (commits.some(row => inherited.has(sha(row)))) throw new core.ReefError('badResponse');
    const data = core.fromCommits(fork.repo, commits);
    const common = ancestor.commit?.author ? core.fromCommits(upstream.repo, [ancestor]) : null;
    const forkHead = ahead === 0 ? base : commits.length === ahead ? sha(commits.at(-1)) : null;
    return { ahead, behind, base, common, upstreamHead, forkHead, data, truncated: data.commits.length < ahead };
  }

  async function compare(upstream, fork, options = {}) {
    const repo = core.slug(upstream.repo);
    const owner = core.slug(fork.repo).split('/')[0];
    const ref = name => encodeURIComponent(branch(name));
    // GitHub resolves owner:branch in the same fork network, even after a rename.
    // One unpaged response is bounded to 250 commits; ahead_by is the full count.
    const path = '/compare/' + ref(upstream.branch) + '...' + owner + ':' + ref(fork.branch);
    const { rows } = await read(repo, path, options);
    return difference(fork, rows, upstream);
  }

  return { load, reef, worlds, compare, difference, PAGE_SIZE, MAX_PAGES };
});
