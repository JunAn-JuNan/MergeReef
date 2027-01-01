'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const core=require('../src/core');
const motion=require('../src/motion');
const trails=require('../src/trails');
const encounters=require('../src/encounters');
const habitats=require('../src/habitats');
const {render}=require('../scripts/export');

const data=core.snapshot('example/crossing',[
  {author:'Oak',number:2,mergedAt:'2026-01-05T00:00:00Z'},
  {author:'Pine',number:9,mergedAt:'2026-01-04T00:00:00Z'},
  {author:'Beech',number:5,mergedAt:'2026-01-03T00:00:00Z'},
  {author:'Oak',number:7,mergedAt:'2026-01-02T00:00:00Z'}
]);

test('paint order follows PR submission across merges, without sorting the roster',()=>{
  const people=core.school(data);
  assert.deepEqual(core.paintOrder(people),[2,0,1]);
  assert.deepEqual(people.map(p=>p.author),['Oak','Pine','Beech']);
  assert.deepEqual(core.paintOrder([{merges:[{number:12}]},{entries:[]},{merges:[{number:4}]}]),[1,2,0]);
  assert.equal(core.paintOrder([{entries:[{sha:'abc'}]},{entries:[]}]),null);
  for(const theme of ['desert','lagoon']){
    const svg=render(data,{theme});
    assert.deepEqual([...svg.matchAll(/id="r(\d+)" class="resident"/g)].map(m=>+m[1]),[2,0,1]);
    assert.deepEqual([...svg.matchAll(/id="n(\d+)" aria-hidden/g)].map(m=>+m[1]),[0,1,2]);
  }
});

test('the newest visible animal wins a shared target, even off center',()=>{
  const people=core.school(data);
  const fish=people.map((person,i)=>({person,item:{height:42},size:2,x:100+10*i,y:90}));
  const scene={fish,stack:core.paintOrder(people).map(i=>fish[i])};
  for(const engine of [motion,trails]){
    assert.equal(engine.hit(scene,100,90),fish[1]);
    fish[1].hidden=true;
    assert.equal(engine.hit(scene,120,90),fish[0]);
    fish[1].hidden=false;
    assert.equal(engine.hit(scene,0,0),undefined);
  }
});

test('live land and water patrols pass through each other on wide and narrow screens',()=>{
  const people=core.school(require('../examples/tidepool.json')).slice(0,2);
  for(const [width,height] of [[320,304],[960,408]])for(const engine of [motion,trails]){
    const fish=engine===trails
      ? trails.layout(people,[habitats.LAND.desert[0]],data.repo,{theme:'desert'},width,height,true)
      : motion.layout(people,width,height,true);
    if(engine===motion)for(const f of fish){f.item={id:'mint'};f.gait='glide';}
    const scene={width,height,fish,time:0,crumbs:[]};
    assert.ok(fish[0].x<fish[1].x);
    let crossed=false,returned=false;
    for(let i=0;i<1500;i++){
      encounters.tick(scene,.04);
      engine.tick(scene,.04);
      if(fish[0].x>fish[1].x)crossed=true;
      if(crossed && fish[0].x<fish[1].x)returned=true;
      for(const f of fish){
        const margin=f.size*(engine===motion?10:29);
        assert.ok(f.x>=margin && f.x<=width-margin);
      }
    }
    assert.ok(crossed && returned);
  }
});
