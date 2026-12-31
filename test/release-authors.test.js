'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const {contributors}=require('../scripts/release-authors');
const published=(id,attrs={})=>({id,tag_name:'v'+id,published_at:'2026-05-0'+id+'T00:00:00Z',...attrs});
const head='a'.repeat(40),base='b'.repeat(40);
const row=(login,type='User',parents=1)=>({author:login?{login,type}:null,parents:Array(parents)});

test('stable releases compare against the previous reachable stable release and paginate',async()=>{
  const result=await contributors(published(6),head,async route=>{
    if(route.startsWith('releases'))return [published(2),published(7),published(1),
      published(3),published(5,{draft:true}),published(4,{prerelease:true})];
    assert.ok(route.startsWith('compare/'+base+'...'+head+'?'));
    return {total_commits:106,commits:route.endsWith('=1')?Array(100).fill(row('ana')):[
      row('ANA'),row('bob'),row(null),row('ci','Bot'),row('ci[bot]'),row('maintainer','User',2)]};
  },tag=>tag==='v3'?null:base);
  assert.deepEqual(result,{base:'v2',authors:['ANA','bob'],scanned:106,skipped:3});
});

test('first release follows the event SHA and never leaks an unlinked Git name',async()=>{
  const result=await contributors(published(1),head,async route=>{
    if(route.startsWith('releases'))return [];
    assert.ok(route.startsWith('commits?sha='+head+'&'));
    return [{...row(null),commit:{author:{name:'private'}}},row('octo')];
  });
  assert.deepEqual(result.authors,['octo']);
  assert.equal(result.base,null);
  assert.ok(!JSON.stringify(result).includes('private'));
});

test('a truncated comparison fails instead of publishing partial credit',async()=>{
  await assert.rejects(contributors(published(2),head,async route=>
    route.startsWith('releases')?[published(1)]:{total_commits:30,commits:[]},()=>base),/Incomplete/);
});
