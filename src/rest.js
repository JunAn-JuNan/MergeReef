/* One sleeper at a time. Keep the real hit target with the animal as it
 * lands, drifts or returns to its patrol. All times use simulation seconds. */
(function (root,factory) {
  if(typeof module==='object' && module.exports) module.exports=factory();
  else root.ReefRest=factory();
})(globalThis,()=>{
  'use strict';
  const frame=.36, duration=2*8*frame;
  const clamp=(v,lo,hi)=>Math.max(lo,Math.min(v,hi));
  const wades=id=>id==='egret' || id==='flamingo';
  const gliders=['dolphin','sailfish','orion','narwhal','beluga','mint'];
  const depths=[
    [.21,['narwhal','beluga','mint','ice','tux','luna','goldfish','silk','medaka']],
    [.79,['bubble','pearl','saw','cuttlefish','pumpkin','pistachio','mochi','koi','tadpole','prawn','lobster','ember','ribbon']],
    [.64,['mandarin','idol','blueberry','tangerine','sunbeam','parrotfish','poppy','nautilus','dumbo','bamboo','seadragon']]
  ];

  // Oldest due first, so the last swimmer in a full tank gets a turn too.
  function next(s) {
    let candidate;
    for(const f of s.fish) {
      if(f.hidden)continue;
      if(f.nap!=null || f.landing)return;
      if(f.napAt==null || f.napAt>s.time || f.meeting || f.interest || f.visit || f===s.held ||
          s.time<f.depart || s.time-f.ateAt<1.25)continue;
      if(f.item.gait && !f.air && s.fish.some(g=>g!==f && !g.hidden &&
          Math.hypot(g.x-f.x,g.y-f.y)<(g.size+f.size)*23))continue;
      if(!candidate || f.napAt<candidate.napAt)candidate=f;
    }
    return candidate;
  }

  function start(s,f,age) {
    const {width:w,height:h}=s, {id}=f.item;
    if(age==null)f.napAt=s.time+24+f.person.seed%13;
    if(f.item.gait && !f.air) {
      f.idle=true;
      f.turn=1;
      f.nap=age??0;
      return;
    }
    let x=f.x, y, glide=0;
    if(f.air) {
      if(wades(id)) {
        // Center the flying frame 15 pixels above the shallow-water line.
        y=h*.76-15*f.size;
      } else {
        const edge=Math.max(w*.18,33*f.size);
        x=f.x<w/2?edge:w-edge;
        y=h*(f.item.gait==='flutter'?.49:.42);
      }
    } else {
      const depth=depths.find(([,ids])=>ids.includes(id))?.[0]??.45;
      const margin=11*f.size+3;
      y=clamp(h*depth,margin,h-margin);
      x=clamp(x,margin,w-margin);
      // Keep a nap on the sand clear of the clickable treasure chest.
      const chest=w*(w<h*1.55?.70:.777);
      const gap=margin+Math.max(w*.028,20);
      if(depth>.7 && Math.abs(x-chest)<gap)
        x=x>chest && chest+gap<w-margin?chest+gap:Math.max(margin,chest-gap);
      if(gliders.includes(id)) {
        const span=Math.min(w*.13,f.size*16);
        if(x+f.flip*span<margin || x+f.flip*span>w-margin)f.flip*=-1;
        glide=f.flip*span;
      }
    }
    const seconds=clamp(Math.hypot(x-f.x,y-f.y)/(h*.34),.55,1.8);
    f.landing={from:[f.x,f.y],x,y,seconds,t:0,glide};
    if(age!=null) {
      f.landing.t=seconds;
      f.nap=age;
      settle(f);
    }
  }

  function settle(f) {
    const {x,y,glide}=f.landing;
    f.x=x+glide*f.nap/duration;
    f.y=y-(glide?Math.sin(f.nap*Math.PI*4/duration)*f.size*.6:0);
    if(f.air)f.base=y;
    f.pitch=0;
    f.turn=1;
  }

  // Return true while this actor owns its position instead of the patrol.
  function tick(s,f,dt) {
    const path=f.landing;
    if(f.nap==null && !path)return false;
    if(f.nap!=null)f.nap+=dt;
    if(f.visit || f.interest || s.held===f || f.nap>=duration) {
      f.nap=null;
      if(!path || !f.air || f.visit) {
        f.landing=null;
        return false;
      }
      path.leaving=true;
      if(s.held===f)return true;
    }
    if(f.nap!=null) {
      if(path)settle(f);
      return true;
    }
    const {from:[x,y],seconds,leaving}=path;
    path.t=clamp(path.t+(leaving?-dt:dt),0,seconds);
    const u=path.t/seconds, ease=u*u*(3-2*u);
    f.x=x+(path.x-x)*ease;
    f.y=y+(path.y-y)*ease;
    if(f.air) {
      f.base=f.y;
      f.frame=Math.floor((path.t/f.cycle)%1*16);
      if(path.x!==x)f.flip=Math.sign(path.x-x)*(leaving?-1:1);
    } else f.beat+=dt*(1-.7*ease);
    f.turn=1;
    f.pitch*=1-ease;
    if(path.t===0) {
      f.landing=null;
      return false;
    }
    if(path.t===seconds) {
      f.nap=0;
      settle(f);
    }
    return true;
  }
  return {next,start,tick,frame,wades};
});
