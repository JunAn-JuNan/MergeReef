/* Markdown links work on GitHub, even where SVG document interactions do not. */
(function(root,factory) {
  if(typeof module==='object' && module.exports) module.exports=factory(
    require('./core.js'),require('./history.js'),require('./habitats.js'),require('./card.js'));
  else root.ReefEmbeds=factory(root.ReefCore,root.ReefHistory,root.ReefHabitats,root.ReefCard);
})(globalThis,(core,history,habitats,card)=>{
  'use strict';
  function ownerHome(repo) {
    const [owner,name]=core.slug(repo).split('/');
    const host=owner.toLowerCase()+'.github.io';
    return 'https://'+host+'/'+(name.toLowerCase()===host?'':name+'/')+'?home=1';
  }

  function create(data,items,options,viewer,prefix='') {
    const {theme,pool,atlases,bots,archive}=options;
    const demo=options.demo || data.demo===true;
    const available=habitats.pool(items,theme,pool);
    const people=core.school(data,bots);
    // The twelve most recent *people* may span more than 1,000 merges.
    // Use the same public author index as the published roster.
    const merged=data.commits && archive?.repo.toLowerCase()===data.repo.toLowerCase()
      ? history.byAuthor(archive) : new Map();
    // Direct pushes count too. An owner gets the first slot only when the
    // sample or archive actually credits their linked GitHub account.
    const owner=data.repo.split('/')[0].toLowerCase();
    const linkedPeople=people.filter(p=>core.profile(p));
    const cast=new Map();
    function include(who){
      if(!who || !core.profile(who))return;
      const key=who.author.toLowerCase();
      if(!cast.has(key))cast.set(key,who);
    }
    if(!demo) {
      if(data.commits)include(merged.get(owner)||linkedPeople.find(p=>p.author.toLowerCase()===owner));
      for(const who of merged.values()){
        if(cast.size===12)break;
        include(who);
      }
      for(const who of linkedPeople){
        if(cast.size===12)break;
        include(who);
      }
    }
    const portraits=Array.from(cast.values(),who=>who.rows
      ? {author:who.author,entries:who.rows.map(([number])=>({number})).reverse()} : who);
    const files={},targets=[];
    const linked=portraits.map(who=>{
      const {name,detail}=core.credit(who);
      const item=habitats.pick(available,who,data.repo,options);
      const title=name+(detail?' · '+detail:'');
      const file='animals/'+item.id+'.svg';
      files[file]??=card.portrait(item,atlases);
      targets.push({file,title,profile:core.profile(who)});
      return '[!['+name+']('+prefix+file+' "'+title+'")]('+core.profile(who)+' "'+title+'")';
    });
    const alt=demo?'MergeWild · Demo':'MergeWild · '+data.repo;
    const summary=portraits.slice(0,5).map(who=>{
      const {name,detail}=core.credit(who);
      return name+(detail?' '+detail:'');
    }).join(' · ');
    // A title on the entire image would show the same list over every
    // animal. Keep credits in the alt text and tooltips on portraits only.
    const picture='!['+alt+(summary?' · '+summary:'')+']('+prefix+'reef.svg)';
    const scene=viewer?'['+picture+']('+viewer+')':picture;
    return {files,scene,linked,targets,hasPRs:Boolean(data.pulls||merged.size),
      hasCommits:portraits.some(p=>p.entries[0]?.sha),
      markdown:[scene,linked.join(' ')].filter(Boolean).join('\n\n')};
  }
  return {create,ownerHome};
});
