'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const os=require('node:os');
const path=require('node:path');
const vm=require('node:vm');
const {build}=require('../scripts/build.js');
const {THEMES,LAND}=require('../src/habitats.js');

test('standalone page bundles all assets with no external scripts', t=>{
  const out=fs.mkdtempSync(path.join(os.tmpdir(),'mergereef-build-'));
  t.after(()=>fs.rmSync(out,{recursive:true,force:true}));
  const bytes=build({out});
  assert.ok(bytes<2_000_000);
  const html=fs.readFileSync(path.join(out,'index.html'),'utf8');
  assert.match(html,/<title>MergeWild/);
  assert.doesNotMatch(html,/ReefWorks|id="replay"|class="timeline"/);
  assert.match(html,/id="shelf"/);
  assert.match(html,/https:\/\/github.com\/JunAn-JuNan\/MergeWild/);
  assert.doesNotMatch(html,/__MARK__/);
  assert.doesNotMatch(html,/<script[^>]+src=|\/\*__\w+__\*\/|__ICON__/);
  const scripts=Array.from(html.matchAll(/<script>([\s\S]*?)<\/script>/g));
  assert.equal(scripts.length,2);
  for (const [,js] of scripts) new vm.Script(js);
  const naps=['capybara','fennec','redpanda'];
  assert.equal((html.match(/data:image\/png;base64/g)||[]).length,THEMES.length*2*4+Object.values(LAND).flat().length+naps.length);
  const context={window:{}};
  vm.runInNewContext(scripts[0][1],context);
  const images=context.window.ReefAssets.naps;
  assert.deepEqual(Object.keys(images),naps);
  for(const url of Object.values(images)){
    const png=Buffer.from(url.split(',')[1],'base64');
    assert.equal(png.readUInt32BE(16),64*8);
    assert.equal(png.readUInt32BE(20),56);
  }
  const ids=[...html.matchAll(/ id="([a-zA-Z0-9-]+)"/g)].map(m=>m[1]);
  assert.equal(new Set(ids).size,ids.length);
});
