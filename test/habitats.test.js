'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const hab=require('../src/habitats.js');
const weather=require('../src/weather.js');
const fish=require('../scripts/catalog.js')();

test('each native wildlife species has its own two-row, sixteen-frame atlas',()=>{
  const names=new Set();
  assert.equal(hab.THEMES.length,10);
  for(const theme of Object.keys(hab.LAND)){
    const animals=hab.pool(fish,theme);
    assert.ok(animals.length>=8);
    for (const a of animals) {
      assert.ok(!names.has(a.id));
      names.add(a.id);
      const png=fs.readFileSync(path.join(__dirname,'../art/wildlife',a.id+'.png'));
      assert.equal(png.readUInt32BE(16),64*16);
      assert.equal(png.readUInt32BE(20),56*2);
      assert.ok(png.includes('tRNS') && png.length<12000);
    }
  }
  assert.equal(names.size,Object.values(hab.LAND).flat().length);
});

test('a README portrait filename identifies a single species across all habitats',()=>{
  const aquatic=new Set(fish.map(item=>item.id));
  for(const item of Object.values(hab.LAND).flat()){
    assert.ok(!aquatic.has(item.id),
      'Choose a different aquatic ID. '+item.id+' is already a wildlife atlas.');
  }
});

test('the complete fictional roster shows all eight native species per land habitat',()=>{
  const core=require('../src/core.js'), data=require('../examples/tidepool.json');
  const who=core.school(data);
  for(const [theme,pool] of Object.entries(hab.LAND)){
    const cast=who.map(p=>hab.pick(pool,p,data.repo,{seed:hab.EXAMPLES[theme]}).id);
    assert.equal(new Set(cast.slice(0,5)).size,5,theme);
    assert.ok(new Set(cast).size>=8,theme);
  }
});

test('ambient motion is deterministic, fades at the seam and works in both aspect ratios',()=>{
  for (const theme of hab.THEMES) for(const small of [false,true]) {
    const list=weather.particles(theme,small);
    assert.ok(list.length>=6&&list.length<40);
    assert.deepEqual(list,weather.particles(theme,small));
    for (const item of list) {
      assert.equal(weather.sample(item,0).alpha,0);
      assert.equal(weather.sample(item,1).alpha,0);
      assert.ok(weather.sample(item,.5).alpha>0);
      assert.ok(item.delay>=0 && item.delay<=item.duration);
    }
  }
});

test('each water habitat demonstrates its three new species without changing the named base pool',()=>{
  const core=require('../src/core.js'), data=require('../examples/tidepool.json');
  for(const theme of Object.keys(hab.WATER)){
    const native=hab.pool(fish,theme);
    const cast=core.school(data).map(p=>hab.pick(native,p,data.repo,{seed:hab.EXAMPLES[theme]}).id);
    assert.equal(hab.SPECIAL[theme].length,3);
    for(const id of hab.SPECIAL[theme])assert.ok(cast.includes(id),theme+' '+id);
  }
});

test('selections stay in their habitat and random draws can be reproduced',()=>{
  for (const theme of hab.THEMES) {
    const animals=hab.pool(fish,theme);
    const who={author:'Kai'};
    const ids=Array.from({length:100},(_,seed)=>hab.pick(animals,who,'o/r',{seed}).id);
    assert.ok(new Set(ids).size>2);
    const id=animals[1].id;
    const fixed={assign:{kai:id},seed:80};
    hab.check(fixed,animals);
    assert.equal(hab.pick(animals,who,'o/r',fixed).id,id);
    assert.equal(hab.pick(animals,{...who,local:true},'o/r',fixed).id,ids[80]);
    assert.equal(hab.pick(hab.pool(fish,theme,[id]),who,'o/r').id,id);
  }
  for (const wrong of [[],['koi'],['fennec','fennec'],['camel','egret'],'classic','__proto__']) {
    assert.throws(()=>hab.pool(fish,'desert',wrong));
  }
  for(const wrong of [{seed:3.1},{seed:2**32},{assign:[]},{assign:{a:'lion'}},
    {assign:{a:'fennec',A:'camel'}},{assign:{'@user':'camel'}}]) {
    assert.throws(()=>hab.check(wrong,hab.pool(fish,'desert')));
  }
});
