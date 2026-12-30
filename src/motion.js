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

  // Staggered territories prevent a pile of sprites at t=0. Body size is
  // bounded so a high-volume author never obscures newer contributors.
  function layout(people, width, height) {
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
      return { person, baseX, baseY, dx, dy, layer, size:size*[.92,1.04,1][i%3], phase, speed,
        x: baseX + Math.sin(phase)*dx, y: baseY + Math.sin(phase*2)*dy,
        flip: Math.cos(phase)<0 ? -1 : 1, interest: null, clock:0, swim:phase, beat:phase };
    });
  }

  function tick(scene, dt) {
    const { fish, width, height } = scene;
    scene.time += dt;
    for (const crumb of scene.crumbs) {
      crumb.age += dt;
      crumb.y += dt * (height * .083);
      crumb.x += dt * Math.sin(crumb.age*3 + crumb.y)*18;
    }
    for (const f of fish) {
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
      let tx=f.baseX+Math.sin(a)*f.dx;
      let ty=f.baseY+drift*f.dy;
      if(f.gait==='pulse')ty+=wave*f.size*1.8;
      if(f.gait==='glide')ty+=Math.sin(a*2-.42)*f.size*1.35;
      if(f.gait==='dart')ty-=lunge*f.size*1.25;
      if(f.gait==='scuttle')ty+=Math.sin(t*3+f.phase)*f.size*.8;
      f.depth=clamp(1+.076*Math.sin(a*1.58+f.phase)+.07*lunge,.86,1.12);
      let k = 4;
      const food = f.interest;
      if (food && !food.eaten && food.age < 5 && Math.abs(tx-food.x) < width*.8) {
        tx = food.x;
        ty = food.y;
        k = 3;
        if (Math.hypot(f.x-tx, f.y-ty) < f.size*6) {
          food.eaten = true;
          f.ateAt = scene.time;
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
    }
    scene.crumbs = scene.crumbs.filter(c => c.age < 5 && c.y < height*.91 && !c.eaten);
  }

  function drop(scene, x, y) {
    const { width, height } = scene;
    const near = scene.fish.filter(f=>!f.hidden).sort((a,b) =>
      Math.hypot(a.x-x, a.y-y) - Math.hypot(b.x-x, b.y-y)).slice(0, 5);
    near.forEach((f, index) => {
      const s = Math.min(width*.09, 61);
      const food = {
        x: clamp(x + Math.sin(index*2.4)*s, 14, width-14),
        y: clamp(y + Math.cos(index*2.4)*s*.46, 25, height*.75),
        age: 0
      };
      f.interest = food;
      scene.crumbs.push(food);
    });
    scene.crumbs = scene.crumbs.slice(-28);
  }

  function hit(scene, x, y) {
    let best, distance = Infinity;
    for (const f of scene.fish) {
      if (f.hidden) continue;
      const fx = Math.max(22, 10*f.size), fy = Math.max(22, 7*f.size);
      const d = ((f.x-x)/fx)**2 + ((f.y-y)/fy)**2;
      if (d <= 1.1 && d < distance) { best = f; distance = d; }
    }
    return best;
  }

  return { LIMIT, layout, tick, drop, hit };
});
