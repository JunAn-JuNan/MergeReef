/* A tiny joint rig shared by Canvas and SVG. Pixel runs are assigned to
 * moving parts, so the head stays readable while the tail beats. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./species.js'));
  else root.ReefPoses = factory(root.ReefSpecies);
})(globalThis, species => {
  'use strict';
  const joints = {
    tail:    [6,7, 16, .73, .4, .14, .05],
    streamer:[8,7, 16, 1.29, .2, .16, .08],
    fluke:   [6,8, 18, 1.27, .5, .11, .07],
    flipper: [11,9,21, 1.74, .1, .04, .06],
    paw:     [12,10,12,.92, .1, 0, .04],
    tendril: [11,9, 9, 1.87, .8, .05, .17],
    fringeL: [5,9, 17,1.87, .33, .1, .25],
    fringeR: [15,9,-17,1.87, .74, .1, .25],
    tentacle:[10,9, -9,1.16, .4, .09, .15],
    ear:     [11,5, 4, 1.3, .4, .08, .15],
    gill:    [11,4, 4, 1.39, .3, .08, .14],
    gillL:   [8,5, -12, 1.39, .3, .1, .18],
    gillR:   [16,5, 12, 1.39, .5, .1, .18],
    kick:    [8,11,-18,.92, .16, .08, .08],
    breath:  [13,3, 0, 2.79, .7, .2, .28],
    bell:    [10,9, 0, 1.87, .1, .07,-.09],
    wing:    [12,7, 4, 1.65, .6, .03, .25],
    lowerWing:[12,8,-4,1.65,.84,.05,.26],
    puff:    [10,7, 0, 3.61, .4, .11, .15],
    antenna: [12,4, 7, 1.7, .4, .03, 0],
    coil:    [10,9, 9, 1.48, .3, .05, .04],
    fins:    [9,7, 3, .97, .5, .04, .06],
    claw:    [11,9, 5, 1.32, .8, .06, .07],
    dorsal:  [11,4, 6, 1.55, .1, .04, .09],
    banner:  [11,4, 9, 1.86, .25, .05, .11],
    angelL:  [7,7, 21, .87, .25, .14, .15],
    angelR:  [13,7,-21,.87, .31, .14, .15],
    body:    [10,7, 0, 1, 0, 0, 0]
  };

  function joint(id,x,y) {
    switch (id) {
      case 'narwhal': case 'beluga': return x<5?'fluke':y>=10 && x>=7 && x<15?'flipper':'body';
      case 'seaangel': return x<7?'angelL':x>12?'angelR':y>9?'tendril':'body';
      case 'oarfish': return x<8?'streamer':y<4?'banner':y>8?'fins':'body';
      case 'cuttlefish': return x>=16 && y>6?'fringeR':y<=3?'wing':y>8?'lowerWing':'body';
      case 'seadragon': return x<6?'gillL':y>8?'coil':y<3?'antenna':'body';
      case 'goldfish': return x<7?'streamer':y<3?'dorsal':y>9?'fins':'body';
      case 'tadpole': return x<8?'streamer':'body';
      case 'medaka': return x<6?'tail':y>8?'fins':'body';
      case 'nautilus': return y>9?(x<12?'tentacle':x<16?'tendril':'fringeR'):'body';
      case 'vampire': return y<9?(x<5||x>14?'ear':'body'):x<7?'fringeL':x>12?'fringeR':'tentacle';
      case 'barreleye': return x<6?'tail':y>8?'flipper':'body';
      case 'parrotfish': return x<5?'tail':y<=3?'dorsal':y>9?'fins':'body';
      case 'lobster': return y<3?'antenna':x<6?'fringeL':x>=14?'fringeR':y>=10?'coil':'body';
      case 'sailfish': return x<5?'tail':y<5?'dorsal':y>8?'fins':'body';
      case 'mandarin': return x<5?'tail':y<=4?'dorsal':y>9?'fins':'body';
      case 'idol': return y<4?'banner':x<5?'tail':y>10?'lowerWing':'body';
      case 'dolphin': return x<5?'fluke':y>=9 && x>=8 && x<=12?'flipper':'body';
      case 'mochi':
        if (x<5 && y>=4) return 'fluke';
        if (x<=9 && y<=3 || x<=7 && y<=5) return 'gillL';
        if (x>=14 && y<=3 || x>=17 && y<=5) return 'gillR';
        if (y>=11) return x<11?'kick':'paw';
        break;
      case 'orchid': return y<9?'bell':x<7?'fringeL':x>=13?'fringeR':'tendril';
      case 'dumbo':
        if ((x<6 || x>13) && y<=6) return 'ear';
        // fall through for the three separately timed arms
      case 'ember': return y<9?'body':x<7?'fringeL':x>=13?'fringeR':'tentacle';
      case 'pearl': return x<7 ? 'fluke' : y<5 ? 'wing' : y>8 ? 'lowerWing' : 'body';
      case 'pistachio': return y<9?'body':x<8?'kick':'flipper';
      case 'tux': return x<7 && y>4 ? 'flipper' : y>=11 ? 'paw' : 'body';
      case 'prawn': return y<3 ? 'antenna' : x<5 ? 'tail' : y>=10 ? 'paw' : 'body';
      case 'pumpkin': return y>=11 ? (x<10?'kick':'paw') : y>=6 && (x<5 || x>=15) ? 'claw' : 'body';
      case 'midnight':
        if (y<5 && x>=9) return 'antenna';
        return x<=5 ? 'tail' : 'body';
      case 'mint':
        if(y<4 && x>9)return 'breath';
      case 'orion': case 'ice': case 'saw':
        return x<6 ? 'fluke' : y>=10 && x>7 && x<15 ? 'flipper' : 'body';
      case 'luna': return y<4 || y>=10 ? 'fins' : 'body';
      case 'bamboo': return y>=8 ? 'coil' : 'body';
      case 'ribbon': case 'silk': return x<8 ? 'streamer' : y>10 ? 'fins' : 'body';
      case 'poppy': return x<6 ? 'tail' : y<4 ? 'dorsal' : y>=10 ? 'fins' : 'body';
      case 'bubble': return x<5 ? 'tail' : 'puff';
      default: return x<6 ? 'tail' : y<4 ? 'dorsal' : y>=11 ? 'fins' : 'body';
    }
    return 'body';
  }

  function parts(item) {
    const groups = new Map();
    for (const [x,y,w,ink] of species.runs(species.validate(item))) {
      for (let i=x; i<x+w;) {
        const key = joint(item.id,i,y);
        let end = i+1;
        while (end<x+w && joint(item.id,end,y)===key) end++;
        if (!groups.has(key)) groups.set(key,[]);
        groups.get(key).push([i,y,end-i,ink]);
        i = end;
      }
    }
    return [...groups].sort(([a],[b])=>Number(a==='body')-Number(b==='body'));
  }

  // Leave a one-pixel overlap under moving joints. Only copy pixels on
  // shared edges so holes in the drawing and detached spray stay clear.
  function layers(item) {
    const groups = parts(item);
    const grid = Array.from({length:species.HEIGHT},()=>Array(species.WIDTH));
    for (const [part,runs] of groups) {
      for (const [x,y,w] of runs) grid[y].fill(part,x,x+w);
    }
    const overlap = [];
    for (const [part,runs] of groups) {
      if (part==='body') continue;
      for (const [x,y,w,ink] of runs) {
        for (let i=x; i<x+w; i++) {
          const near = [grid[y][i-1],grid[y][i+1],grid[y-1]?.[i],grid[y+1]?.[i]];
          if (near.some(key=>key && key!==part)) overlap.push([i,y,1,ink]);
        }
      }
    }
    return overlap.length ? [['body',overlap],...groups] : groups;
  }

  // A short power stroke and a slower recovery, sampled by both renderers.
  const stroke = {
    bell:[-1,-.86,.67,1,.62,.22,-.07,-.52],
    puff:[-.74,-.85,-.92,-.85,.29,1,.61,-.1],
    breath:[-1,-1,-.56,1,.85,.42,-.26,-1],
    flipper:[-1,-.3,.66,1,.75,.3,-.15,-.76],
    tail:[-1,-.48,.67,1,.58,-.16,-.8,-.91]
  };
  const wave = [-1,-.707,0,.707,1,.707,0,-.707];
  function pose(key,t) {
    const [x,y,r,d,phase,sx,sy] = joints[key];
    const sequence=stroke[key]||wave;
    const n=((t/d + (phase+.5)/2)%1+1)%1*8;
    const step=Math.floor(n);
    const beat=sequence[step]+(sequence[(step+1)%8]-sequence[step])*(n-step);
    return {x,y,angle:r*beat,sx:1+sx*beat,sy:1+sy*beat};
  }

  function style(used=Object.keys(joints)) {
    const fmt=value=>+value.toFixed(3);
    return [...used].filter(key=>key!=='body').map(key=>{
      const [x,y,r,d,p,sx,sy]=joints[key];
      const beats=stroke[key]||wave;
      const frames=beats.map((k,i)=>(i?i*12.5+'%':'0%,100%')+
        `{transform:rotate(${fmt(r*k)}deg) scale(${fmt(1+sx*k)},${fmt(1+sy*k)})}`).join('');
      return `.part-${key}{transform-origin:${x}px ${y}px;animation:pose-${key} ${d}s linear ${fmt(-d*(p+.5)/2)}s infinite}`+
        `@keyframes pose-${key}{${frames}}`;
    }).join('\n');
  }

  function gait(id) {
    if (['dumbo','orchid','ember','bamboo','tux','seaangel','cuttlefish','seadragon',
      'nautilus','vampire'].includes(id)) return 'pulse';
    if (['mint','ice','orion','pearl','pistachio','saw','dolphin','idol','narwhal',
      'beluga','oarfish','goldfish','barreleye'].includes(id)) return 'glide';
    if (['prawn','pumpkin','bubble','lobster'].includes(id)) return 'scuttle';
    return 'dart';
  }

  return { parts, layers, pose, style, gait };
});
