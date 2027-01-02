/* The same simulation is used for the live aquarium and its still previews. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.ReefMotion = factory();
})(globalThis, () => {
  'use strict';
  const TAU = Math.PI * 2;
  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const LIMIT = 24;
  const SCATTER = .42;
  const available = (c,height) => !c.eaten && c.age<5 && (c.age<SCATTER || c.y<height*.91);

  // Staggered territories prevent a pile of sprites at t=0. Body size is
  // bounded so a high-volume author never obscures newer contributors.
  function layout(people, width, height, roam=false) {
    const narrow = width < height * 1.55;
    const n = people.length;
    const cols = n < 2 ? 1 : Math.min(n, Math.ceil(Math.sqrt(n * (narrow ? .79 : 1.48))));
    const rows = Math.ceil(n / cols);
    const left = width * (narrow ? .096 : .064);
    const top = Math.max(50, height * .13);
    const room = height - top - Math.max(59, height * .19);
    const cellH = room / rows;
    const cellW = (width - left*2) / cols;
    return people.map((person, i) => {
      const row = Math.floor(i/cols), col = i%cols;
      const slots = Math.min(n-row*cols, cols);
      const scale = Math.min(cellW / 28, cellH / 16, width / (n <= 2 ? 88 : (narrow?80:138)), height / 50);
      const size = Math.max(1.5, scale * (.85 + Math.min(1, Math.log2(1+person.entries.length)/4)*.21));
      const phase = (person.seed%499) / 499 * TAU;
      const baseX = left+(width-2*left)*(col+.5)/slots;
      const baseY = top + cellH*(row+.5) + cellH*.07*Math.sin(i*4.8);
      const travel = n === 1 ? width*(narrow?.265:.32) : Math.min(cellW*.34, (cellW - size*20)*.47);
      const dx = Math.max(2, travel);
      const dy = n===1 ? height*.145 : Math.min(cellH*.22, height*.08);
      const speed = (.31 + ((person.seed>>>4) % 97)/320) * (n === 1 ? .46 : 1);
      // Keep lower paths in front of the coral beds. Only shallow patrols
      // can safely pass behind buildings and other tall landmarks.
      const deepest = (baseY + dy + 4*size) / height;
      const layer = deepest > .54 || i%3===1 ? 1 : i%3===0 && deepest<.38 ? 0 : 2;
      const range=roam && slots>1 ? cellW*.76 : dx;
      return { person, baseX, baseY, dx, dy, range, layer, size:size*[.92,1.04,1][i%3], phase, speed,
        x: baseX + Math.sin(phase)*dx, y: baseY + Math.sin(phase*2)*dy,
        flip: Math.cos(phase)<0 ? -1 : 1, interest: null, clock:0, swim:phase, beat:phase };
    });
  }

  function tick(scene, dt) {
    const { fish, width, height } = scene;
    scene.time += dt;
    for (const crumb of scene.crumbs) {
      crumb.age += dt;
      const u=1-Math.max(0,1-crumb.age/SCATTER)**3;
      crumb.x=lerp(crumb.fromX,crumb.toX,u)+Math.sin(crumb.age*4+crumb.phase)*u*4;
      crumb.y=lerp(crumb.fromY,crumb.toY,u)+height*.064*crumb.age;
    }
    for (const f of fish) {
      if (f.meeting) continue;
      if(f.nap!=null){
        if(scene.held===f || f.interest){
          f.nap=null;
          f.napAt=scene.time+18+f.person.seed%13;
        } else {
          f.nap+=dt;
          if(f.nap<2*8*.36)continue;
          f.nap=null;
          f.napAt=scene.time+24+f.person.seed%13;
        }
      }
      // Pause the patrol clock on hover, so resuming cannot sling an animal
      // across the screen to catch up with elapsed wall time.
      if (scene.held===f) {
        f.beat+=dt*.58;
        continue;
      }
      const t=f.clock+=dt;
      const duration=5.8+(f.person.seed%43)*.09;
      const u=(t/duration+f.phase/TAU)%1;
      const lunge=Math.exp(-((u-.19)**2)/.006);
      const coast=Math.exp(-((u-.72)**2)/.015);
      const wave=Math.sin(t*3.36+f.phase);
      const effort={
        dart:.79+1.83*lunge-.59*coast,
        pulse:.59+.31*wave,
        glide:.82+.17*Math.sin(t*1.4+f.phase),
        scuttle:.79+.32*Math.cos(t*4)-.36*coast
      }[f.gait]||1;
      f.beat+=dt*(f.interest?1.6:clamp(.44+.67*effort,.5,1.97));
      const a=f.swim+=dt*f.speed*effort;
      const drift=Math.sin(a*2)*.71+.32*Math.sin(a*1.3+t*.9);
      const waveX=Math.sin(a);
      const room=(waveX<0?f.baseX:width-f.baseX)-f.size*10-width*.07;
      const reach=Math.max(f.dx,Math.min(room,f.range));
      let tx=f.baseX+waveX*lerp(f.dx,reach,Math.min(1,t/2));
      let ty=f.baseY+drift*f.dy;
      if(f.gait==='pulse')ty+=wave*f.size*1.8;
      if(f.gait==='glide')ty+=Math.sin(a*2-.42)*f.size*1.35;
      if(f.gait==='dart')ty-=lunge*f.size*1.25;
      if(f.gait==='scuttle')ty+=Math.sin(t*3+f.phase)*f.size*.8;
      f.depth=clamp(1+.076*Math.sin(a*1.58+f.phase)+.07*lunge,.86,1.12);
      let k = 4;
      const food = f.interest;
      if (food && available(food,height)) {
        if(food.age>=food.delay) {
          tx=food.age<SCATTER?food.toX:food.x;
          ty=food.age<SCATTER?food.toY:food.y;
          k=3;
          if (food.age>=.35 && Math.hypot(f.x-food.x,f.y-food.y)<f.size*6) {
            food.eaten=true;
            f.ateAt=scene.time;
          }
        }
      } else f.interest = null;
      tx = clamp(tx, f.size*10 + 3, width - f.size*10 - 3);
      ty = clamp(ty, f.size*7 + 3, height - f.size*7 - 3);
      if (Math.abs(tx - f.x) > .6 && f.flip!==Math.sign(tx-f.x)) {
        f.flip = Math.sign(tx - f.x);
        f.turned = t;
      }
      f.turn = 1-Math.max(0,.44-2.3*(t-(f.turned ?? -1)));
      const pitch = clamp((ty-f.y)/Math.max(9,Math.abs(tx-f.x))*.4,-.28,.28);
      f.pitch = lerp(f.pitch || 0,pitch,1-Math.exp(-5*dt));
      const maxSpeed=(f.interest ? .84 : .43)*width;
      const ratio = Math.min(1-Math.exp(-k*dt),maxSpeed*dt/Math.max(1,Math.hypot(tx-f.x,ty-f.y)));
      f.x = lerp(f.x, tx, ratio);
      f.y = lerp(f.y, ty, ratio);
      if(f.napAt!=null && scene.time>=f.napAt && !f.interest &&
          !scene.fish.some(other=>other!==f && other.nap!=null)){
        f.nap=0;
        f.napAt=scene.time+24+f.person.seed%13;
        f.pitch=0;
      }
    }
    scene.crumbs = scene.crumbs.filter(c=>available(c,height));
  }

  function drop(scene, x, y) {
    const { width, height } = scene;
    const near = scene.fish.filter(f=>!f.hidden).sort((a,b) =>
      Math.hypot(a.x-x, a.y-y) - Math.hypot(b.x-x, b.y-y)).slice(0, 5);
    const n=near.length;
    if(!n)return;
    // Scatter towards separate points around the splash. Match the angular
    // order of approaching swimmers so they needn't all cross the center.
    const size=Math.max(...near.map(f=>f.size));
    const rx=n===1?0:Math.min(width*.23,size*(n>=4?17:12));
    const ry=n<=2?0:Math.min(height*.19,size*(n>=4?12:9));
    const cx=clamp(x,rx+size*10,width-rx-size*10);
    const cy=clamp(y,ry+size*7,height*.72-ry);
    const angle=f=>Math.atan2(f.y-cy,f.x-cx);
    near.sort((a,b)=>angle(a)-angle(b));
    const slots=near.map((_,i)=>{
      const phase=i*TAU/n-(n>2?Math.PI/2:0);
      return {toX:cx+rx*Math.cos(phase),toY:cy+ry*Math.sin(phase),phase};
    });
    let first=0,shortest=Infinity;
    for(let start=0;start<n;start++){
      const cost=near.reduce((sum,f,i)=>{
        const q=slots[(i+start)%n];
        return sum+(f.x-q.toX)**2+(f.y-q.toY)**2;
      },0);
      if(cost<shortest){first=start;shortest=cost;}
    }
    near.forEach((f,i)=>{
      const food={x,y,fromX:x,fromY:y,...slots[(i+first)%n],age:0,delay:.06+(f.person.seed%15)*.015};
      f.interest = food;
      scene.crumbs.push(food);
    });
    // Only keep active portions. A repeated click replaces a previous route.
    const active=new Set(scene.fish.map(f=>f.interest));
    scene.crumbs=scene.crumbs.filter(crumb=>active.has(crumb));
  }

  function hit(scene, x, y) {
    let best, distance = Infinity;
    for (const f of scene.stack??scene.fish) {
      if (f.hidden) continue;
      const fx = Math.max(22, 10*f.size), fy = Math.max(22, 7*f.size);
      const d = ((f.x-x)/fx)**2 + ((f.y-y)/fy)**2;
      if (d <= 1.1 && (scene.stack || d < distance)) { best = f; distance = d; }
    }
    return best;
  }

  return { LIMIT, layout, tick, drop, hit };
});
