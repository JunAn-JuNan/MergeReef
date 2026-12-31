'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const config=require('../src/config.js');
const catalog=require('../scripts/catalog.js')();
const {render}=require('../scripts/export.js');
const demo=require('../examples/tidepool.json');

test('one owner config drives the renderer with no user-defined script or asset URLs',()=>{
  const defaults=config.parse({repo:demo.repo},catalog);
  const selected=config.parse({...defaults,pool:['tux'],theme:'arctic'},catalog);
  assert.match(render(demo,selected),/s-tux/);
  assert.deepEqual(config.parse(require('../reef.config.json'),catalog).repo,'JunAn-JuNan/MergeWild');
  for (const invalid of [{html:'<img>'},{pages:42},{mode:'other'},{bots:2},{pool:[]},{theme:'url'}]) {
    assert.throws(()=>config.parse({...defaults,...invalid},catalog));
  }
});
