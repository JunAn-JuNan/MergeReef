'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const os=require('node:os');
const path=require('node:path');
const vm=require('node:vm');
const {build}=require('../scripts/build.js');
const {pack,unpack}=require('../scripts/png-bundle.js');
const {background,atlases}=require('../scripts/export.js');
const {THEMES,LAND}=require('../src/habitats.js');

test('packed PNGs preserve arbitrary bytes and cannot close their inline script',()=>{
  const sample=Buffer.from(Array.from({length:256},(_,i)=>i));
  for(let n=0;n<=sample.length;n++) {
    const bytes=sample.subarray(0,n);
    const packed=pack(bytes);
    assert.doesNotMatch(packed,/[\x00\n\r"<\\]/);
    assert.equal(unpack(packed),'data:image/png;base64,'+bytes.toString('base64'));
  }
});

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
  const naps=fs.readdirSync(path.join(__dirname,'../art/sleep')).filter(n=>n.endsWith('.png')).map(n=>n.slice(0,-4)).sort();
  const context={window:{},btoa};
  vm.runInNewContext(scripts[0][1],context);
  const {scenes,atlases:sheets,naps:images}=context.window.ReefAssets;
  for(const theme of THEMES)for(const small of [false,true]){
    assert.deepEqual({...scenes[theme+(small?'-small':'')]},background(theme,small));
  }
  assert.deepEqual({...sheets},atlases());
  assert.equal(Object.keys(sheets).length,Object.values(LAND).flat().length);
  assert.deepEqual(Object.keys(images),naps);
  for(const [id,url] of Object.entries(images)){
    const png=Buffer.from(url.split(',')[1],'base64');
    assert.deepEqual(png,fs.readFileSync(path.join(__dirname,'../art/sleep',id+'.png')));
    assert.equal(png.readUInt32BE(16),64*8);
    assert.equal(png.readUInt32BE(20),56);
  }
  const ids=[...html.matchAll(/ id="([a-zA-Z0-9-]+)"/g)].map(m=>m[1]);
  assert.equal(new Set(ids).size,ids.length);
});
