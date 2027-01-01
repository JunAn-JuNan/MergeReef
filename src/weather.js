/* Small movements reveal the depth of each landscape. Every particle is
 * derived from the theme, avoiding remote assets or nondeterministic SVGs. */
(function(root,factory){
  if(typeof module==='object'&&module.exports)module.exports=factory();
  else root.ReefWeather=factory();
})(globalThis,()=>{
  'use strict';
  const modes={
    desert:['sand','ember'], savanna:['seed','ember'],wetland:['petal','ripple','spark'],
    rainforest:['cascade','leaf','spark'],lagoon:['glow'],twilight:['glow'],
    abyss:['spark'],lotus:['petal'],arctic:['snow'],ruins:['petal','glow']
  };
  // Ink, native-pixel marks, duration, displacement, mid-flight drift, spin.
  const effects={
    petal:['#ffb1cb',[[0,0,3,2],[2,-1,2,2]],8.7,42,111,14,-2,270],
    leaf:['#b5eb64',[[-2,-1,2,2],[0,0,3,2],[2,2,2,1]],6,38,88,19,-4,255],
    cascade:['#edfff1',[[0,0,1,9],[1,2,1,4]],.94,0,59,0,0,0],
    ripple:['#fff1bd',[[-11,0,8,1],[2,0,8,1],[-7,2,12,1]],3.7,3,1,0,2,0],
    seed:['#fff198',[[0,0,5,1],[4,-1,2,1]],6.2,111,22,-5,-17,80],
    sand:['#ffdf84',[[0,0,13,1],[-4,2,6,1]],3.2,138,-5,-12,-4,0],
    ember:['#fff4af',[[0,0,2,2]],7.7,46,-49,19,9,0],
    spark:['#f8ff8a',[[-2,0,5,1],[0,-2,1,5]],4.7,7,-8,5,1,0],
    glow:['#b3fbff',[[0,0,2,2]],7,-19,-76,12,-4,0],
    snow:['#f5ffff',[[0,0,2,2],[-2,-2,1,1]],8.3,10,94,11,-4,0]
  };
  const sizes={cascade:15,snow:13,glow:8,petal:9,leaf:7,ripple:10,spark:9,sand:7,seed:9,ember:9};
  const num=n=>+n.toFixed(2);

  function generator(seed) {
    return ()=>{
      seed=(seed*16807)%2147483647;
      return seed/2147483647;
    };
  }

  function particles(theme,small=false) {
    const out=[],width=small?240:480, height=small?228:204;
    const random=generator(49);
    for(const key of modes[theme]||[]){
      const [tint,marks,life,dx,dy,wx,wy,rotation]=effects[key];
      const count=sizes[key];
      for(let j=0;j<count;j++){
        const u=random(),v=random();
        let x=(.05+.90*u)*width,y=(.11+.62*v)*height;
        if(key==='sand') {x=u*width-72;y=(.76+.18*v)*height;}
        if(key==='seed'){x=u*width-55;y=(.54+.31*v)*height;}
        if(key==='cascade'){
          const major=j%4!==0;
          x=width*((major?.57:.494)+(u-.5)*(major?.056:.019));
          y=height*(major?.407:.432)+v*3;
        }
        if(key==='spark' || key==='ripple')y=(key==='spark'?.33+.4*v:.65+.21*v)*height;
        if(key==='petal' || key==='leaf'||key==='snow')y=(.04+v*.34)*height;
        if(key==='glow')y=(.52+v*.43)*height;
        const color=theme==='abyss'?'#83fcff':theme==='twilight'?'#ffd3a9':tint;
        const duration=life*(.78+.44*random());
        out.push({key,x:num(x),y:num(y),color,marks,dx,dy,wx,wy,rotation,
          duration:num(duration),delay:num(duration*random())});
      }
    }
    return out;
  }

  function sample(o,p) {
    const drift=1-Math.abs(2*p-1);
    const size=o.key==='ripple'?.18+1.4*p:o.key==='spark'?.5+drift*.9:1;
    return {x:o.dx*p+o.wx*drift, y:o.dy*p+o.wy*drift, angle:o.rotation*p,
      size,alpha:drift*(o.key==='spark'?.98:o.key==='sand'?.52:.82)};
  }

  function svg(theme,style){
    const seen=new Set();
    const marks=particles(theme).map(o=>{
      const {key,delay,duration,color}=o;
      if(!seen.has(key)){
        const frames=[0,.5,1].map(p=>{
          const {x,y,size,alpha,angle}=sample(o,p);
          return p*100+'%{opacity:'+num(alpha)+';transform:translate('+x+'px,'+y+'px) rotate('+
            angle+'deg) scale('+num(size)+')}';
        });
        style.push('@keyframes air-'+key+'{'+frames.join('')+'}');
        seen.add(key);
      }
      const path=o.marks.map(([x,y,w,h])=>'M'+x+' '+y+'h'+w+'v'+h+'h-'+w+'Z').join('');
      return '<g transform="translate('+o.x+' '+o.y+')"><path opacity="0" fill="'+color+'" d="'+path+
        '" style="animation:air-'+key+' '+duration+'s linear -'+delay+'s infinite"/></g>';
    });
    return '<g transform="scale(2)" pointer-events="none" shape-rendering="crispEdges">'+marks.join('')+'</g>';
  }

  function draw(ctx,particles,w,h,t,small) {
    ctx.save();
    ctx.scale(w/(small?240:480),h/(small?228:204));
    for(const o of particles) {
      const {x,y,size,alpha,angle}=sample(o,(t+o.delay)%o.duration/o.duration);
      ctx.save();
      ctx.translate(Math.round(o.x+x),Math.round(o.y+y));
      ctx.rotate(angle*Math.PI/180);
      ctx.scale(size,size);
      ctx.globalAlpha=alpha;
      ctx.fillStyle=o.color;
      for(const mark of o.marks) ctx.fillRect(...mark);
      ctx.restore();
    }
    ctx.restore();
  }
  // Current UTC day (through now) and six previous days. Count each active
  // date once, however many commits were pushed or PRs merged on that date.
  function climate(data,{bots=false,now=Date.now()}={}) {
    const pulls=Array.isArray(data?.pulls);
    const rows=pulls?data.pulls:data?.commits;
    if(!Array.isArray(rows) || !Number.isFinite(+now))return null;
    const day=86400000, start=Math.floor(now/day)-6;
    const active=new Set();
    let count=0, observed=false;
    for(const row of rows) {
      if(!row || (!bots && (row.bot || /\[bot\]$/i.test(row.author))))continue;
      const time=Date.parse(pulls?row.mergedAt:row.committedAt);
      if(!Number.isFinite(time) || time>now)continue;
      observed=true;
      const date=Math.floor(time/day);
      if(date>=start) {
        active.add(date);
        count++;
      }
    }
    if(!observed)return null;
    const days=active.size;
    return {days,count,kind:days===0?'night':days<3?'dawn':days<5?'sun':'rain'};
  }

  // Source of the light in each landscape, aligned to art/landscapes.py.
  const sky={desert:[.63,.33,28],savanna:[.38,.36,32],wetland:[.65,.375,21],rainforest:[.54,.18,0]};
  const light={
    night:['#080e40ed','#283874ad','#18274780'],
    dawn:['#fa7d9269','#fff4d672','#ffcfb00a'],
    sun:['#ffdf672e','#ffe5a010','#ffae3b10'],
    rain:['#142b58bb','#48628966','#222c5029']
  };

  // Independent jitter for each axis, generated once instead of every frame.
  const jitter=generator(7241);
  const scatter=Array.from({length:100},()=>[jitter(),jitter()]);

  function crescent(ctx,theme,w,h) {
    const [x,y,r]=sky[theme];
    if(!r)return; // The dense rainforest canopy hides the sun.
    // Trace the lit rim of the existing disc. Leave the bottom behind hills.
    ctx.fillStyle='#c4e6ff';
    const dx=Math.round(r*.11),dy=Math.round(r*.25);
    for(let d=1-r;d<r;d++) {
      const outer=Math.round(Math.sqrt(r*r-d*d));
      const inner=Math.round(Math.sqrt(Math.max(0,r*r-(d-dy)**2)));
      const rim=d<dy-r?outer*2:Math.min(outer*2,dx+outer-inner);
      if(rim<=0)break;
      ctx.globalAlpha=.91-.24*(1+d/r);
      ctx.fillRect(Math.round(w*x)-outer,Math.floor(h*y)+d,rim,1);
    }
  }

  // Canvas-only weather uses the scene clock, so paused and still frames
  // keep all effects. Work is bounded by the native resolution, not history.
  function atmosphere(ctx,theme,kind,w,h,time,small) {
    if(!Object.hasOwn(light,kind) || !Object.hasOwn(modes,theme))return;
    const width=small?240:480, height=small?228:204;
    const water=!Object.hasOwn(sky,theme);
    const sand=kind==='rain' && theme==='desert';
    const snow=kind==='rain' && theme==='arctic';
    const surge=kind==='rain' && water && !snow;
    const colors=sand?['#9e472787','#ffae3d4d','#f99c372e']:light[kind];
    ctx.save();
    ctx.scale(w/width,h/height);
    const shade=ctx.createLinearGradient(0,0,0,height);
    shade.addColorStop(0,colors[0]);
    shade.addColorStop(.54,colors[1]);
    shade.addColorStop(1,colors[2]);
    ctx.fillStyle=shade;
    ctx.fillRect(0,0,width,height);

    if(kind==='night' && !water)crescent(ctx,theme,width,height);
    if(kind==='sun') {
      const [x,y]=water?[.5,0]:sky[theme];
      const glow=ctx.createRadialGradient(width*x,height*y,0,width*x,height*y,130);
      glow.addColorStop(0,water?'#beffff80':'#fffcb799');
      glow.addColorStop(1,water?'#afffff00':'#ffffc300');
      ctx.fillStyle=glow;
      ctx.fillRect(0,0,width,height);
      ctx.fillStyle=water?'#a1fffb':'#fffbbe';
      for(let i=-3;i<=3;i++){
        const drift=.045*Math.sin(time*.33+i);
        const origin=width*x+i*(water?25:5);
        const spread=i*.23+drift;
        const beam=water?16:6;
        ctx.globalAlpha=.09+.045*Math.cos(time*.81+i*4);
        ctx.beginPath();
        ctx.moveTo(origin,height*y);
        ctx.lineTo(origin+beam,height*y);
        ctx.lineTo(origin+spread*height+beam*2,height);
        ctx.lineTo(origin+spread*height,height);
        ctx.fill();
      }
    }

    // Fixed scatter with differing periods prevents synchronized loops.
    const n=(small?1:2)*(kind==='rain'?50:kind==='dawn'?10:26);
    for(let i=0;i<n;i++) {
      const [u,v]=scatter[i];
      const pulse=.5+.5*Math.sin(time*(.9+v)+i*3);
      if(kind==='night' || kind==='sun'){
        const star=kind==='night' && !water;
        const x=Math.round(width*u+(star?0:5*Math.sin(i+time*.53)));
        const y=Math.round(height*(star?.02+v*.34:.19+v*.62)+(star?0:8*pulse));
        if(star){
          const [cx,cy,r]=sky[theme];
          if((x-cx*width)**2+(y-cy*height)**2<(r+3)**2)continue;
        }
        ctx.globalAlpha=.24+.7*pulse;
        ctx.fillStyle=water?'#8cffff':star?'#f4f5ff':'#fffab5';
        ctx.fillRect(x,y,2,2);
        if(i%4===0 && pulse>.5) {
          ctx.fillRect(x-2,y,6,1);
          ctx.fillRect(x,y-2,1,6);
        }
      }else if(kind==='dawn'){
        const x=Math.floor((u*(width+140)+time*(3+v*5))%(width+140))-70;
        const y=Math.round(height*(.29+.39*v)+2*pulse);
        ctx.globalAlpha=.08+.07*pulse;
        ctx.fillStyle=water?'#d3fcff':'#fffbe9';
        ctx.fillRect(x-61,y,120,2);
        ctx.fillRect(x-39,y-3,72,3);
        ctx.fillRect(x-11,y-5,37,2);
      }else if(sand || surge){
        const x=Math.floor((u*(width+40)+time*(sand?132:60)*(1+v))%(width+40))-20;
        const y=Math.floor(height*(.16+.72*v)+9*Math.sin(x/40+v*17-time*1.7));
        ctx.fillStyle=sand?'#ffdf92':'#9afafa';
        ctx.globalAlpha=.27+.48*pulse;
        ctx.fillRect(x,y,2,2);
        ctx.globalAlpha*=.55;
        ctx.fillRect(x-5-i%13,y+1,5+i%13,1);
        ctx.fillRect(x-14,y+3,3,1);
      }else if(snow){
        const x=Math.round(width*u+7*Math.sin(time*.85+i));
        const y=Math.floor((height*v+time*(15+19*u))%height);
        ctx.fillStyle='#f2ffff';
        ctx.globalAlpha=.35+.48*pulse;
        ctx.fillRect(x,y,2,2);
        if(i%6===0)ctx.fillRect(x-1,y+1,4,1);
      }else{
        const ground=Math.floor(height*(.68+.31*(i%13)/13));
        const y=Math.floor((v*ground+time*(130+90*(i%7)/7))%ground);
        const x=Math.floor((u*width+width-y*.22)%width);
        ctx.fillStyle='#dfedff';
        ctx.globalAlpha=.31+.4*pulse;
        if(y<ground-9) {
          ctx.fillRect(x,y,1,4);
          ctx.fillRect(x+1,y-4,1,4);
        }else{
          ctx.fillRect(x-2,ground,6,1);
          ctx.fillRect(x+4,ground-2,1,1);
        }
      }
    }
    ctx.restore();
  }
  return {particles,sample,svg,draw,climate,atmosphere};
});
