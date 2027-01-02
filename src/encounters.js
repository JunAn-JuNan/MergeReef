/* One short encounter per scene. Both patrol clocks resume at their old waypoints. */
(function(root, factory) {
  if(typeof module==='object' && module.exports) module.exports=factory();
  else root.ReefEncounters=factory();
})(globalThis,()=>{
  'use strict';
  const radius=f=>f.size*(f.item.gait?29:10);
  const band=f=>f.air?'sky':f.item.gait||'sea';
  const quick=f=>f.air || f.gait==='dart' || f.item.gait==='hop' ||
    ['cheetah','wilddog','otter','squirrelmonkey','fennec'].includes(f.item.id);
  const sleepy=f=>['capybara','hippo','tortoise','redpanda','swan','dumbo'].includes(f.item.id);
  const poses=['x','flip','turn','pitch','frame','idle'];
  function finish(s) {
    if(!s.pair)return;
    for(const {actor,start} of s.pair.members) {
      Object.assign(actor,start);
      actor.meeting=false;
    }
    s.pair=null;
    s.nextMeet=s.time+4.5;
  }
  function meet(s) {
    const group=s.fish.filter(f=>!f.hidden && f.nap==null && !f.landing && f!==s.held && !f.visit && !f.interest &&
      !f.person.star && !(s.time-f.ateAt<2));
    let best=1.92;
    for(let i=0;i<group.length;i++)for(let j=i+1;j<group.length;j++) {
      let a=group[i],b=group[j];
      if(a.x>b.x)[a,b]=[b,a];
      const r=radius(a)+radius(b);
      // Do not turn every oncoming pass into a forced stop and greeting.
      if(a.flip===1 && b.flip===-1 && !a.idle && !b.idle)continue;
      if(band(a)!==band(b) || b.x-a.x<r*.85 || Math.abs(a.y-b.y)>r*.63)continue;
      const distance=Math.hypot(b.x-a.x,b.y-a.y)/r;
      if(distance>=best)continue;
      best=distance;
      const dir=a.x+b.x<s.width?1:-1;
      const room=dir>0?s.width-b.x-radius(b):a.x-radius(a);
      const run=Math.min(room-4,r*.65);
      const kind=(sleepy(a)||sleepy(b))?'rest':
        (quick(a)||quick(b)) && run>r*.25?'chase':'hello';
      const members=[a,b].map(actor=>({actor,start:Object.fromEntries(poses.map(k=>[k,actor[k]]))}));
      s.pair={members,kind,dir,run,age:0,duration:kind==='rest'?2.8:kind==='chase'?2.2:1.65};
    }
  }
  function tick(s,dt) {
    if(!s.pair && s.time>=(s.nextMeet??2)) {
      meet(s);
      s.nextMeet=s.time+.2;
    }
    const pair=s.pair;
    if(!pair)return;
    const {members,kind,dir,run,duration}=pair;
    if(members.some(({actor:f})=>f.hidden||f.visit||f.interest))return finish(s);
    if(members.some(({actor})=>actor===s.held))return;
    const u=(pair.age+=dt)/duration;
    if(u>=1)return finish(s);
    const chase=kind==='chase';
    for(const [i,{actor:f,start}] of members.entries()) {
      f.meeting=true;
      const t=chase?Math.max(0,Math.min(1,u*1.14-(i===(dir>0?0:1)?.14:0))):u;
      f.flip=chase?dir*(t<.5?1:-1):i?-1:1;
      f.turn=chase?Math.min(1,.68+Math.abs(t-.5)*6):1;
      const wave=Math.sin(Math.PI*t);
      f.x=start.x+(chase?dir*run*wave*wave:0);
      const nod=kind==='hello'?wave*Math.sin(t*Math.PI*4-i*1.6)*f.flip:0;
      f.pitch=nod*(f.item.gait?12:.21);
      f.idle=!chase;
      if(f.item.gait)f.frame=Math.floor(pair.age*(chase?26:10))%16;
      else f.beat+=dt*(chase?1.9:.55);
    }
  }
  function draw(ctx,s) {
    if(!s.pair)return;
    const {members,age,duration,kind}=s.pair;
    const u=age/duration;
    ctx.save();
    ctx.globalAlpha=Math.min(1,u*6,(1-u)*6);
    for(const [i,{actor:f}] of members.entries()) {
      if(f.hidden)continue;
      const z=Math.max(2,Math.min(4,Math.round(radius(f)/10)));
      const x=Math.round(f.x),y=Math.round(Math.max(z*4,f.y-radius(f)-z*3-z*Math.sin(6*u+i)));
      const mark=kind==='rest'?['1111','..1.','.1..','1111']:
        kind==='hello'?['.1.1.','11111','11111','.111.','..1..']:['..1..','...1.','11111','...1.','..1..'];
      ctx.save();
      ctx.translate(x,y);
      ctx.scale(kind==='chase'?f.flip:1,1);
      for(const outline of [1,0]) {
        ctx.fillStyle=outline?'#342343':kind==='hello'?'#ff8094':kind==='rest'?'#dafbff':'#ffe374';
        mark.forEach((row,j)=>{
          for(let k=0;k<row.length;k++)if(row[k]==='1')
            ctx.fillRect((k-2)*z-outline,(j-2)*z-outline,z+2*outline,z+2*outline);
        });
      }
      ctx.restore();
    }
    ctx.restore();
  }
  return {tick,finish,draw};
});
