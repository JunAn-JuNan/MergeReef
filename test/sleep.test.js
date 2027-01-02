'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const habitats=require('../src/habitats');
const motion=require('../src/motion');
const trails=require('../src/trails');
const poses=require('../src/poses');
const catalog=require('../scripts/catalog')();

const person={author:'sleeper',seed:17,entries:[{number:1}]};
const land=Object.values(habitats.LAND).flat();
function setup(item,width=960,height=408) {
  const theme=Object.keys(habitats.LAND).find(t=>habitats.LAND[t].includes(item));
  const engine=theme?trails:motion;
  const fish=theme?trails.layout([person],[item],'example/sleep',{theme},width,height,true):
    motion.layout([person],width,height,true);
  const [f]=fish;
  if(!theme)Object.assign(f,{item,gait:poses.gait(item.id)});
  const scene={fish,width,height,time:0,crumbs:[]};
  f.napAt=.35;
  const tick=()=>engine.tick(scene,.04);
  for(let i=0;i<100 && f.nap==null;i++)tick();
  assert.equal(f.nap,0,item.id+' starts a nap');
  return {f,scene,tick,engine};
}

test('all 122 species settle for two breaths and resume their patrol',()=>{
  assert.equal(land.length,80);
  assert.equal(catalog.length,42);
  for(const item of [...land,...catalog])for(const [w,h] of [[960,408],[320,304]]){
    const {f,scene,tick,engine}=setup(item,w,h);
    const {x,y,swim,localTime}=f;
    if(item.gait==='hop')assert.ok(f.frame<2 || f.frame>=10 || trails.path(f,localTime/f.period%1).idle);
    if(['egret','flamingo'].includes(item.id))assert.ok(Math.abs(y+15*f.size-h*.76)<.01);
    if(['tux','mint','luna','ice','goldfish'].includes(item.id))assert.ok(y<h*.34);
    if(['koi','pearl','bubble','mochi','pumpkin'].includes(item.id))assert.ok(y>h*.68);
    const gliding=['dolphin','sailfish','orion','narwhal','beluga','mint'].includes(item.id);
    for(let i=0;i<143;i++){
      tick();
      assert.equal(f.swim,swim);
      assert.equal(f.localTime,localTime);
      assert.equal(engine.hit(scene,f.x,f.y),f);
      if(gliding)assert.ok((f.x-x)*f.flip>0,item.id+' continues forward');
      else assert.deepEqual([f.x,f.y],[x,y],item.id+' holds its landing');
    }
    for(let i=0;i<55;i++)tick();
    assert.equal(f.nap,null,item.id+' wakes');
    assert.ok(!f.landing);
    assert.ok(item.gait?f.localTime>localTime:f.swim>swim);
  }
});

test('hover, calls and feeding can interrupt a nap without a jump',()=>{
  for(const id of ['flyingfox','flamingo','dolphin','pearl','jackrabbit']){
    for(const hover of [true,false]){
      const {f,scene,tick,engine}=setup([...land,...catalog].find(a=>a.id===id));
      for(let i=0;i<32;i++)tick();
      const {x,y}=f;
      if(hover)scene.held=f;
      else engine.drop(scene,450,180);
      tick();
      assert.equal(f.nap,null);
      assert.ok(Math.hypot(f.x-x,f.y-y)<35,id+' stays close on wake');
      scene.held=null;
      for(let i=0;i<360;i++)tick();
      assert.ok(!f.landing && !f.visit && !f.interest);
    }
  }
});

test('a full aquarium rotates naps through the entire cast',()=>{
  const people=Array.from({length:24},(_,i)=>({...person,seed:i}));
  const fish=motion.layout(people,960,408,true);
  const scene={fish,width:960,height:408,time:0,crumbs:[]};
  for(const f of fish)Object.assign(f,{item:catalog[0],napAt:0});
  const seen=new Set();
  for(let i=0;i<2400;i++){
    motion.tick(scene,.08);
    const sleeping=fish.filter(f=>f.nap!=null);
    assert.ok(sleeping.length<=1);
    if(sleeping.length)seen.add(sleeping[0]);
  }
  assert.equal(seen.size,people.length);
});
