'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const core=require('../src/core');
const habitats=require('../src/habitats');
const motion=require('../src/motion');
const trails=require('../src/trails');
const poses=require('../src/poses');
const catalog=require('../scripts/catalog')();

const person={author:'sleeper',seed:17,entries:[{number:1}]};
const land=Object.values(habitats.LAND).flat();
const water=[...new Map(Object.keys(habitats.WATER).flatMap(zone=>
  habitats.pool(catalog,zone,'native')).map(item=>[item.id,item])).values()];

function checkLand(item){
  const f=trails.layout([person],[item],'example/sleep',{theme:item.id==='capybara'?'wetland':'desert'},960,408,true)[0];
  const scene={fish:[f],width:960,height:408,time:0};
  f.napAt=0;
  trails.tick(scene,.01);
  assert.equal(f.nap,0,item.id+' starts a nap');
  const start=[f.x,f.base,f.localTime,f.flip];
  for(let i=0;i<16;i++){
    trails.tick(scene,.35);
    assert.deepEqual([f.x,f.base,f.localTime,f.flip],start,item.id+' holds its rest pose');
  }
  trails.tick(scene,.2);
  assert.equal(f.nap,null,item.id+' wakes');
}

function checkWater(item){
  const f=motion.layout([person],960,408,true)[0];
  f.item=item;f.gait=poses.gait(item.id);f.napAt=0;
  const scene={fish:[f],width:960,height:408,time:0,crumbs:[]};
  motion.tick(scene,.01);
  assert.equal(f.nap,0,item.id+' starts a nap');
  const start=[f.x,f.y,f.swim,f.beat];
  for(let i=0;i<16;i++){
    motion.tick(scene,.35);
    assert.deepEqual([f.x,f.y,f.swim,f.beat],start,item.id+' holds its rest pose');
  }
  motion.tick(scene,.2);
  assert.equal(f.nap,null,item.id+' wakes');
}

test('every land and water species has a breathing sleep interval',()=>{
  assert.equal(land.length,80);
  assert.equal(water.length,42);
  land.forEach(checkLand);
  water.forEach(checkWater);
});
