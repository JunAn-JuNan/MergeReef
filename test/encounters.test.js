'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const encounters=require('../src/encounters');
const actor=(x,id,gait='walk')=>({x,y:120,person:{},item:{id,gait},flip:1,size:1,beat:0});
function scene(id='lion') {
  return {width:340,fish:[actor(120,id),actor(190,'zebra')],time:3};
}

test('nearby animals greet, nap or give chase, then resume their exact patrol',()=>{
  for(const [id,kind] of [['lion','hello'],['capybara','rest'],['fennec','chase']]) {
    const s=scene(id);
    encounters.tick(s,.4);
    assert.equal(s.pair.kind,kind);
    assert.equal(s.fish[0].x!==120,kind==='chase');
    for(let i=0;i<40;i++)encounters.tick(s,.1);
    assert.equal(s.pair,null);
    assert.deepEqual(s.fish.map(a=>a.x),[120,190]);
    assert.ok(!s.fish.some(a=>a.meeting));
    assert.ok(s.nextMeet>s.time);
  }
});
test('different levels, hidden animals, user input and distant neighbors are excluded',()=>{
  for(const change of [{air:true},{hidden:true},{nap:0},{landing:{}},{visit:{}},{interest:{}},{x:310},{y:12},{person:{star:true}}]) {
    const s=scene();
    Object.assign(s.fish[0],change);
    encounters.tick(s,.1);
    assert.ok(!s.pair);
  }
  const s=scene('fennec');
  encounters.tick(s,.4);
  s.held=s.fish[1];
  encounters.tick(s,.2);
  assert.equal(s.pair.age,.4);
  s.fish[1].hidden=true;
  encounters.tick(s,.1);
  assert.equal(s.pair,null);
});
test('aquatic darting species play tag without escaping the tank',()=>{
  const s=scene();
  s.fish.forEach(f=>{f.size=3;f.item.gait=undefined;f.gait='dart';});
  encounters.tick(s,.5);
  assert.equal(s.pair.kind,'chase');
  assert.ok(s.fish.every(f=>f.x>30&&f.x<310&&f.beat>0));
});
