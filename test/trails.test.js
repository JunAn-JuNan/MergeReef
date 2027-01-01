'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const trails=require('../src/trails.js');
const hab=require('../src/habitats.js');
const core=require('../src/core.js');
const demo=core.school(require('../examples/tidepool.json'));

test('a sleeper keeps its exact waypoint for two breaths and wakes for a visitor',()=>{
  for(const [theme,id] of [['desert','fennec'],['rainforest','redpanda'],['wetland','capybara']]){
    const item=hab.LAND[theme].find(i=>i.id===id);
    const fish=trails.layout(demo.slice(0,1),[item],'a/b',{theme},960,408);
    const f=fish[0], scene={fish,width:960,height:408,time:0};
    f.napAt=3;
    for(let i=0;i<1200 && f.nap==null;i++)trails.tick(scene,.05);
    assert.equal(f.nap,0);
    assert.ok(f.idle && f.turn===1);
    const start=[f.x,f.base,f.localTime,f.flip];
    for(let i=0;i<16;i++){
      trails.tick(scene,.35);
      assert.deepEqual([f.x,f.base,f.localTime,f.flip],start);
    }
    trails.tick(scene,.17);
    assert.equal(f.nap,null);
    assert.ok(f.localTime>start[2]);
    f.nap=1;
    scene.held=f;
    trails.tick(scene,.01);
    assert.equal(f.nap,null);
    scene.held=null;
    f.nap=0;
    trails.drop(scene,280,90);
    trails.tick(scene,.02);
    assert.ok(f.visit && f.nap==null);
  }
});

test('walkers stay grounded, paddlers stay in water and fliers clear the canopy edges',()=>{
  for (const [theme,items] of Object.entries(hab.LAND)) {
    for (const [w,h] of [[960,408],[320,304]]) {
      for (const cast of [items,...items.map(i=>[i])]) {
        for (const count of [1,4,5,6,12]) {
          const fish=trails.layout(demo.slice(0,count),cast,'a/b',{theme},w,h);
          for (const f of fish) {
            const route=trails.keyframes(f);
            assert.equal(route.at(-1).p,1);
            for (let i=0;i<=100;i++) {
              const pos=trails.path(f,i/100);
              const x=f.cx+pos.x, y=f.cy+pos.y;
              assert.ok(x>=29*f.size && x<=w-29*f.size);
              if (f.air) {
                assert.ok(y>=f.size*23 && y<h*.65);
                if(theme==='savanna')assert.equal(f.layer,1);
              }
              else if (theme==='wetland') assert.ok(y>h*.62 && y<h*.9);
              else assert.ok(y===f.cy && y>=h*.77 && y<h*.93);
              assert.ok(pos.turn>=.65);
            }
            if (!f.air) assert.ok(trails.path(f,.25).idle);
          }
        }
      }
    }
  }
});

test('a held animal remains selectable, then resumes at the same point in its stride',()=>{
  const theme='rainforest';
  const fish=trails.layout(demo,hab.LAND[theme],'a/b',{theme},960,408);
  const held=fish[0], x=held.x;
  const scene={fish,held,time:0};
  assert.equal(trails.hit(scene,x,held.y),held);
  trails.tick(scene,1);
  assert.equal(held.x,x);
  scene.held=null;
  trails.tick(scene,1/30);
  assert.ok(Math.abs(held.x-x)<8);
  assert.equal(scene.time,1+1/30);
});

test('clicks attract the closest visible animal, preserve ground and never queue unbounded trails',()=>{
  for (const [theme,items] of Object.entries(hab.LAND)) for(const item of items) {
    const fish=trails.layout(demo.slice(0,2),[item],'a/b',{theme},960,408);
    const scene={fish,width:960,height:408,time:0};
    fish[0].hidden=true;
    const f=fish[1], start=f.base;
    let min=f.x;
    for(let i=0;i<1200;i++){
      if(i<130)trails.drop(scene,235,0);
      trails.tick(scene,1/30);
      min=Math.min(min,f.x);
      assert.ok(f.x>0 && f.x<960 && f.y>0 && f.base<408);
      if(['walk','hop'].includes(item.gait))assert.equal(f.base,start);
      assert.ok(!scene.tracks||scene.tracks.length<=60);
    }
    assert.ok(min<240);
    assert.ok(!f.visit && !scene.call && !fish[0].visit);
  }
});
