#!/usr/bin/env node
// Refresh the maintainer's marked block using the same verified samples as Pages.
'use strict';
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const read=file=>fs.readFileSync(path.join(root,file),'utf8');
const {render,atlases}=require('./export.js');
const {samples}=require('./public-samples.js');
const history=require('../src/history.js');
const {create,ownerHome}=require('../src/embeds.js');
const core=require('../src/core.js');
const animals=require('./catalog.js')();
const owner=require('../src/config.js').parse(require('../reef.config.json'),animals);
const archive=JSON.parse(read('out/own-history.json'));
if(history.open(archive).repo!==owner.repo || !['auto','commits','pulls'].includes(owner.mode))
  throw new Error('Expected this repository’s merge history and an author mode.');
const pulls=history.asSample(archive,owner.pages,owner.bots);
const hasPulls=core.school(pulls,owner.bots).length>0;
const useCommits=owner.mode==='commits'||(owner.mode==='auto'&&!hasPulls);
const data=useCommits ? samples(JSON.parse(read('out/public-samples.json'))).find(d=>d.repo===owner.repo) : pulls;
if(useCommits && (!data || owner.pages!==1))
  throw new Error('Commit snapshots require a matching public sample and pages set to 1.');
if(!useCommits&&!hasPulls)throw new Error('No eligible PR authors. Use auto or commits.');
const update=(file,value)=>{
  const target=path.join(root,file);
  if(process.argv.includes('--check')) {
    if(read(file)!==value) throw new Error('Out of date: '+file);
  } else {
    fs.mkdirSync(path.dirname(target),{recursive:true});
    fs.writeFileSync(target,value);
  }
};
const viewer=ownerHome(owner.repo);
const options={...owner,archive,atlases:atlases(owner.theme)};
const block=create(data,animals,options,viewer,'.mergereef/');
const start='<!-- mergereef:begin -->',end='<!-- mergereef:end -->';
const doc=read('README.md');
if(doc.split(start).length!==2 || doc.split(end).length!==2 || doc.indexOf(start)>doc.indexOf(end))
  throw new Error('Missing or ambiguous README block.');
const title=block.hasPRs && block.hasCommits?'Contributors · 贡献者':
  block.hasPRs?'PR authors · PR 作者':'Commit authors · 提交作者';
const historyLink=block.hasPRs&&useCommits?'　·　[PR history · 合并记录]('+viewer+'&mode=pulls)':'';
const group=block.linked.length?'[**'+title+'**]('+viewer+')'+historyLink:'';
const section=[start,block.scene,group,block.linked.join(' '),end].filter(Boolean).join('\n\n');
update('.mergereef/reef.svg',render(data,options));
for(const [file,svg] of Object.entries(block.files))update('.mergereef/'+file,svg);
update('README.md',doc.slice(0,doc.indexOf(start))+section+doc.slice(doc.indexOf(end)+end.length));
console.log('README:',block.linked.length,'linked portraits,',archive.rows.length,'archived merges');
