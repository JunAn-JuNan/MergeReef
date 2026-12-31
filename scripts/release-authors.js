'use strict';
// Resolve immutable commit ranges locally. Only linked GitHub logins are sent
// to the painter. Never include commit messages, Git display names or emails.
const {spawnSync}=require('node:child_process');
const core=require('../src/core');

function ancestor(tag,head) {
  const rev=spawnSync('git',['rev-parse','--verify','--quiet','--end-of-options',
    'refs/tags/'+tag+'^{commit}'],{encoding:'utf8'});
  if(rev.status===1)return null; // A previous release may have lost its tag.
  if(rev.status!==0)throw new Error('Cannot resolve release tag');
  const sha=rev.stdout.trim();
  const check=spawnSync('git',['merge-base','--is-ancestor',sha,head]);
  if(check.status===1)return null;
  if(check.status!==0)throw new Error('Cannot check release ancestry');
  return sha;
}

async function previous(release,head,get,resolve) {
  const older=[];
  for(let page=1;;page++) {
    const list=await get('releases?per_page=100&page='+page);
    for(const r of list) {
      if(r.draft || (!release.prerelease&&r.prerelease) || !r.published_at || r.id===release.id)continue;
      if(r.published_at<release.published_at ||
        (r.published_at===release.published_at && r.id<release.id))older.push(r);
    }
    if(list.length<100)break;
  }
  older.sort((a,b)=>b.published_at.localeCompare(a.published_at)||b.id-a.id);
  for(const r of older) {
    const sha=resolve(r.tag_name,head);
    if(sha)return {tag:r.tag_name,sha};
  }
  return null;
}

async function contributors(release,head,get,resolve=ancestor) {
  if(!/^[\da-f]{40}$/.test(head) || !release.published_at)throw new Error('Expected a published release SHA');
  const base=await previous(release,head,get,resolve);
  const users=new Map();
  let scanned=0, skipped=0;
  const route=base?'compare/'+base.sha+'...'+head+'?':'commits?sha='+head+'&';
  for(let page=1;;page++) {
    const result=await get(route+'per_page=100&page='+page);
    const rows=base?result.commits:result;
    for(const commit of rows) {
      scanned++;
      // Merge commit authors are often maintainers pressing the merge button.
      // The commits from both parents are already in the range.
      if(commit.parents.length>1)continue;
      const user=commit.author;
      if(!user?.login || user.type==='Bot' || /\[bot\]$/i.test(user.login)) {
        skipped++;
        continue;
      }
      if(!/^[a-z\d-]{1,39}$/i.test(user.login))throw new Error('Unexpected login');
      users.set(user.login.toLowerCase(),user.login);
    }
    if(base && scanned===result.total_commits)break;
    if(rows.length<100) {
      if(base)throw new Error('Incomplete commit comparison');
      break;
    }
  }
  return {base:base?.tag||null,scanned,skipped,authors:[...users.values()].sort((a,b)=>a.localeCompare(b,'en'))};
}

function api(repo,token) {
  const root='https://api.github.com/repos/'+core.slug(repo)+'/';
  return async route=>{
    const response=await fetch(root+route,{headers:{
      Authorization:'Bearer '+token,Accept:'application/vnd.github+json'
    },signal:AbortSignal.timeout(30000)});
    if(!response.ok)throw new Error('GitHub returned HTTP '+response.status);
    return response.json();
  };
}

module.exports={api,ancestor,contributors};
