'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const works=require('../src/works');
const hab=require('../src/habitats');
const fish=require('../scripts/catalog')();
const rows=Array.from({length:1100},(_,i)=>({number:i*2+2,author:i%2?'Sam':'Lee'}));
const build=(theme,end,assign={})=>works.plan(rows,end,{theme,assign},hab.pool(fish,theme),'o/r');

test('work follows actual selected animals and the timeline prefix, not PR numbers',()=>{
  assert.equal(build('wetland',-1),null);
  const settings={lee:'beaver',sam:'otter'};
  const first=build('wetland',0,settings);
  assert.equal(first.site.type,'dam');
  assert.equal(build('wetland',1,settings).site.type,'lily');
  const result=build('wetland',18,settings);
  assert.equal(result.plots.filter(Boolean).reduce((n,p)=>n+p.level,0),19);
  assert.deepEqual(build('wetland',0,settings),first);
  assert.equal(build('savanna',0,{lee:'elephant'}).site.type,'tree');
  const ant=works.plan(rows,0,{theme:'rainforest'},[{id:'leafcutter'}],'o/r');
  assert.equal(ant.site.type,'nest');
});

test('every project grows within a bounded layout at both sizes',()=>{
  for(const theme of hab.THEMES) {
    const final=build(theme,1099);
    assert.equal(final.plots.length,4);
    for(const p of final.plots.filter(Boolean))for(const [w,h] of [[290,320],[1140,480]]) {
      const {x,y,z,cell,stage}=works.place(p,w,h);
      assert.ok(cell>=0 && cell<8 && stage===2);
      assert.ok(x-32*z>=0 && x+32*z<=w && y-40*z>=0 && y+8*z<h);
    }
  }
});
