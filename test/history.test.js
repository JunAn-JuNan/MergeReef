'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const history = require('../src/history.js');
const { collect } = require('../scripts/archive.js');
const repo = 'reef/lab';
const pr = n => ({ number:n, mergedAt:new Date(Date.UTC(2025,7,1,0,n)).toISOString(),
  author:{login:'puff-'+n}, title:'not kept' });

test('late merges, sparse issue numbers and repeated API records never move existing shells', () => {
  const nodes = [pr(99999),pr(1),pr(12),pr(13),pr(13)];
  const a = history.open(history.pack(repo,nodes));
  const b = history.open(history.pack(repo,[pr(5),...nodes.reverse()]));
  assert.equal(a.rows.length,4);
  assert.equal(a.shelves.size,3);
  for (const {number,shelf,slot,gift} of a.rows) {
    assert.equal(b.find(number).shelf,shelf);
    assert.equal(b.find(number).slot,slot);
    assert.equal(b.find(number).gift,gift);
  }
  assert.equal(a.find(12).slot,11);
  assert.equal(a.find(13).slot,0);
  assert.equal(a.find(99999).shelf,8334);
  assert.deepEqual(a.page(4),[]);
});

test('deleted users keep a place and the archive omits titles or bodies', () => {
  const a = history.pack(repo,[{...pr(7),author:null},{...pr(9),author:{login:'bot',__typename:'Bot'}}]);
  assert.ok(!JSON.stringify(a).includes('not kept'));
  const loaded = history.open(JSON.parse(JSON.stringify(a)));
  assert.equal(loaded.find(7).author,null);
  assert.equal(loaded.find(9).bot,true);
  assert.throws(()=>history.pack(repo,[pr(1),{...pr(2),number:1}]),{code:'conflict'});
  assert.throws(()=>history.open({...a,rows:[a.rows[0],a.rows[0]]}));
});

test('published residents survive the sample limit without adding bots or deleted authors',()=>{
  const old={...pr(1),author:{login:'Old'}};
  const archive=history.pack(repo,[old,...Array.from({length:1001},(_,i)=>pr(i+2)),
    {...pr(1003),author:{login:'Puff-2'}},{...pr(1004),author:null},
    {...pr(1005),author:{login:'helper[bot]'}},{...pr(1006),author:{login:'app',__typename:'Bot'}}]);
  const authors=history.byAuthor(archive);
  assert.equal(authors.size,1002);
  assert.equal(authors.values().next().value.author,'Puff-2');
  assert.equal(authors.get('old').rows[0],archive.rows[0]);
  assert.equal(history.asSample(archive,10).pulls.some(r=>r.author==='Old'),false);
  const people=history.asSample(archive,1,false).pulls;
  assert.equal(people.length,100);
  assert.ok(people.every(row=>!row.bot));
  assert.deepEqual(history.asSample(authors.get('old')).pulls.map(r=>r.number),[1]);
  assert.deepEqual(history.asSample(authors.get('puff-2')).pulls.map(r=>r.number),[1003,2]);
  assert.equal(history.open(archive).rows.length,1006);
});

test('1,000 PRs and 10,000 PRs fit with no duplicate addresses, at most 12 per shelf', () => {
  for (const n of [1000,10000]) {
    const a = history.pack(repo,Array.from({length:n},(_,i)=>pr(i+1)));
    const map = history.open(a);
    assert.equal(map.rows.length,n);
    assert.equal(new Set(map.rows.map(r=>r.shelf+'/'+r.slot)).size,n);
    assert.ok([...map.shelves.values()].every(list=>list.length<=12));
    assert.ok(Buffer.byteLength(JSON.stringify(a))<n*60);
  }
});

test('archive generation traverses all pages, fails closed on missing rows, changes and private data', () => {
  const result = (numbers,next=null) => ({ nameWithOwner:repo, isPrivate:false,
    pullRequests:{totalCount:3,nodes:numbers.map(pr),pageInfo:{endCursor:next,hasNextPage:!!next}} });
  assert.equal(collect(repo,(_,cursor)=>cursor?result([2,3]):result([1],'A')).rows.length,3);
  assert.throws(()=>collect(repo,()=>result([1,2])),/Incomplete/);
  assert.throws(()=>collect(repo,()=>result([1,2],'A')),/pagination/);
  assert.throws(()=>collect(repo,()=>({...result([]),isPrivate:true})),/public/);
  assert.throws(()=>collect(repo,()=>({...result([]),nameWithOwner:'other/lab'})),/matching/);
  assert.throws(()=>collect(repo,(_,cursor)=>{
    const page = result([1],cursor?null:'A');
    if(cursor) page.pullRequests.totalCount++;
    return page;
  }),/changed/);
});
