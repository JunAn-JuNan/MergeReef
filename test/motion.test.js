'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const motion = require('../src/motion.js');
const core = require('../src/core.js');
const species = require('../src/species.js');
const items = species.pool(require('../scripts/catalog.js')(), 'classic');
const demo = core.parseFile(JSON.stringify(require('../examples/tidepool.json')));
const people = core.school(demo);

test('the fictional offline example demonstrates all twelve starter species', () => {
  assert.equal(people.length, 12);
  assert.equal(new Set(people.map(p => species.pick(items, p.author, demo.repo).id)).size, 12);
});

test('each author has a hittable starting position on desktop and mobile', () => {
  for (const [w,h] of [[1120,476],[680,398],[342,360],[280,352]]) {
    for (const n of [1, 5, 12, motion.LIMIT]) {
      const list = people.concat(people).slice(0,n);
      const scene = { width:w, height:h, time:0, crumbs:[], fish:motion.layout(list,w,h) };
      for (const f of scene.fish) assert.equal(motion.hit(scene,f.x,f.y),f);
      for (let i = 0; i < 900; i++) {
        if (i % 300 === 0) motion.drop(scene,w-5,0);
        motion.tick(scene,1/30);
        for (const f of scene.fish) {
          assert.ok(f.x >= 10*f.size - 1 && f.x <= w-10*f.size+1);
          assert.ok(f.y >= 7*f.size - 1 && f.y <= h-7*f.size+1);
        }
      }
      assert.equal(scene.crumbs.length,0);
    }
  }
});

test('feeding is bounded, temporary and attracts fish', () => {
  const scene = {width:960,height:408,time:0,crumbs:[],fish:motion.layout(people,960,408)};
  for (let i=0;i<500;i++) motion.drop(scene,480,210);
  assert.ok(scene.crumbs.length<=28);
  for (let i=0;i<200;i++) motion.tick(scene,1/30);
  assert.ok(scene.fish.some(f=>f.ateAt>0));
  assert.equal(scene.crumbs.length,0);
});

test('food fans out into reachable portions, including taps at the waterline and floor',()=>{
  for(const [width,height] of [[288,308],[360,342],[960,408],[1184,504]]){
    for(const [x,y] of [[0,0],[.5,.4],[1,1]]){
      const fish=motion.layout(people,width,height);
      const scene={width,height,fish,time:0,crumbs:[]};
      fish[0].hidden=true;
      motion.drop(scene,width*x,height*y);
      const group=fish.filter(f=>f.interest);
      assert.equal(group.length,5);
      assert.ok(!fish[0].interest);
      for(const f of group){
        const a=f.interest;
        assert.equal(a.x,x*width);
        assert.equal(a.y,y*height);
        assert.ok(a.toX>0 && a.toX<width && a.toY>0 && a.toY<height);
        for(const g of group.filter(other=>other!==f)){
          const b=g.interest;
          assert.ok(Math.hypot((a.toX-b.toX)/10,(a.toY-b.toY)/7)>(f.size+g.size)*.76);
        }
      }
      for(let i=0;i<170;i++)motion.tick(scene,1/30);
      assert.ok(group.every(f=>f.ateAt>=.35 && !f.interest));
      assert.equal(scene.crumbs.length,0);
    }
  }
});

test('lower patrols pass in front of tall scenery and stay reachable at both densities',()=>{
  for(const [width,height,cap] of [[288,334,12],[360,342,12],[960,408,24],[1140,468,24]]){
    const fish=motion.layout(people.concat(people).slice(0,cap),width,height);
    const scene={width,height,fish,time:0,crumbs:[]};
    assert.ok(fish.some(f=>f.layer===2),'keep middle depth');
    assert.ok(fish.filter(f=>f.baseY>=height*.54).every(f=>f.layer===1));
    assert.ok(fish.filter(f=>f.layer===0).every(f=>f.baseY<height*.38));
    for(let tick=0;tick<720;tick++){
      motion.tick(scene,1/30);
      if(tick%10)continue;
      for(const f of fish){
        assert.equal(motion.hit(scene,f.x,f.y),f);
        // Foreground kelp is wider relative to the narrow composition.
        const gap=Math.min(f.x,width-f.x)-10*f.size;
        assert.ok(gap>width*(cap===12?.09:.06));
      }
    }
  }
});

test('held animals continue breathing without jumping forward when released',()=>{
  for (const gait of ['glide','pulse','scuttle','dart']) {
    const scene={width:960,height:408,time:0,crumbs:[],fish:motion.layout(people.slice(0,1),960,408)};
    const f=scene.fish[0];
    f.gait=gait;
    for(let i=0;i<120;i++)motion.tick(scene,1/30);
    const {x,y,beat,swim}=f;
    scene.held=f;
    for(let i=0;i<200;i++)motion.tick(scene,1/30);
    assert.ok(f.x===x && f.y===y && f.swim===swim && f.beat>beat);
    scene.held=null;
    motion.tick(scene,1/30);
    assert.ok(Math.hypot(f.x-x,f.y-y)<12);
  }
});
