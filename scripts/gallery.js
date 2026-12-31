#!/usr/bin/env node
'use strict';
// The gallery is always fictional. It never reads a user's GitHub identity.
const fs=require('node:fs');
const path=require('node:path');
const core=require('../src/core.js');
const {render}=require('./export.js');
const demo=require('../examples/tidepool.json');

const {EXAMPLES}=require('../src/habitats.js');
const dir=path.resolve(__dirname,'../docs/gallery');
fs.mkdirSync(dir,{recursive:true});
for (const theme of ['rainforest','savanna','wetland','lagoon']) {
  const seed=EXAMPLES[theme]||0;
  const people=core.school(demo).slice(0,theme==='lagoon'?7:5);
  const data=core.snapshot(demo.repo,demo.pulls.filter(p=>people.some(who=>who.author===p.author)));
  const svg=render(data,{theme,seed,demo:true});
  const file=path.join(dir,theme+'.svg');
  if(process.argv.includes('--check')) {
    if(fs.readFileSync(file,'utf8')!==svg) throw new Error('Rebuild '+theme+' with node scripts/gallery.js');
  } else fs.writeFileSync(file,svg);
  console.log(theme,people.length,'fictional authors');
}
