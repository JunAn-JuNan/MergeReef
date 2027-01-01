'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const core = require('../src/core.js');
const { worlds, compare, difference } = require('../src/github.js');

const upstream = { repo: 'garden/waves', branch: 'main' };
const fork = { repo: 'kelp/renamed', branch: 'drift' };
const date = '2026-09-23T10:00:00Z';
const info = (full_name, extra = {}) => ({
  full_name, owner: { login: full_name.split('/')[0] }, created_at: date,
  private: false, fork: true, default_branch: 'main', ...extra
});
const commit = (n, login) => ({
  sha: n.toString(16).padStart(40, '0'),
  author: login ? { login, type: login.endsWith('[bot]') ? 'Bot' : 'User' } : null,
  commit: { author: { name: 'iris', date, email: 'iris@example.org' }, message: 'Waves\n\nHidden body' }
});
const base = commit(1, 'sprout');
const history = (commits, behind = 0) => ({
  ahead_by: commits.length, behind_by: behind, commits,
  merge_base_commit: base, base_commit: behind ? commit(99, 'reed') : base
});

test('worlds use the immediate public parent and direct children, even after a rename', async () => {
  const calls = [];
  const request = async (url, opts) => {
    calls.push([url, opts]);
    if (calls.length === 1) return Response.json(info('garden/waves', {
      parent: info('delta/waves'), source: info('origin/seed'), forks_count: 2
    }));
    if (calls.length === 2) return Response.json([
      info('kelp/renamed', { default_branch: 'drift' }),
      info('hidden/waves', { private: true }), info('lab/waves', { visibility: 'internal' })
    ], { headers: { Link: '<https://example.org/ignored>; rel="next"' } });
    return Response.json([info('Kelp/renamed'), info('clover/waves')]);
  };
  const result = await worlds('garden/old', { request, pages: 4 });
  assert.deepEqual(result.home, { ...upstream, createdAt: date });
  assert.equal(result.parent.repo, 'delta/waves');
  assert.deepEqual(result.forks, [
    { ...fork, createdAt: date }, { repo: 'clover/waves', branch: 'main', createdAt: date }
  ]);
  assert.equal(result.hasMore, false);
  assert.deepEqual(calls.map(([url]) => url), [
    'https://api.github.com/repos/garden/old',
    'https://api.github.com/repos/garden/waves/forks?sort=newest&per_page=100&page=1',
    'https://api.github.com/repos/garden/waves/forks?sort=newest&per_page=100&page=2'
  ]);
  for (const [, opts] of calls) {
    assert.equal(opts.credentials, 'omit');
    assert.equal(opts.referrerPolicy, 'no-referrer');
    assert.equal(opts.headers.Authorization, undefined);
  }
});

test('world discovery stops at the page budget and skips empty and private repositories', async () => {
  let calls = 0;
  const request = async () => ++calls === 1 ? Response.json(info(upstream.repo)) :
    Response.json([info(fork.repo)], { headers: { Link: '<more>; rel="next"' } });
  assert.equal((await worlds(upstream.repo, { request })).hasMore, true);
  assert.equal(calls, 2);
  const empty = await worlds(upstream.repo, { request: async () => {
    calls++;
    return Response.json(info(upstream.repo, { parent: info('hidden/seed', { private: true }), forks_count: 0 }));
  } });
  assert.equal(calls, 3);
  assert.equal(empty.parent, null);
  assert.deepEqual(empty.forks, []);
  assert.equal(empty.hasMore, false);
  await assert.rejects(worlds(upstream.repo, { pages: 11, request }), { code: 'invalidPages' });
  await assert.rejects(worlds(upstream.repo, {
    request: async () => Response.json(info(upstream.repo, { private: true }))
  }), { code: 'notFound' });
  assert.equal(calls, 3);
});

test('a fresh fork and a behind-only fork have no independent commits or invented owner credits', () => {
  for (const behind of [0, 45]) {
    const result = difference(fork, history([], behind), upstream);
    assert.deepEqual([result.ahead, result.behind, result.base, result.forkHead], [0, behind, base.sha, base.sha]);
    assert.deepEqual(core.school(result.data), []);
    assert.equal(result.common.repo, upstream.repo);
    assert.equal(result.common.commits[0].author, 'sprout');
    assert.equal(result.truncated, false);
  }
});

test('fork-only commits come from compare, including linked, unlinked and bot identities', async () => {
  const rows = [commit(2, 'iris'), commit(3), commit(4, 'test[bot]')];
  const calls = [];
  const request = async url => {
    calls.push(url);
    return Response.json(history(rows, 12));
  };
  const result = await compare({ ...upstream, branch: 'work/夏' }, { ...fork, branch: 'fix/#5+7' }, { request });
  assert.deepEqual(calls, ['https://api.github.com/repos/garden/waves/compare/work%2F%E5%A4%8F...kelp:fix%2F%235%2B7']);
  assert.deepEqual([result.ahead, result.behind, result.upstreamHead, result.forkHead], [3, 12, commit(99).sha, rows[2].sha]);
  assert.equal(result.data.repo, fork.repo);
  assert.equal(result.truncated, false);
  assert.equal(core.school(result.data, true).length, 3);
  const authors = core.school(result.data);
  assert.equal(authors.length, 2);
  assert.equal(core.profile(authors.find(person => person.local)), null);
  assert.equal(core.profile(authors.find(person => !person.local)), 'https://github.com/iris');
  assert.doesNotMatch(JSON.stringify(result), /example\.org|Hidden body/);
});

test('truncated histories retain full counts and do not fabricate a tip or additional authors', () => {
  const commits = Array.from({ length: 250 }, (_, i) => commit(i + 2, 'fin'));
  const result = difference(fork, {
    ...history(commits), merge_base_commit: { sha: base.sha }, ahead_by: 998
  });
  assert.equal(result.truncated, true);
  assert.equal(result.common, null);
  assert.equal(result.forkHead, null);
  assert.equal(result.ahead, 998);
  assert.equal(result.data.commits.length, 250);
  assert.equal(core.school(result.data).length, 1);
});

test('invalid refs, counts, ancestors and inherited commits cannot produce a comparison', async () => {
  for (const branch of ['', 'main...wrong', 'other:branch']) {
    await assert.rejects(compare(upstream, { ...fork, branch }, { request: async () => assert.fail() }),
      { code: 'badResponse' });
  }
  for (const extra of [{ ahead_by: -1 }, { behind_by: '0' }, { merge_base_commit: { sha: 'bad' } }, history([base])]) {
    assert.throws(() => difference(fork, { ...history([]), ...extra }), { code: 'badResponse' });
  }
  assert.throws(() => difference(fork, { ...history([]), merge_base_commit: null }), { code: 'noHistory' });
});

test('compare reports unavailable history, rate limits, timeouts and cancellation distinctly', async () => {
  for (const [status, code] of [[403, 'limited'], [404, 'notFound'], [409, 'noHistory'], [429, 'limited']]) {
    await assert.rejects(compare(upstream, fork, { request: async () => new Response(null, { status }) }), { code });
  }
  const request = (_, { signal }) => new Promise((_, reject) => signal.addEventListener('abort', () => reject(new Error())));
  await assert.rejects(compare(upstream, fork, { request, timeout: 5 }), { code: 'timeout' });
  const controller = new AbortController();
  const waiting = compare(upstream, fork, { request, signal: controller.signal });
  controller.abort();
  await assert.rejects(waiting, { code: 'cancelled' });
});
