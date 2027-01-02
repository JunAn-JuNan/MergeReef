/* A shared patrol path for a CSS-only README and the interactive Canvas.
 * Walking distance is measured in footfalls. An animal finishes a whole
 * stride before it rests, turns its head, and sets off in reverse. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./habitats.js'));
  else root.ReefTrails = factory(root.ReefHabitats);
})(globalThis, habitats => {
  'use strict';
  const TAU = Math.PI*2;
  // A single desktop row or two staggered rows on a phone.
  const LIMIT = 6;
  const clamp = (x,a,b)=>Math.min(b,Math.max(a,x));
  const airborne = item=>item.gait==='fly' || item.gait==='flutter';

  function layout(people, items, repo, options, width, height, roam=false) {
    const {theme}=options;
    const narrow=width<height*1.55;
    const actors=people.map(person=>({person,item:habitats.pick(items,person,repo,options)}));
    const solo=actors.length===1;
    for(const isAir of [false,true]) {
      const group=actors.filter(f=>airborne(f.item)===isAir);
      if (!group.length) continue;
      const maxCols=narrow ? 3 : LIMIT;
      const rows=Math.ceil(group.length/maxCols);
      const cols=Math.ceil(group.length/rows);
      const water=theme==='wetland';
      for (const [i,f] of group.entries()) {
        const {item,person}=f;
        const row=Math.floor(i/cols), col=i%cols;
        const n=Math.min(cols,group.length-row*cols);
        // Dense reeds and banana leaves may hide a tail, never a whole row.
        const span=water ? (narrow?.69:.73) : theme==='rainforest' ? (narrow?.73:.80) : narrow?.81:.87;
        const space=width*span/n;
        const stagger=rows===2 && n===2 && group.length===4 && !isAir;
        let cx=width*.5+(col-(n-1)/2+(stagger?(row===0?-.095:.095):0))*space;
        const bottom=water?.86:.916;
        const top=water?.68:theme==='rainforest'?.83:.78;
        const ground=rows===1 ? (water?.78:.87)+.021*Math.sin(i*4.4) :
          top+(bottom-top)*row/(rows-1);
        const band=rows===1?.39+.083*Math.sin(i*4.4):.21+row/(rows-1)*.36;
        const cy=height*(isAir?band:ground);
        const dy=height*(isAir ? (rows===1?.123:.052) : water ? .025 : 0);
        const k=rows===1?1:.86+.17*row/(rows-1);
        // Leave space between a front-row head and the animal behind it.
        const rowSize=!isAir && rows===2 ?
          height*(bottom-top)/(item.height*(row===0?.98:.86)) : Infinity;
        const size=Math.min(height/(solo?139:193)*item.scale*k,
          space/(n===1?139:n===2?101:92),width/(narrow?224:304),rowSize);
        const maxRadius=space*.5-size*29;
        let reach=Math.min(maxRadius,space*(n===1?.39:.32));
        // Let neighbours pass each other in the interactive habitat. Clip
        // the route at the scenery, not at the midpoint between authors.
        const crossing=roam && n>1;
        if(crossing){
          const margin=width*(1-span)/2+size*31;
          const left=Math.max(margin,cx-space*.84);
          const right=Math.min(width-margin,cx+space*.84);
          cx=(left+right)/2;
          reach=(right-left)/2;
        }
        const steps=Math.max(1,Math.round(reach/(size*item.stride)));
        const dx=crossing?reach:Math.min(reach,steps*item.stride*size);
        const cycle=item.cycle*(.95+(person.seed%13)*.009);
        const rest=isAir?0:Math.max(1,Math.round(1.55/cycle));
        const total=steps*4+rest*2;
        const period=cycle*total;
        // Start spaced apart even if the first frame is a reduced-motion still.
        let phase=solo?0:(person.seed%113)/113;
        if(crossing){
          // Enter from the outer edges. Vary the inner animals' direction
          // and departure time so a row of the same species doesn't march.
          phase=col===0?.95:col===n-1?.45:((person.seed>>>4)%2)*.5+(person.seed%9)*.003;
          if(!isAir)f.depart=(person.seed%9)*.29;
        }
        // The savanna's foreground acacia covers the right end of the flight path.
        const inFront=isAir ? theme==='savanna' : ground>.87 || (narrow && (col===0 || col===n-1));
        const layer=inFront?1:2;
        Object.assign(f,{cx,cy,dx,dy,size,steps,cycle,rest,total,period,phase,
          layer,air:isAir,localTime:phase*period});
        position(f);
        if(f.depart)f.idle=true;
      }
    }
    return actors;
  }

  // At each end the animal rests for an integral number of animation cycles.
  function path(f,p) {
    const q=p*f.total;
    const {steps:n,rest:r}=f;
    const a=n, b=a+r, c=b+2*n, d=c+r;
    const idle=(q>=a && q<b) || (q>=c && q<d);
    const flip=p>=.25 && p<.75 ? -1 : 1;
    const untilTurn=(Math.abs(p%0.5-.25))*f.period;
    const turn=1-.34*clamp(1-untilTurn/.19,0,1);
    let x;
    if (f.air || f.item.gait==='paddle') x=Math.sin(p*TAU);
    else {
      let t=q;
      if (f.item.gait==='hop') {
        // Hold still during crouch and follow-through, travel while airborne.
        const u=clamp((q%1-.105)*2,0,1);
        t=Math.floor(q)+u*u*(3-2*u);
      }
      x=q<a ? t/n : q<b ? 1 : q<c ? 1-(t-b)/n : q<d ? -1 : -1+(t-d)/n;
    }
    const v=p*TAU;
    const flutter=f.item.gait==='flutter';
    const y=f.dy*(.77*Math.sin(2*v+f.phase*TAU) + .23*Math.sin((flutter?7:3)*v));
    const pitch=f.air ? (flutter?8:5)*Math.cos(v*2+f.phase*TAU) : 0;
    return {x:x*f.dx,y,pitch,idle,flip,turn};
  }

  function position(f) {
    const p=f.localTime%f.period/f.period;
    const step=path(f,p);
    f.x=f.cx+step.x;
    f.base=f.cy+step.y;
    f.y=f.base-(f.air?0:f.item.height*.46*f.size);
    f.flip=step.flip;
    f.turn=step.turn;
    f.pitch=step.pitch;
    f.idle=step.idle;
    f.frame=Math.floor((f.localTime/f.cycle)%1*16);
  }

  function keyframes(f) {
    const times=new Set([0,1]);
    if (f.air || f.item.gait==='paddle') {
      for (let i=0;i<40;i++) times.add(i/40);
    } else {
      for (const end of [f.steps,3*f.steps+f.rest]) {
        times.add(end/f.total);
        times.add((end+f.rest)/f.total);
      }
      if (f.item.gait==='hop') {
        for (let i=0;i<f.total;i++) {
          if (!path(f,(i+.5)/f.total).idle)
            for (const k of [.105,.23,.48,.605]) times.add((i+k)/f.total);
        }
      }
    }
    return [...times].sort((a,b)=>a-b).map(p=>({p,...path(f,p)}));
  }

  function tick(scene,dt) {
    scene.time+=dt;
    if (scene.call && scene.time-scene.call.start>1.6)scene.call=null;
    if(scene.tracks)scene.tracks=scene.tracks.filter(mark=>scene.time-mark.at<1.45);
    for (const f of scene.fish) {
      // Freeze this patrol clock, including the turn and waterline. The
      // eight hand-drawn poses take two slow breaths before walking on.
      if(f.nap!=null){
        f.nap+=dt;
        if(scene.held!==f && !f.visit && f.nap<2*8*.36)continue;
        f.nap=null;
      }
      if (scene.held===f || f.meeting) continue;
      if(scene.time<f.depart && !f.visit){
        f.frame=Math.floor((scene.time/f.cycle)%1*16);
        continue;
      }
      if (f.visit) {
        approach(f,dt);
      } else {
        f.localTime+=dt;
        position(f);
        // Pick a clear resting spot. Passing by a sleeper remains possible.
        if(!f.hidden && scene.time>=f.napAt && !f.visit && !f.interest &&
            !scene.fish.some(g=>g!==f && !g.hidden && (g.nap!=null ||
              Math.hypot(g.x-f.x,g.y-f.y)<(g.size+f.size)*23))){
          f.nap=0;
          f.napAt=scene.time+24+f.person.seed%13;
          f.idle=true;
          f.turn=1;
        }
      }
      if(f.air || f.idle || f.hidden)continue;
      if (!f.print || Math.abs(f.x-f.print.x)>=f.size*f.item.stride*.48) {
        const water=f.item.gait==='paddle';
        const mark={x:f.x-f.flip*f.size*12, y:f.base+(f.print?.side?1:-1)*f.size,
          size:f.size,side:!f.print?.side,water,at:scene.time};
        f.print=mark;
        (scene.tracks??=[]).push(mark);
        if(scene.tracks.length>60)scene.tracks.shift();
      }
    }
  }

  function drop(scene,x,y) {
    scene.call={start:scene.time,x,y};
    const f=scene.fish.filter(a=>!a.hidden).sort((a,b)=>
      Math.hypot(x-a.x,y-a.y)-Math.hypot(x-b.x,y-b.y))[0];
    if(!f)return;
    const {width:w,height:h}=scene;
    const margin=Math.max(32*f.size,w*.15);
    const tx=clamp(x,margin,w-margin);
    const ty=f.air ? clamp(y,Math.max(h*.16,27*f.size),h*.65) :
      f.item.gait==='paddle'?clamp(y,h*.66,h*.88):f.base;
    const back=f.visit?.back||[f.x,f.base];
    // Retargeting replaces the excursion, keeping the same patrol waypoint.
    f.visit={back,from:[f.x,f.base],to:[tx,ty],t:0,returning:false};
  }

  function approach(f,dt) {
    const v=f.visit;
    v.t+=dt;
    const dx=v.to[0]-v.from[0], dy=v.to[1]-v.from[1];
    const steps=clamp(Math.round(Math.hypot(dx,dy)/(f.size*f.item.stride)),1,24);
    const duration=clamp(steps*f.cycle*.57,.55,5.5);
    const u=Math.min(1,v.t/duration);
    let progress=u;
    if(f.item.gait==='hop'){
      const p=u*steps, air=clamp((p%1-.105)*2,0,1);
      progress=(Math.floor(p)+air*air*(3-2*air))/steps;
    }
    f.x=v.from[0]+dx*progress;
    f.base=v.from[1]+dy*progress;
    if(f.air) f.base-=Math.sin(u*Math.PI)*f.size*6;
    f.y=f.base-(f.air?0:f.item.height*.46*f.size);
    if(dx)f.flip=Math.sign(dx);
    f.turn=1-.25*clamp(1-v.t/.2,0,1);
    f.pitch=f.air?clamp(dy/Math.max(30,Math.abs(dx))*17,-12,12):0;
    f.idle=u>=1;
    f.frame=Math.floor((f.idle?(v.t-duration)*.7:u*steps)%1*16);
    if (v.returning && u===1){
      f.visit=null;
      position(f);
    } else if (v.t>duration+1.45) {
      v.returning=true;
      v.from=v.to;
      v.to=v.back;
      v.t=0;
    }
  }

  function hit(scene,x,y) {
    let best, distance=Infinity;
    for (const f of scene.stack??scene.fish) {
      if (f.hidden) continue;
      const rx=Math.max(19,f.size*26);
      const ry=Math.max(17,f.size*f.item.height*.48);
      const d=((f.x-x)/rx)**2+((f.y-y)/ry)**2;
      if(d<=1 && (scene.stack || d<distance)){best=f;distance=d;}
    }
    return best;
  }

  return {LIMIT,layout,path,position,tick,hit,keyframes,drop};
});
