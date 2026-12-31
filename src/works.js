/* Rebuild from the chronological prefix so seeking backwards undoes later work.
 * A bounded number of plots keeps large archives and phone screens legible. */
(function(root,factory) {
  if(typeof module==='object' && module.exports)module.exports=factory(require('./habitats.js'));
  else root.ReefWorks=factory(root.ReefHabitats);
})(globalThis,habitats=>{
  'use strict';
  const jobs={
    cactus:['种仙人掌','tends the cactus garden','#92ed60'],
    tree:['种树','grows an acacia','#6ff18a'],
    nest:['搬树叶筑巢','carries leaves to the nest','#c0f94b'],
    vine:['培育蕨丛','tends the ferns','#96ef66'],
    dam:['搬树枝筑坝','adds wood to the dam','#efab56'],
    lily:['种睡莲','plants water lilies','#ffa8bf'],
    coral:['培育珊瑚','grows the reef','#ff8874']
  };
  function plan(rows,end,options,pool,repo) {
    if(end<0 || !rows.length)return null;
    const {theme}=options;
    const special=theme==='wetland'?'beaver':theme==='rainforest'?'leafcutter':null;
    const ordinary={desert:'cactus',savanna:'tree',rainforest:'vine',wetland:'lily'}[theme]||'coral';
    const plots=Array(6).fill(null);
    const makers=new Map();
    let regular=0, skilled=0, site;
    for(let i=0;i<=end;i++){
      const row=rows[i];
      const key=row.author.toLowerCase();
      if(!makers.has(key))makers.set(key,habitats.pick(pool,row,repo,options));
      const actor=makers.get(key);
      const expert=actor.id===special;
      const type=expert?(special==='beaver'?'dam':'nest'):ordinary;
      const slots=expert?[1,4]:special?[2,5,0,3]:[2,4,0,5,1,3];
      const at=slots[(expert?skilled++:regular++)%slots.length];
      const level=(plots[at]?.level||0)+1;
      site=plots[at]={type,level,at,actor};
    }
    return {plots,site,job:jobs[site.type],count:end+1};
  }

  // Pixel coordinates relative to the soil or water line. Each project
  // matures over several visits, then flowers or gains new decorations.
  function blocks({type,level:n,at},rect) {
    const k=Math.min(n,[3,5,2,4,3,5][at]);
    const box=(c,x,y,w=1,h=1)=>rect(c,x,-y-h,w,h);
    const dark='#253449',wood='#834136',bark='#cd713a',gold='#ffcc54';
    const deep='#175344',leaf='#55b944',sun='#baeb52';
    const flower=(x,y,c)=>{
      box(dark,x-1,y-1,3,3);
      box(c,x-2,y,5,1);box(c,x,y-2,1,5);
      box('#ffffcb',x,y);
    };
    box('#18334266',-9,0,18,2);
    if(type==='dam'){
      for(let j=0;j<k+1;j++){
        const x=-10+(j%2)*3,y=1+j*2;
        box(dark,x-1,y,19,4);box(wood,x,y+1,17,2);
        box(bark,x+2,y+2,14);box(gold,x+15,y+1,2,2);
      }
      for(const x of [-6,4]){
        box(dark,x,1,3,4+k*2);box(bark,x+1,2,1,3+k*2);
      }
      box('#abffff',-9,0,8);box('#abffff',1,1,10);
    } else if(type==='lily'){
      for(let j=0;j<=k;j++){
        const x=(j*7)%15-9,y=(j*3)%7;
        box(deep,x-3,y,9,3);box(leaf,x-2,y+1,7,2);box(sun,x,y+2,4);
      }
      flower(0,k+3,'#ff7eab');
    } else if(type==='nest'||type==='vine'){
      if(type==='nest'){
        for(let j=0;j<k+2;j++){
          box(wood,-10+j,1+j,20-j*2,2);box(bark,-8+j,j+2,16-j*2);
        }
        box(dark,-3,1,6,4);box(dark,-2,4,4,2);
      }
      for(let j=0;j<k+2;j++){
        const d=j%2?-1:1;
        for(let l=0;l<5;l++){
          const y=(type==='nest'?k+1:1)+l+Math.floor(j/2)*3;
          const x=d*(l+Math.floor(j/2)*2);
          box(deep,x-2,y,5,3);box(leaf,x-1,y,3,2);box(sun,x,y);
        }
      }
    } else {
      const tree=type==='tree',reef=type==='coral';
      const low=tree?wood:reef?'#a52e66':deep;
      const high=tree?bark:reef?'#ff756a':leaf;
      const height=6+k*3;
      box(dark,-3,1,7,height);box(low,-2,1,5,height);box(high,-1,1,2,height);
      for(let j=0;j<(tree?0:Math.min(k,reef?4:2));j++){
        const d=j%2?-1:1;
        const y=3+j*3,x=d*(6+j%3);
        box(dark,Math.min(x,0)-1,y-1,Math.abs(x)+3,5);
        box(low,Math.min(x,0),y,Math.abs(x)+1,3);
        box(low,x-2,y+1,5,5);box(high,x-1,y+2,3,4);
        box(tree?leaf:reef?'#ffca89':sun,x-2,y+6,5,2);
      }
      if(tree){
        for(let j=0;j<k+2;j++){
          box(wood,-2-j,height-5+j,3,3);box(bark,j,height-6+j,3,3);
        }
        const shadow=['#703533','#32552a','#792e25'][at%3];
        const foliage=['#cd5831','#759630','#c6491e'][at%3];
        const rim=['#ffab33','#d8d952','#ff8533'][at%3];
        for(const [x,y,r] of [[-k*2,height,3+k],[k*2,height+2,3+k],[0,height+5,3+k*2]]){
          box(shadow,x-r,y-2,r*2,5);box(foliage,x-r+1,y,r*2-2,4);box(rim,x-r+3,y+3,r*2-5,2);
          box(shadow,x-2,y-3,4,1);box(rim,x+1,y+1,2);
        }
      } else box(reef?'#ffc995':sun,-2,height,5);
      if(k>1)flower(0,height+(tree?7:2),reef?'#ffb470':'#ff7087');
    }
    if(n>k)flower((n+at)%13-6,(type==='tree'?6+k*3:4)+(n%4),n%2?gold:'#f5ffab');
  }
  function place(plot,w,h) {
    const z=Math.max(1,Math.round(Math.min(h/151,w/196)));
    const y=({dam:.65,lily:.73,coral:.83,vine:.79,nest:.81})[plot.type]||.744;
    const shift=[.01,-.03,.025,-.014,0,-.055][plot.at];
    return {x:Math.round(w*[.125,.255,.41,.535,.72,.855][plot.at]),y:Math.round(h*(y+shift)),z};
  }
  return {plan,blocks,place};
});
