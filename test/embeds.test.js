'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const {create,ownerHome}=require('../src/embeds.js');
const {bundle}=require('../src/readme-zip.js');
const {atlases}=require('../scripts/export.js');
const core=require('../src/core.js');
const history=require('../src/history.js');
const catalog=require('../scripts/catalog.js')();
const mergedAt='2026-03-01T00:00:00Z';
const repo='a/b';
const url='https://example.com';
const data=core.snapshot(repo,[{author:'Octo',number:4,mergedAt,title:'Some "text" <b>'},
  {author:'kai',number:3,mergedAt},{author:'Kai',number:2,mergedAt}]);

test('maintainer README links use the configured project or user Pages site',()=>{
  assert.equal(ownerHome('JunAn-JuNan/MergeWild'),'https://junan-junan.github.io/MergeWild/?home=1');
  assert.equal(ownerHome('Other/NewHome'),'https://other.github.io/NewHome/?home=1');
  assert.equal(ownerHome('Other/other.github.io'),'https://other.github.io/?home=1');
  assert.throws(()=>ownerHome('other/name?key'));
});

test('README portraits give each person a safe hover target and reuse species files',()=>{
  for(const [theme,id] of [['desert','falcon'],['wetland','egret'],['lagoon','silk']]) {
    const config={theme,pool:[id],atlases:atlases(theme)};
    const pack=create(data,catalog,config,url);
    assert.equal(pack.linked.length,2);
    assert.equal(Object.keys(pack.files).length,1);
    assert.match(pack.linked[1],/@kai · PR #3 #2/);
    assert.match(pack.linked[1],/https:\/\/github.com\/kai/);
    assert.doesNotMatch(pack.markdown,/Some|<b>/);
    const svg=Object.values(pack.files)[0];
    assert.match(svg,/prefers-reduced-motion/);
    assert.doesNotMatch(svg,/nickname|class="paper"/);
    assert.doesNotMatch(svg,/script|href="https?:/);
    assert.deepEqual(create(data,catalog,{...config,demo:true},url).linked,[]);
  }
});

test('a full archive can credit a PR author outside the commit sample',()=>{
  const archive=history.fromSample(data);
  const commits=core.commitSnapshot(repo,[{author:'solo',sha:'e'.repeat(40),committedAt:mergedAt}]);
  const output=create(commits,catalog,{theme:'lagoon',archive},url);
  assert.equal(output.linked.length,3);
  assert.match(output.scene,/@solo Commit eeeeeee/);
  assert.match(output.scene,/@Octo PR #4/);
  assert.equal(create(commits,catalog,{theme:'lagoon',archive:{...archive,repo:'a/c'}},url).linked.length,1);
});

test('a linked owner keeps a hoverable fox beside a PR author, with no invented PR',()=>{
  const repo='Keeper/Wild';
  const archive=history.pack(repo,[4,5].map(number=>({number,author:{login:'guest'},mergedAt})));
  const commits=core.commitSnapshot(repo,['keeper','Guest','keeper','helper[bot]'].map((author,i)=>({
    author,local:i===2,sha:String(i+1).repeat(40),committedAt:mergedAt
  })));
  const opts={theme:'desert',assign:{Keeper:'fennec',Guest:'falcon'},bots:true,archive,atlases:atlases('desert')};
  const kit=create(commits,catalog,opts,url);
  assert.deepEqual(kit.targets,[
    {file:'animals/fennec.svg',title:'@keeper · Commit 1111111',profile:'https://github.com/keeper'},
    {file:'animals/falcon.svg',title:'@guest · PR #5 #4',profile:'https://github.com/guest'}
  ]);
  assert.ok(kit.hasCommits && kit.hasPRs);
  assert.equal(kit.scene,'[![MergeWild · Keeper/Wild · @keeper Commit 1111111 · @guest PR #5 #4](reef.svg)]('+url+')');
  assert.match(kit.linked[1],/falcon\.svg "@guest · PR #5 #4"/);
  assert.doesNotMatch(kit.markdown,/helper|@keeper · PR/);
  const unlinked=core.commitSnapshot(repo,commits.commits.filter(c=>c.local));
  assert.doesNotMatch(create(unlinked,catalog,opts,url).markdown,/@keeper/i);
  assert.doesNotMatch(create(history.asSample(archive),catalog,opts,url).markdown,/@keeper/i);
});

test('the 12-portrait cap cannot displace a direct author who owns the repository',()=>{
  const archive=history.pack(repo,Array.from({length:16},(_,n)=>({
    number:n+1,author:{login:'guest'+n},mergedAt
  })));
  const commits=core.commitSnapshot(repo,[{author:'A',sha:'b'.repeat(40),committedAt:mergedAt}]);
  const kit=create(commits,catalog,{theme:'lagoon',archive},url);
  assert.equal(kit.linked.length,12);
  assert.equal(kit.targets[0].title,'@A · Commit bbbbbbb');
  assert.equal(kit.targets[1].title,'@guest15 · PR #16');
  const older=history.pack(repo,[{number:1,author:{login:'A'},mergedAt},
    ...Array.from({length:16},(_,n)=>({number:n+2,author:{login:'guest'+n},mergedAt}))]);
  const archived=create(core.commitSnapshot(repo,[]),catalog,{theme:'lagoon',archive:older},url);
  assert.equal(archived.targets[0].title,'@A · PR #1');
  assert.equal(archived.targets.length,12);
});

test('recent portraits count the whole archive even after 1,000 merges by one author',()=>{
  const archive=history.pack(repo,Array.from({length:1002},(_,i)=>({
    number:i+1,author:{login:i?'new':'early'},mergedAt
  })));
  const commits=core.commitSnapshot(repo,[{author:'new',sha:'e'.repeat(40),committedAt:mergedAt}]);
  const output=create(commits,catalog,{theme:'lagoon',archive},url);
  assert.deepEqual(output.targets.map(target=>target.title),
    ['@new · PR #1002 #1001 #1000 +998','@early · PR #1']);
});

test('the fiction label survives JSON, README and standalone SVG export',()=>{
  const example=core.parseFile(JSON.stringify(require('../examples/tidepool.json')));
  assert.equal(example.demo,true);
  const kit=create(example,catalog,{theme:'lagoon'},null);
  assert.match(kit.markdown,/Demo/);
  assert.deepEqual(kit.targets,[]);
  const image=require('../scripts/export.js').render(example);
  assert.match(image,/DEMO/);
  assert.doesNotMatch(image,/https:\/\/github\.com/);
});

test('the downloadable kit uses local paths and only credits linked people',async()=>{
  const commits=core.commitSnapshot(repo,['A','bot[bot]','Local','C'].map((author,i)=>({
    author,local:author==='Local',sha:String(i).repeat(40),committedAt:mergedAt
  })));
  const kit=create(commits,catalog,{theme:'arctic',pool:['beluga'],bots:true},null,'mergewild/');
  // A is the owner of a/b, independent of the login's case.
  assert.deepEqual(kit.targets.map(entry=>entry.profile),['https://github.com/A','https://github.com/C']);
  assert.equal(Object.keys(kit.files).length,1);
  assert.doesNotMatch(kit.markdown,/Local|bot\[bot\]|github\.io/);
  assert.match(kit.markdown,/mergewild\/animals\/beluga\.svg/);
  const file=bundle(kit,'<svg/>','MIT');
  assert.equal(file.type,'application/zip');
  const contents=Buffer.from(await file.arrayBuffer());
  assert.equal(contents.readUInt32LE(0),0x04034b50);
  assert.equal(contents.readUInt16LE(contents.length-12),4);
  assert.ok(contents.includes(Buffer.from(kit.markdown)));
  assert.throws(()=>bundle({...kit,files:{'../README.md':'bad'}},'',''),/Invalid portrait/);
});
