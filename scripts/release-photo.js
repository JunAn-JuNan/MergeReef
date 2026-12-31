'use strict';
const fs=require('node:fs');
const path=require('node:path');
const {execFileSync}=require('node:child_process');
const {api,contributors}=require('./release-authors');
const habitats=require('../src/habitats');
const core=require('../src/core');
const catalog=require('./catalog')();

function cast(repo,authors,settings) {
  const pool=habitats.pool(catalog,settings.theme,settings.pool);
  habitats.check(settings,pool);
  return authors.map(login=>({login,animal:habitats.pick(pool,{author:login},repo,settings)}));
}

function notes(repo,tag,total) {
  const prefix='https://github.com/'+core.slug(repo)+'/releases/download/'+
    encodeURIComponent(tag).replaceAll('(','%28').replaceAll(')','%29')+'/';
  return Array.from({length:Math.max(1,Math.ceil(total/12))},(_,i)=>
    '![MergeWild release contributors '+(i+1)+']('+prefix+'mergewild-'+String(i+1).padStart(2,'0')+'.png)\n').join('\n');
}

async function main() {
  const demo=process.argv[2]==='--demo';
  const out=path.resolve(__dirname,'../out',demo?'release-demo':'release');
  let settings,repo,tag,authors;
  if(demo) {
    const data=require('../examples/tidepool.json');
    repo=data.repo;
    tag='v1.0.0';
    authors=core.school(data).map(p=>p.author);
    settings={theme:'savanna',seed:habitats.EXAMPLES.savanna};
  } else {
    const env=process.env;
    if(env.GITHUB_EVENT_NAME!=='release'||!env.GH_TOKEN)throw new Error('Expected a release event or --demo');
    const event=JSON.parse(fs.readFileSync(env.GITHUB_EVENT_PATH,'utf8'));
    if(event.action!=='published')throw new Error('Expected a published release.');
    repo=core.slug(env.GITHUB_REPOSITORY);
    tag=event.release.tag_name;
    settings=require('../src/config').parse(require('../reef.config.json'),catalog);
    const result=await contributors(event.release,env.GITHUB_SHA,api(repo,env.GH_TOKEN));
    console.log('Commits scanned:',result.scanned,'unlinked or bot commits:',result.skipped);
    authors=result.authors;
  }
  const people=cast(repo,authors,settings);
  fs.mkdirSync(out,{recursive:true});
  const input=JSON.stringify({repo,tag,theme:settings.theme,people,demo});
  execFileSync('python',['-X','utf8',path.join(__dirname,'release-photo.py'),out],{input});
  const markdown=notes(repo,tag,people.length);
  fs.writeFileSync(path.join(out,'mergewild-notes.md'),markdown);
  console.log(people.length,'contributors in',out);
}

module.exports={cast,notes};
if(require.main===module)main().catch(err=>{console.error(err.message);process.exitCode=1;});
