'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const {climate,atmosphere}=require('../src/weather.js');
const {THEMES}=require('../src/habitats.js');

const now=Date.parse('2026-03-03T01:30:00Z');
const day=86400000;
const iso=ms=>new Date(ms).toISOString();

test('activity covers the current UTC day so far and six full calendar days',()=>{
  const commits=[
    {committedAt:'2026-02-24T23:59:59.999Z'},
    {committedAt:'2026-02-25T00:00:00Z'},
    {committedAt:iso(now)},
    {committedAt:iso(now-1)},
    {committedAt:iso(now+1)},
    {committedAt:'2026-03-02T06:00:00Z',bot:true},
    {committedAt:'2026-03-01T04:00:00Z',author:'build[bot]'}
  ];
  assert.deepEqual(climate({commits},{now}),{kind:'dawn',days:2,count:3});
  assert.deepEqual(climate({commits},{now,bots:true}),{kind:'sun',days:4,count:5});
});

test('merged PRs and commits use the same thresholds, independent of sample order',()=>{
  const kinds=['night','dawn','dawn','sun','sun','rain','rain','rain'];
  const pulls=[{mergedAt:iso(now-90*day)}];
  for(const [days,kind] of kinds.entries()) {
    const commits=pulls.map(row=>({committedAt:row.mergedAt})).reverse();
    assert.deepEqual(climate({pulls},{now}),{days,count:days,kind});
    assert.deepEqual(climate({commits},{now}),{days,count:days,kind});
    pulls.push({mergedAt:iso(now-days*day)});
  }
});

test('a missing, unsupported or fully filtered sample has no activity weather',()=>{
  for(const data of [null,{stars:12},{forks:[]},{pulls:[]},{commits:[null,{}]},
    {pulls:[{mergedAt:iso(now+1)}]},{commits:[{bot:true,committedAt:iso(now)}]}]) {
    assert.equal(climate(data,{now}),null);
  }
  assert.doesNotThrow(()=>atmosphere(null,'lagoon',null,960,408,0,false));
});

// Record the marks instead of requiring a canvas library in the CLI test suite.
function frame(theme,kind,time,small) {
  const marks=[];
  let depth=0;
  const gradient=()=>({addColorStop(){}});
  const ctx={
    save(){depth++},restore(){depth--},scale(){},
    createLinearGradient:gradient,createRadialGradient:gradient,
    beginPath(){},moveTo(){},lineTo(){},fill(){},
    fillRect(...args){
      assert.ok(args.every(Number.isFinite));
      marks.push([...args,this.globalAlpha]);
    }
  };
  atmosphere(ctx,theme,kind,small?320:960,small?304:408,time,small);
  assert.equal(depth,0);
  assert.ok(marks.length>1 && marks.length<400);
  return marks;
}

test('weather stays visible while paused and moves only with the scene clock',()=>{
  for(const theme of THEMES)for(const small of [false,true]){
    for(const kind of ['night','dawn','sun','rain']){
      const still=frame(theme,kind,0,small);
      assert.deepEqual(frame(theme,kind,0,small),still);
      assert.notDeepEqual(frame(theme,kind,1,small),still);
    }
  }
});
