/* Canvas view. All positions are in CSS pixels, including on HiDPI displays. */
(function (root, motion, species, poses) {
  'use strict';

  const hearts = ['.11.11.', '1111111', '1111111', '.11111.', '..111..', '...1...'];
  const flakes = ['#fff4a1', '#ffa64d', '#eb7643'];
  const media = matchMedia('(prefers-reduced-motion: reduce)');
  const sprites = new Map();
  const sheets = new Map();

  function atlas(item,ready,nap=false) {
    const key=nap?'nap/'+item.id:item.id;
    if (!sheets.has(key)) {
      const img=new Image();
      img.src=(nap?root.ReefAssets.naps:root.ReefAssets.atlases)[item.id];
      sheets.set(key,img);
    }
    const img=sheets.get(key);
    if (!img.naturalWidth && ready) img.addEventListener('load',ready,{once:true});
    return img;
  }

  function wildBody(ctx,item,frame=0,idle=false) {
    const sheet=atlas(item);
    if(sheet.naturalWidth) ctx.drawImage(sheet,64*frame,idle?56:0,64,56,-32,-item.anchor,64,56);
  }

  function body(ctx,item,time) {
    if (!sprites.has(item.id)) {
      sprites.set(item.id,poses.layers(item).map(([part,runs])=>{
        const buffer = document.createElement('canvas');
        buffer.width = species.WIDTH;
        buffer.height = species.HEIGHT;
        const pen = buffer.getContext('2d');
        for (const [x,y,width,ink] of runs) {
          pen.fillStyle = ink;
          pen.fillRect(x,y,width,1);
        }
        return [part,buffer];
      }));
    }
    for (const [part,buffer] of sprites.get(item.id)) {
      const {x,y,angle,sx,sy} = poses.pose(part,time);
      ctx.save();
      ctx.translate(x-10,y-7);
      ctx.rotate(angle*Math.PI/180);
      ctx.scale(sx,sy);
      ctx.drawImage(buffer,-x,-y);
      ctx.restore();
    }
  }

  function heart(ctx, x, y) {
    ctx.fillStyle = '#ff758e';
    hearts.forEach((row, j) => {
      for (let i=0; i<row.length; i++) if (row[i]==='1') ctx.fillRect(x+i*3,y+j*3,3,3);
    });
    ctx.fillStyle='#ffe8da';
    ctx.fillRect(x+4,y+3,3,3);
  }

  function sleepMark(ctx,x,y,z,age) {
    ctx.save();
    const k=Math.max(2,Math.round(z*1.3));
    const u=age/(8*ReefRest.frame)%1;
    ctx.translate(Math.round(x+u*4*k),Math.round(Math.max(1,y-(5+4*u)*k)));
    ctx.globalAlpha=Math.min(1,u*5,(1-u)*5);
    for(const p of [1,0]){
      ctx.fillStyle=p?'#30234a':'#dcfbff';
      for(const [a,b,w] of [[0,0,4],[2,1,1],[1,2,1],[0,3,4]])
        ctx.fillRect(a*k-p,b*k-p,w*k+2*p,k+2*p);
    }
    ctx.restore();
  }

  function sleeping(ctx,f,age,anchor) {
    if(age==null || !root.ReefAssets.naps[f.item.id])return false;
    const sheet=atlas(f.item,null,true);
    if(!sheet.naturalWidth)return false;
    const frame=Math.floor(age/ReefRest.frame)%8;
    ctx.drawImage(sheet,frame*64,0,64,56,-32,-anchor,64,56);
    return true;
  }

  // Continue the short perch drawn into each flying sprite to the nearest
  // tree or bank. The two waders land directly on the water instead.
  function perch(ctx,f,width) {
    const id=f.item.id;
    if(ReefRest.wades(id))return;
    const {x,y,t,seconds}=f.landing;
    const side=x<width/2?-1:1;
    const length=Math.ceil(Math.min(x,width-x)/f.size);
    const reed=['firefly','dragonfly','ibis','morpho','atlasmoth'].includes(id);
    const join={flyingfox:9,atlasmoth:8,morpho:8,dragonfly:17,firefly:17,ibis:45,roller:41}[id]??43;
    const slope=join<28?-1:1;
    ctx.save();
    ctx.translate(Math.round(x),Math.round(y));
    ctx.scale(side*f.size,f.size);
    ctx.globalAlpha=Math.min(1,Math.max(0,(t/seconds-.62)*3));
    for(let i=18;i<=length;i+=3){
      const d=i-18;
      const top=join-30+slope*Math.floor(d*.22+Math.sin(d*.18));
      const thick=(reed?3:5)+Math.min(5,Math.floor(d/10));
      ctx.fillStyle=reed?'#173f3a':'#3f263e';
      ctx.fillRect(i,top,4,thick);
      ctx.fillStyle=reed?'#548c3f':'#854440';
      ctx.fillRect(i,top+1,4,thick-2);
      ctx.fillStyle=reed?'#aed958':'#db9556';
      ctx.fillRect(i,top+1,4,1);
    }
    ctx.restore();
  }

  function name(person) { return (person.local || person.star ? '' : '@') + person.author; }

  class Tank {
    constructor(canvas, controls) {
      this.canvas = canvas;
      this.ctx = canvas.getContext('2d', { alpha: true });
      this.controls = controls;
      this.scene = { fish:[], time:0, crumbs:[], width:960, height:408 };
      this.engine = motion;
      this.people = [];
      this.items = [];
      this.paused = media.matches;
      this.hovered = null;
      this.focus = null;
      this.choices = [];
      this.selected = null;
      this.navigating = false;
      this.featured = null;
      this.visible = true;
      this.last = 0;
      this.frame = null;
      this.frameStep = this.frameStep.bind(this);
      media.addEventListener('change', e => {
        if (e.matches && !this.paused) controls.pause(true);
      });
      this.planes = {};
      this.parallax = 0;
      this.target = 0;
      new ResizeObserver(() => this.resize()).observe(canvas);
      new IntersectionObserver(([entry]) => {
        this.visible = entry.isIntersecting;
        this.refresh();
      }).observe(canvas);
      document.addEventListener('visibilitychange', () => this.refresh());
      canvas.addEventListener('focus', () => {
        this.featured=null;
        this.navigating = canvas.matches(':focus-visible');
        if(this.navigating)this.release();
        this.draw();
      });
      canvas.addEventListener('blur', () => {
        this.navigating = false;
        this.draw();
      });
      canvas.addEventListener('keydown', e => {
        if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || e.isComposing || !this.selected) return;
        if (e.key === 'Enter') {
          e.preventDefault();
          if (!e.repeat) controls.select(this.selected);
          return;
        }
        if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
        e.preventDefault();
        this.navigating = true;
        this.release();
        const count = this.choices.length;
        const next = this.choices.indexOf(this.selected) + (e.key === 'ArrowRight' ? 1 : -1);
        this.choose((next + count) % count);
        this.draw();
      });
      canvas.addEventListener('pointermove', e => {
        if (e.pointerType === 'touch') return;
        this.featured=null;
        this.navigating=false;
        const [x,y] = this.point(e);
        this.target = x/this.scene.width-.5;
        this.pointer=[x,y];
        this.hover();
        if (this.paused) this.draw();
      });
      canvas.addEventListener('pointerleave', e => {
        if(e.pointerType==='touch' && this.hovered)return;
        this.target = 0;
        this.release();
        this.draw();
      });
      // A long press lets a phone user read the credit without following a link.
      let hold;
      const cancelHold=()=>clearTimeout(hold);
      canvas.addEventListener('pointerdown',e=>{
        this.featured=null;
        this.preview=false;
        cancelHold();
        if(e.pointerType!=='touch')return;
        this.navigating=false;
        this.release();
        const [x,y]=this.point(e);
        const actor=this.engine.hit(this.scene,x,y);
        if(!actor){this.draw();return;}
        this.scene.held=actor;
        hold=setTimeout(()=>{
          if(this.scene.held!==actor)return;
          this.preview=true;
          this.pointAt(actor);
          this.draw();
        },350);
      });
      canvas.addEventListener('pointerup',()=>{cancelHold();if(!this.preview)this.scene.held=this.hovered;});
      canvas.addEventListener('pointercancel',()=>{cancelHold();this.release();this.draw();});
      document.addEventListener('pointerdown',e=>{
        if(e.target!==canvas && (this.hovered||this.featured)){
          this.featured=null;
          this.release();
          this.draw();
        }
      });
      canvas.addEventListener('contextmenu',e=>{if(this.preview)e.preventDefault();});
      canvas.addEventListener('click', e => {
        if(this.preview){this.preview=false;return;}
        const [x,y] = this.point(e);
        const f = this.engine.hit(this.scene,x,y);
        if (f) controls.select(f.person);
        else if (controls.interact?.(x,y)) return;
        else if (this.treasure(x,y)) controls.treasure();
        else if (!this.paused) {
          ReefEncounters.finish(this.scene);
          this.engine.drop?.(this.scene,x,y);
        }
        else controls.pause(false);
      });
    }

    release() {
      this.pointer=null;
      this.hovered=null;
      this.scene.held=null;
    }

    // A shared link briefly follows its animal without taking keyboard focus
    // or holding the animal still. Real pointer and keyboard input take over.
    reveal(person) {
      const index=this.choices.indexOf(person);
      if(index<0)return;
      this.release();
      this.choose(index);
      this.featured=person;
      this.draw();
      clearTimeout(this.revealTimer);
      this.revealTimer=setTimeout(()=>{
        if(this.featured!==person)return;
        this.featured=null;
        this.draw();
      },8000);
    }

    // Keep accessible options in page order. Animation frames only paint the selection.
    syncChoices() {
      const people = this.scene.fish.filter(f => !f.hidden).map(f => f.person);
      if (this.hovered?.hidden) this.release();
      if (people.length === this.choices.length && people.every((p,i) => p === this.choices[i])) return;
      this.choices = people;
      if(this.featured && !people.includes(this.featured))this.featured=null;
      this.canvas.replaceChildren(...people.map((person,i) => {
        const option = document.createElement('span');
        option.id = 'swimmer-' + i;
        option.setAttribute('role','option');
        option.textContent = name(person);
        const detail=ReefCore.credit(person).detail;
        if(detail)option.setAttribute('aria-label',name(person)+' · '+detail);
        return option;
      }));
      this.choose(Math.max(0,people.indexOf(this.selected)));
    }

    choose(index) {
      this.selected = this.choices[index] || null;
      const previous = this.canvas.querySelector('[aria-selected="true"]');
      const option = this.canvas.children[index];
      if (previous === option) return;
      previous?.removeAttribute('aria-selected');
      if (!option) {
        this.canvas.removeAttribute('aria-activedescendant');
        return;
      }
      option.setAttribute('aria-selected','true');
      this.canvas.setAttribute('aria-activedescendant',option.id);
    }

    // Arrow keys, Enter and assistive technology follow the same credit
    // the visitor is reading, even after switching input devices.
    pointAt(actor) {
      if (actor && actor!==this.hovered && actor.item.gait) {
        // A walking animal needs the lead-in to its idle pose (e.g. rearing
        // up to look around). Preserve an idle cycle already in progress.
        this.hoverStart=this.scene.time;
        this.hoverFrame=actor.idle && actor.nap==null ? actor.frame : 0;
      }
      this.hovered=actor;
      this.scene.held=actor;
      if(actor && actor.person!==this.selected){
        const index=this.choices.indexOf(actor.person);
        if(index>=0)this.choose(index);
      }
    }

    hover() {
      if (!this.pointer) return;
      const [x,y]=this.pointer;
      this.pointAt(this.engine.hit(this.scene,x,y));
      this.canvas.style.cursor=this.hovered||this.treasure(x,y)?'pointer':'crosshair';
    }

    point(event) {
      const rect = this.canvas.getBoundingClientRect();
      return [event.clientX-rect.left, event.clientY-rect.top];
    }

    treasure(x,y) {
      if (this.wild) return false;
      const { width:w, height:h } = this.scene;
      const cx = this.small ? w*.70 : w*.777;
      return Math.abs(x-cx)<Math.max(w*.028,20) && Math.abs(y-h*.864)<Math.max(h*.059,18);
    }

    resize() {
      const { width, height } = this.canvas.getBoundingClientRect();
      if (width < 1 || height < 1) return;
      this.dpr = Math.min(2, window.devicePixelRatio || 1);
      this.canvas.width = Math.round(width*this.dpr);
      this.canvas.height = Math.round(height*this.dpr);
      this.ctx.setTransform(this.dpr,0,0,this.dpr,0,0);
      this.ctx.imageSmoothingEnabled = false;
      this.scene.width = width;
      this.scene.height = height;
      const wasSmall=this.small;
      this.small = width < 1.55 * height;
      this.setBackground();
      if (wasSmall!==this.small && this.controls.repage?.(!!wasSmall)) return;
      this.fill(true);
    }

    setBackground() {
      if (!this.theme) return;
      const key = this.theme + (this.small?'-small':'');
      if (key === this.bgKey) return;
      this.bgKey = key;
      this.weather=ReefWeather.particles(this.theme,this.small);
      const planes = {};
      for (const [layer,url] of Object.entries(root.ReefAssets.scenes[key])) {
        const image = new Image();
        image.onload=()=>this.draw();
        image.src = url;
        planes[layer] = image;
      }
      this.planes = planes;
    }

    update({ people, items, repo, theme, seed, assign }) {
      Object.assign(this, { people, items, repo, theme, seed, assign });
      this.wild = ReefHabitats.wild(theme);
      this.engine = this.wild ? ReefTrails : motion;
      this.setBackground();
      this.fill();
    }

    fill(resizing=false) {
      const s = this.scene;
      s.pair=null;
      s.nextMeet=undefined;
      const previous=resizing ? new Map(s.fish.map(f=>[f.person,f])) : null;
      s.fish = this.wild
        ? ReefTrails.layout(this.people,this.items,this.repo,this,s.width,s.height,true)
        : motion.layout(this.people,s.width,s.height,true);
      s.stack=ReefCore.paintOrder(this.people)?.map(i=>s.fish[i]);
      if(!resizing)s.time = 0;
      s.crumbs = [];
      s.tracks=[];
      s.call=null;
      for (const f of s.fish) {
        const old=previous?.get(f.person);
        f.napAt=old?.napAt??s.time+3+f.person.seed%5;
        if (this.wild) {
          if(old) {
            f.localTime=old.localTime/old.period*f.period;
            ReefTrails.position(f);
          }
          atlas(f.item,()=>this.draw());
        } else {
          f.item = ReefHabitats.pick(this.items,f.person,this.repo,this);
          f.gait = poses.gait(f.item.id);
        }
        if(root.ReefAssets.naps[f.item.id])atlas(f.item,()=>this.draw(),true);
        if(old?.nap!=null)ReefRest.start(s,f,old.nap);
      }
      this.hovered = null;
      this.pointer = null;
      s.held = null;
      this.syncChoices();
      this.refresh();
    }

    refresh() {
      cancelAnimationFrame(this.frame);
      this.frame = null;
      this.last = 0;
      this.draw();
      if (!this.paused && this.visible && !document.hidden) {
        this.frame = requestAnimationFrame(this.frameStep);
      }
    }

    frameStep(now) {
      const delta = now-this.last;
      if (delta >= 1000/32) {
        const dt=Math.min(.08,delta/1000);
        ReefEncounters.tick(this.scene,dt);
        this.engine.tick(this.scene,dt);
        this.hover();
        this.parallax += (this.target-this.parallax)*.08;
        this.last = now;
        this.draw();
      }
      this.frame = requestAnimationFrame(this.frameStep);
    }

    draw() {
      const ctx = this.ctx;
      const {width:w,height:h,time:t,fish,crumbs} = this.scene;
      const current=(this.navigating||this.featured) && fish.find(f=>!f.hidden && f.person===this.selected);
      const active=current || this.hovered;
      this.controls.credit?.(active&&!active.hidden ? active : null);
      if (!this.planes.water || Object.values(this.planes).some(img=>!img.naturalWidth)) return;
      const layer = (key,n) => {
        const pad = n*4;
        const offset = Math.round(Math.sin(t/(4+n))*n + this.parallax*n*5);
        ctx.drawImage(this.planes[key],offset-pad,0,w+2*pad,h);
      };
      layer('water',0);
      if(!this.wild)ReefWeather.atmosphere(ctx,this.theme,this.sky,w,h,t,this.small);
      const drawDepth = n => {
        // A PR cast shares one plane between the scenery and the edge.
        // Selection stays visible temporarily, without reordering the cast.
        for (const f of this.scene.stack??fish) {
          const layer=this.scene.stack || f.landing || (!this.wild && (f.interest || t-f.ateAt<1.25)) ? 1 : f.layer;
          if (f.hidden || f === current || f === this.hovered || f.person === this.focus || layer!==n) continue;
          this.actor(f,false);
        }
      };
      drawDepth(0);
      layer('middle',1);
      if(this.wild)ReefWeather.atmosphere(ctx,this.theme,this.sky,w,h,t,this.small);
      ReefWeather.draw(ctx,this.weather,w,h,t,this.small);
      if(this.wild){
        this.tracks();
        for(const f of fish)if(f.air && f.landing && !f.hidden)perch(ctx,f,w);
      }
      ctx.fillStyle = '#c8ffff';
      for (let i=0; !this.wild && i<56; i++) {
        const rand = (i*127%53)/53;
        const x = w*(.017+.96*rand) + Math.round(Math.sin(t*.74+i)*9);
        const f = (i*.037+t*.035*(.6+rand))%1;
        const y = Math.round(h*(.98-f));
        const r = i % 4===0 ? 4 : i % 3===0 ? 2 : 1;
        ctx.globalAlpha = Math.min(.54,1-f,f*3);
        if (r>1) {
          ctx.beginPath();
          ctx.arc(x,y,r,0,Math.PI*2);
          ctx.strokeStyle='#a6f9ff';
          ctx.lineWidth=1;
          ctx.stroke();
          ctx.fillRect(x-1,y-r,2,1.5);
        } else ctx.fillRect(x,y,1.6,1.6);
      }
      ctx.globalAlpha = 1;
      drawDepth(2);
      layer('near',2);
      drawDepth(1);
      layer('edge',3);
      const starX = Math.round(w*(this.small ? .67 : .768));
      const starY = Math.round(h*.765);
      const size = Math.max(0,Math.round(5*Math.sin(t*3)));
      if (size && !this.wild) {
        ctx.fillStyle='#fff8b3';
        ctx.fillRect(starX-size,starY,size*2+2,2);
        ctx.fillRect(starX,starY-size,2,size*2+2);
      }
      for (const food of crumbs) {
        for (let i=0;i<flakes.length;i++) {
          ctx.fillStyle=flakes[i];
          ctx.fillRect(food.x+i-2,food.y+i*2,5,3);
        }
      }
      ReefEncounters.draw(ctx,this.scene);
      if (this.controls.overlay) this.controls.overlay(ctx,w,h,t);
      for (const f of fish) {
        if (!f.hidden && f !== current && (f === this.hovered || f.person === this.focus)) this.actor(f,true);
      }
      if (current) this.actor(current,true);
    }

    actor(f,active) {
      if(this.wild) return this.wildActor(f,active);
      const ctx = this.ctx, t = this.scene.time;
      const depth = active ? 1.13 : (f.depth??1);
      const z = f.size * depth;
      const kick = Math.sin(f.beat*3.36);
      const x = Math.round(f.x), y = Math.round(f.y);
      const age=f.meeting && this.scene.pair?.kind==='rest'?this.scene.pair.age:f.nap;
      ctx.save();
      ctx.translate(x,y);
      if (!active && f.layer===0 && this.scene.fish.length>2) ctx.globalAlpha=.9;
      ctx.scale(f.flip*z/3,z/3);
      if(!sleeping(ctx,f,age,28)){
        ctx.scale(3*(f.turn??1),3);
        ctx.rotate((f.pitch??0)+kick*(f.gait==='glide'?.05:.09));
        body(ctx,f.item,f.beat);
      }
      ctx.restore();
      if(f.nap!=null && !active)sleepMark(ctx,x+3*z,y-8*z,z/3,f.nap);
      if (!active && t-f.ateAt < .98) {
        heart(ctx,x-10,y-7*z-Math.floor((t-f.ateAt)*22));
      }
    }

    tracks() {
      const ctx=this.ctx,{tracks,call,time}=this.scene;
      ctx.save();
      for (const {x,y,water,size,at} of tracks) {
        const t=(time-at)/1.45;
        ctx.globalAlpha=(1-t)*.47;
        if(water) {
          ctx.strokeStyle='#edfff8';ctx.lineWidth=1.6;
          ctx.beginPath();
          ctx.ellipse(x,y,size*(4+t*17),size*(.8+3*t),0,0,Math.PI*2);
          ctx.stroke();
        } else {
          ctx.fillStyle=this.theme==='rainforest'?'#244f31':'#833723';
          ctx.fillRect(x,y,size*3,size*1.5);
          ctx.fillRect(x-size,y-size,size,size);
        }
      }
      if(call) {
        const t=(time-call.start)/1.6;
        ctx.globalAlpha=1-t;
        ctx.strokeStyle='#ffffdb';ctx.lineWidth=2;
        for (const k of [1,.64]){
          const r=6+t*46*k;
          ctx.beginPath();
          ctx.ellipse(call.x,call.y,r,this.theme==='wetland'?r*.32:r,0,0,Math.PI*2);
          ctx.stroke();
        }
        ctx.fillStyle=this.theme==='rainforest'?'#e1fd71':'#fff8aa';
        for(let i=0;i<7;i++){
          const a=i*Math.PI*2/7;
          ctx.fillRect(call.x+Math.cos(a)*t*46,call.y+Math.sin(a)*t*46-t*21,4,4);
        }
      }
      ctx.restore();
    }

    wildActor(f,active) {
      const ctx=this.ctx, held=f===this.hovered;
      const x=Math.round(f.x), y=Math.round(f.base);
      const z=f.size*(active?1.06:1);
      const age=f.meeting && this.scene.pair?.kind==='rest'?this.scene.pair.age:f.nap;
      const frame=held ? (this.hoverFrame+Math.floor((this.scene.time-this.hoverStart)*8))%16 : f.frame;
      ctx.save();
      ctx.translate(x,y);
      ctx.rotate(f.pitch*Math.PI/180);
      ctx.scale(f.flip*f.turn*z,z);
      if (!f.air) {
        const water=f.item.gait==='paddle';
        const lift=f.item.gait==='hop' && !f.idle && !held && age==null ? Math.max(0,Math.sin(frame*Math.PI/8-.66)) : 0;
        ctx.fillStyle=water?'#3a356259':'#4c1b3055';
        ctx.beginPath();
        ctx.ellipse(0,0,water?28:21-lift*10,water?2:3-lift,0,0,Math.PI*2);
        ctx.fill();
      }
      if(held || !sleeping(ctx,f,age,f.item.anchor))
        wildBody(ctx,f.item,frame,held||f.idle||age!=null);
      ctx.restore();
      if(!held && f.nap!=null)sleepMark(ctx,x+9*z,y-(f.item.anchor-(f.air?0:6))*z,z,f.nap);
    }
  }

  root.ReefTank = { Tank, body, atlas, wildBody };
})(globalThis, ReefMotion, ReefSpecies, ReefPoses);
