/* Rebuild from the chronological prefix so seeking backwards undoes later work.
 * A bounded number of plots keeps large archives and phone screens legible. */
(function(root,factory) {
  if(typeof module==='object' && module.exports)module.exports=factory(require('./habitats.js'));
  else root.ReefWorks=factory(root.ReefHabitats);
})(globalThis,habitats=>{
  'use strict';
  const jobs={
    cactus:['种仙人掌','tends the cactus garden'],
    tree:['种树','grows an acacia'],
    nest:['搬树叶筑巢','carries leaves to the nest'],
    vine:['培育蕨丛','tends the ferns'],
    dam:['搬树枝筑坝','adds wood to the dam'],
    lily:['种睡莲','plants water lilies'],
    pond:['种水草','plants water grass'],
    coral:['培育珊瑚','grows the reef']
  };
  function plan(rows,end,options,pool,repo) {
    if(end<0 || !rows.length)return null;
    const {theme}=options;
    const special=theme==='wetland'?'beaver':theme==='rainforest'?'leafcutter':null;
    const ordinary={desert:'cactus',savanna:'tree',rainforest:'vine',wetland:'lily',lotus:'pond'}[theme]||'coral';
    const plots=Array(4).fill(null);
    const makers=new Map();
    let regular=0, skilled=0, site;
    for(let i=0;i<=end;i++){
      const row=rows[i];
      const key=row.author.toLowerCase();
      if(!makers.has(key))makers.set(key,habitats.pick(pool,row,repo,options));
      const actor=makers.get(key);
      const expert=actor.id===special;
      const type=expert?(special==='beaver'?'dam':'nest'):ordinary;
      const slots=expert?[1,3]:special?[0,2]:[0,1,2];
      const at=slots[(expert?skilled++:regular++)%slots.length];
      const level=(plots[at]?.level||0)+1;
      site=plots[at]={type,level,at,actor};
    }
    return {plots,site,job:jobs[site.type],count:end+1};
  }

  // Positions follow the distant tree line, banks and reef floor of each
  // composition. Keep the middle of the stage clear for moving residents.
  const locations={
    tree:[[.31,.69,.94],[.74,.71,1.14],[.24,.702,.61]],
    cactus:[[.27,.726,.78],[.8,.74,1],[.7,.72,.52]],
    vine:[[.26,.77,.9],[.70,.77,1.1],[.79,.79,.71]],
    nest:[[.31,.78,.9],[.7,.78,.86]],
    dam:[[.235,.62,1],[.76,.625,.86]],
    lily:[[.32,.87,.94],[.68,.91,1],[.19,.79,.67]],
    coral:[[.22,.86,1],[.85,.91,.84],[.16,.91,.64]],
    pond:[[.21,.85,1],[.81,.9,1],[.14,.9,.78]]
  };
  function place(plot,w,h) {
    const {type,level,at}=plot;
    const small=w<h*1.55;
    let [u,v,scale]=locations[type][type==='dam'||type==='nest'?(at-1)/2:at];
    if(small){
      if(type==='tree')u=[.27,.74,.16][at];
      if(type==='vine')u=[.26,.75,.84][at];
      if(type==='coral'||type==='pond')u=[.27,.725,.19][at];
      if(type==='dam')v=.61;
      if(type==='coral'||type==='pond')v=at===2?.84:.92;
    }
    const cell=Object.keys(locations).indexOf(type);
    const stage=level<3?0:level<7?1:2;
    const growth=.72+.39*(1-Math.exp(-level/8));
    const z=Math.min(w/94,scale*growth*h/(small?228:204));
    return {x:Math.round(Math.max(z*36,Math.min(w-z*36,w*u))),y:Math.round(h*v),z,cell,stage,flip:at%2?-1:1};
  }
  return {plan,place};
});
