/* Standalone browser entry. All owner assets are bundled at build time. */
(() => {
  'use strict';
  const core = window.ReefCore, species = window.ReefSpecies, card = window.ReefCard;
  const assets = window.ReefAssets, copy = window.ReefText, habitat=window.ReefHabitats;
  const $ = id => document.getElementById(id);
  const icon = name => {
    const i = document.createElement('i');
    i.innerHTML = ReefIcons.draw(name);
    return i;
  };
  const el = (name,cls='',text='') => {
    const item = document.createElement(name);
    if(cls) item.className=cls;
    if(text !== '') item.textContent=text;
    return item;
  };
  const button = (label,callback,cls='',symbol) => {
    const b=el('button',cls,label);
    b.type='button';
    if(symbol) b.prepend(icon(symbol));
    b.addEventListener('click',callback);
    return b;
  };
  const link = (label,href,cls='') => {
    const a=el('a',cls,label);
    a.href=href;
    a.target='_blank';
    a.rel='noopener noreferrer';
    return a;
  };
  const freshCast=(theme,demo)=>({theme,pool:'regional',assign:{},seed:demo?habitat.EXAMPLES[theme]:0});
  const state = {
    lang:navigator.language.toLowerCase().startsWith('zh')?'zh':'en',
    source:'demo', data:assets.demo, meta:{}, ...freshCast('rainforest',true),
    bots:false, pages:1, page:0, people:[], view:false
  };
  const tr = key => copy[key]?.[state.lang==='zh'?0:1] ?? key;
  const fmt = n => n.toLocaleString(state.lang==='zh'?'zh-CN':'en-US');
  const unit = (num,key) => fmt(num)+' '+(state.lang==='en' && num===1 ? tr(key).replace(/s$/,'') : tr(key));
  const add = (...nodes) => $('dialogBody').append(...nodes);
  const p = text => el('p','',text);
  const title = (node,key) => {
    node.title=tr(key);
    node.setAttribute('aria-label',tr(key));
  };
  const on = (node,yes) => node.setAttribute('aria-pressed',String(yes));
  const art = (item,cls='pixel') => {
    if(item.gait) {
      const canvas=el('canvas',cls);
      canvas.width=64;canvas.height=56;
      canvas.setAttribute('aria-hidden','true');
      const ctx=canvas.getContext('2d');
      const paint=()=>{
        ctx.save();ctx.translate(32,item.anchor);
        ReefTank.wildBody(ctx,item,item.anchor===28?12:0);ctx.restore();
      };
      if(ReefTank.atlas(item,paint).naturalWidth)paint();
      return canvas;
    }
    const pic = document.createElementNS('http://www.w3.org/2000/svg','svg');
    pic.setAttribute('viewBox','0 0 20 14');
    pic.setAttribute('class',cls);
    pic.setAttribute('aria-hidden','true');
    pic.innerHTML=card.sprite(item);
    return pic;
  };
  const pool = () => habitat.pool(assets.animals,state.theme,state.pool);
  const creature = person => habitat.pick(pool(),person,state.data.repo,state);
  // Animate just the inspected sprite. The static artwork stays in place
  // for reduced motion and for the other tiles in a long species list.
  function decorateAnimal(b,item){
    const tile=el('span','tile');
    tile.append(art(item));
    b.prepend(tile);
    const preview=()=>{
      if(tile.style.backgroundImage || tile.children.length>1 || matchMedia('(prefers-reduced-motion: reduce)').matches)return;
      const sprite=new Image();
      sprite.alt='';
      sprite.src='data:image/svg+xml,'+encodeURIComponent(card.portrait(item,assets.atlases));
      tile.append(sprite);
    };
    const reset=()=>{
      if(!b.matches(':hover,:focus'))tile.querySelector('img')?.remove();
    };
    b.addEventListener('pointerenter',preview);
    b.addEventListener('focus',preview);
    b.addEventListener('pointerleave',reset);
    b.addEventListener('blur',reset);
  }
  const personName = who => (who.local || who.star ? '' : '@')+who.author;
  const repoURL = () => 'https://github.com/'+state.data.repo;
  const project = 'https://github.com/JunAn-JuNan/MergeWild';
  const limit = (small=tank.small) => habitat.wild(state.theme)
    ? (state.source==='demo'||small ? 5 : ReefTrails.LIMIT)
    : (state.source==='demo' && state.pool==='regional' ? pool().length : small ? 12 : ReefMotion.LIMIT);
  // Only the five top-level destinations participate in a random trip.
  // Shared links, saved casts and exports always use a concrete theme.
  const sceneOrder=[...Object.keys(habitat.LAND),'ocean'];
  // Keep the habitat icons stable when new residents enter the lineup.
  const mascots={desert:'sandcat',rainforest:'redpanda',savanna:'giraffe',wetland:'capybara',ocean:'mandarin'};
  const zones=Object.keys(habitat.WATER);
  const region=theme=>habitat.wild(theme)?theme:'ocean';
  let oceanZone='lagoon';
  const savedScenes=new Map();
  function chooseScene(key) {
    if(state.theme===key)return;
    const {theme,pool,seed,assign}=state;
    savedScenes.set(theme,{theme,pool,seed,assign});
    Object.assign(state,savedScenes.get(key)||freshCast(key,state.source==='demo'),{page:0});
    stage();
  }
  let notice, request;

  function toast(text) {
    clearTimeout(notice);
    $('toast').textContent=text;
    $('toast').hidden=false;
    notice=setTimeout(()=>$('toast').hidden=true,2600);
  }
  function feedback(key) {
    $('feedback').hidden=!key;
    $('feedback').textContent=key ? tr(key):'';
  }
  function dialog(label,wide=false) {
    $('dialogTitle').textContent=label;
    $('dialogBody').replaceChildren();
    $('dialog').classList.toggle('wide',wide);
    if(!$('dialog').open) $('dialog').showModal();
    $('dialog').scrollTop=0;
    $('close').focus({preventScroll:true});
  }
  function close(){ $('dialog').close(); }
  $('close').onclick=close;
  $('dialog').addEventListener('click',event=>{
    if(event.target!==$('dialog'))return;
    const rect=$('dialog').getBoundingClientRect();
    if(event.clientX<rect.left||event.clientX>rect.right||event.clientY<rect.top||event.clientY>rect.bottom)close();
  });
  $('dialog').addEventListener('close',()=>{
    tank.focus=null;
    tank.draw();
  });

  // The painted scene has no permanent labels. Only the active animal gets
  // a card, shared between the pointer, keyboard and touch-and-hold controls.
  let lastCredit=null;
  function credit(f) {
    const box=$('credit');
    if(!f) {
      if(!box.hidden)box.hidden=true;
      lastCredit=null;
      return;
    }
    const {width,height}=tank.scene;
    if(lastCredit?.actor!==f || lastCredit.lang!==state.lang || lastCredit.width!==width){
      const {name,detail,count,latest}=core.credit(f.person);
      const who=el('strong','',name);
      const kind=f.person.local ? tr('local') : f.item.name[state.lang];
      const record=count ? (state.lang==='zh'?'已合并 '+count+' 个 PR':unit(count,'pulls'))+' · '+detail.slice(3)
        : detail ? unit(f.person.entries.length,'commits')+' · '+detail.slice(7) : kind;
      box.replaceChildren(who,el('b','',record));
      const caption=latest?.title || (detail?kind:'');
      if(caption)box.append(el('small','',caption));
      box.hidden=false;
      lastCredit={actor:f,lang:state.lang,width,w:box.offsetWidth,h:box.offsetHeight};
    }
    const {w,h}=lastCredit;
    const above=tank.wild ? f.base-f.item.height*f.size*(f.air?.55:1.08) : f.y-8*f.size;
    const below=tank.wild ? f.base+(f.air?f.item.height*f.size*.55:0) : f.y+8*f.size;
    const flip=above<h+19 && below+h+19<height;
    const x=Math.round(Math.max(7,Math.min(width-w-7,f.x-w/2)));
    const y=Math.round(Math.max(7,flip?below+13:above-h-13));
    const tip=Math.round(Math.max(16,Math.min(w-18,f.x-x)));
    const pos=x+','+y+','+tip;
    if(lastCredit.pos===pos)return;
    lastCredit.pos=pos;
    box.classList.toggle('below',flip);
    box.style.transform='translate('+x+'px,'+y+'px)';
    box.style.setProperty('--tip',tip+'px');
  }

  const tank = new ReefTank.Tank($('sea'), {
    credit,
    pause, select:visit, treasure:()=>museum ? museum.open() : roster(),
    repage(wasSmall) {
      const before=limit(wasSmall), after=limit();
      if(before===after || state.people.length<=Math.min(before,after))return false;
      const focused=state.people.indexOf(tank.navigating ? tank.selected : tank.featured || tank.focus);
      state.page=Math.floor((focused>=0 ? focused : state.page*before)/after);
      stage(true);
      return true;
    },
    interact:(x,y)=>museum?.click(x,y),
    overlay:(ctx,w,h,t)=>museum?.paint(ctx,w,h,t)
  });
  let museum=null;
  const climate=ReefClimate({$,state,tank,el,button,icon,dialog,add,close,unit,p});
  function visit(who) {
    const profile=core.profile(who,state.source==='demo');
    if(profile)window.open(profile,'_blank','noopener,noreferrer');
    else details(who);
  }
  function sceneHint() {
    const touch=matchMedia('(pointer: coarse)').matches;
    if(tank.paused)return tr(touch?'touchStill':'still');
    if(state.source==='demo')return tr('demoHint');
    if(touch)return tr(habitat.wild(state.theme)?'touchWild':'touchWater');
    return tr(habitat.wild(state.theme)?'wildHint':'hint');
  }
  function pause(value) {
    tank.paused=value;
    tank.refresh();
    $('pause').replaceChildren(icon(value?'play':'pause'));
    title($('pause'),value?'resume':'pause');
    on($('pause'),value);
    $('hint').textContent=sceneHint();
  }

  function stage(skipMuseum=false) {
    const {data,people,page,source,meta,theme}=state;
    const MAX=limit();
    $('hint').textContent=sceneHint();
    const kind=core.kind(data);
    document.body.classList.toggle('homeTabs',Boolean(state.home && assets.archive?.rows.length));
    const group=kind==='forks'?'owners':kind==='stars'?'groups':'human';
    const num=kind==='stars'?data.stars:people.reduce((acc,person)=>acc+person.entries.length,0);
    $('stats').textContent=unit(num,kind)+'  ·  '+unit(people.length,group);
    $('source').textContent=tr(meta.published?'captured':{demo:'sample',file:'localData',public:'live'}[source]);
    $('repoLabel').textContent=data.repo;
    $('repoLabel').title=data.repo;
    $('sea').setAttribute('aria-label',data.repo+' · '+$('stats').textContent+'. '+tr('profiles'));
    $('note').textContent = [
      meta.published?(kind==='pulls'?tr('mergedNote'):tr('capturedNote'))+
        ((data.commits?.[0]?.committedAt||data.pulls?.[0]?.mergedAt||'').slice(0,10)):'',
      source==='demo'?tr('demoNote'):source==='file'?tr('offlineNote'):'',
      meta.fallback ? tr('fallback'):'',
      kind==='stars'?tr('aggregate'):source==='public'&&!meta.published ? tr('checked')+' '+unit(meta.scanned,kind==='pulls'?'closed':kind)+(state.lang==='zh'?'。':'. '):'',
      meta.hasMore?tr('partial'):''
    ].filter(Boolean).join(' ');
    if(meta.archiveTotal) {
      const recent=new URL(location.href);
      recent.searchParams.delete('author');
      recent.searchParams.delete('archive');
      const back=el('a','mini',tr('recent'));
      back.href=recent.href;
      const sample=meta.archiveTotal>num?' · '+tr('latest')+' '+fmt(num):'';
      $('note').replaceChildren(tr('inArchive')+' · @'+people[0].author+' · '+
        unit(meta.archiveTotal,'pulls')+sample+'　',back);
    }
    const pages=Math.ceil(people.length/MAX);
    $('pageControls').hidden=pages<2;
    $('pageNumber').textContent=page+1+' / '+pages;
    $('prev').disabled=page<=0;
    $('next').disabled=page>=pages-1;
    $('empty').hidden=people.length>0||Boolean(request);
    $('empty').textContent=tr('noData');
    $('people').disabled=!people.length;
    $('animalCount').textContent=pool().length;
    $('sceneName').textContent=tr(theme);
    $('viewTitle').textContent=tr(theme);
    $('viewRepo').textContent=data.repo;
    if(source==='public') $('viewRepo').href=repoURL();
    else $('viewRepo').removeAttribute('href');
    for (const b of document.querySelectorAll('[data-mode]')) on(b,kind===b.dataset.mode);
    const ocean=region(theme)==='ocean';
    if(ocean)oceanZone=theme;
    for (const b of $('scenes').children) on(b,b.dataset.scene===region(theme));
    $('zones').hidden=!ocean;
    $('ocean').setAttribute('aria-expanded',String(ocean));
    for(const b of $('zoneList').children)on(b,b.dataset.scene===theme);
    climate();
    $('worlds').hidden=source==='file'||!!meta.imported;
    tank.update({people:people.slice(page*MAX,page*MAX+MAX),items:pool(),repo:data.repo,theme,
      seed:state.seed,assign:state.assign});
    if(!skipMuseum) museum?.refresh();
  }
  function setData(data,source,meta={},settings={}) {
    // A dialog opened during a pending load still belongs to the old sample.
    if($('dialog').open && data!==state.data)close();
    tank.focus=null;
    const changed=source!==state.source || data.repo.toLowerCase()!==state.data.repo.toLowerCase();
    if(changed||settings.theme){
      savedScenes.clear();
      oceanZone='lagoon';
    }
    if(changed)state.assign={};
    Object.assign(state,settings);
    // The maker can switch habitats while a public sample is in flight.
    // URL pins must still match the selected species when the response arrives.
    try { habitat.check(state,pool()); } catch { state.assign={}; }
    Object.assign(state,{data,source,meta,page:0,people:core.school(data,state.bots)});
    if(source==='public' && data.commits) ReefHistory.withMerges(state.people,data.repo,assets.archive);
    stage();
  }
  function fake(mode) {
    const demo=assets.demo;
    if(mode==='commits') return core.commitSnapshot(demo.repo,demo.pulls.map(r=>({
      ...r,sha:(core.seed(r.title).toString(16).padStart(8,'0')).repeat(5),committedAt:r.mergedAt
    })));
    if(mode==='stars')return core.starSnapshot(demo.repo,128);
    if(mode==='forks')return core.forkSnapshot(demo.repo,core.school(demo).slice(0,7).map(who=>({
      author:who.author,fork:who.author+'/tidepool',createdAt:who.entries[0].mergedAt
    })));
    return demo;
  }
  function cancel() {
    request?.abort();
    request=null;
    $('load').disabled=false;
    $('loading').hidden=true;
    feedback();
  }

  async function load(input,mode='auto',settings={}) {
    cancel();
    const job = new AbortController();
    request=job;
    $('loading').textContent=tr('read');
    $('loading').hidden=false;
    $('empty').hidden=true;
    $('load').disabled=true;
    try {
      const {pages=state.pages,bots=state.bots}=settings;
      const result = await ReefGitHub.reef(input,{mode,pages,bots,signal:job.signal});
      if(job!==request)return;
      cancel();
      $('repo').value=result.data.repo;
      setData(result.data,'public',result,settings);
      return true;
    } catch (err) {
      if(job!==request)return;
      cancel();
      $('empty').hidden=state.people.length>0;
      feedback(copy[err.code]?err.code:'badResponse');
    }
  }

  function localDemo(mode='pulls',settings={}) {
    cancel();
    $('repo').value='';
    setData({...fake(mode),demo:true},'demo',{},settings);
  }

  function ownerSettings() {
    const {theme,pool,seed,assign,pages,bots}=assets.owner;
    return {theme,pool,seed,assign:{...assign},pages,bots};
  }

  function publishedPulls(repo,settings) {
    if(!assets.archive?.rows.length || repo.toLowerCase()!==assets.archive.repo.toLowerCase())return false;
    const pages=settings.pages??state.pages;
    const data=ReefHistory.asSample(assets.archive,pages,settings.bots??state.bots);
    if(!data.pulls.length)return false;
    cancel();
    $('repo').value=data.repo;
    setData(data,'public',{published:true,hasMore:assets.archive.rows.length>pages*100},settings);
    return true;
  }

  async function openOwner(requested,keepSettings=false) {
    cancel();
    const {repo}=assets.owner;
    const mode=requested||assets.owner.mode;
    const settings=keepSettings?{}:ownerSettings();
    const {pages=state.pages,bots=state.bots}=settings;
    const data=assets.published.find(item=>item.repo===repo);
    if(['pulls','auto'].includes(mode) && publishedPulls(repo,settings))return;
    const commits=mode==='commits' || (mode==='auto' && assets.archive &&
      !assets.archive.rows.some(row=>row[2] && (!row[3]||bots)));
    if(data && commits && pages===1) {
      $('repo').value=repo;
      setData(data,'public',{published:true,fallback:mode==='auto'},settings);
      return;
    }
    await load(repo,mode,settings);
  }

  function landmark(key,item) {
    const preview=el('span','landmark');
    for(const url of Object.values(assets.scenes[key+'-small'])){
      const img=new Image();
      img.alt='';
      img.src=url;
      preview.append(img);
    }
    if(item)preview.append(art(item));
    return preview;
  }

  function controls() {
    $('scenes').replaceChildren();
    for (const key of sceneOrder) {
      const ocean=key==='ocean';
      const theme=ocean?'lagoon':key;
      const b=button('',()=>chooseScene(ocean?oceanZone:key));
      b.dataset.scene=key;
      title(b,key);
      if(ocean){
        b.id='ocean';
        b.setAttribute('aria-controls','zones');
      }
      const mascot=habitat.pool(assets.animals,theme).find(item=>item.id===mascots[key]);
      b.append(landmark(theme,mascot),el('span','caption',tr('short'+key)));
      $('scenes').append(b);
    }
    $('zoneList').replaceChildren(...zones.map(key=>{
      const b=button('',()=>chooseScene(key));
      b.dataset.scene=key;
      title(b,key);
      b.append(landmark(key),el('span','',tr('short'+key)));
      return b;
    }));
  }

  function language() {
    document.documentElement.lang=state.lang==='zh'?'zh-CN':'en';
    $('lang').textContent=state.lang==='zh'?'EN':'中文';
    document.querySelectorAll('[data-i]').forEach(node=>node.textContent=tr(node.dataset.i));
    document.querySelectorAll('[data-title]').forEach(node=>title(node,node.dataset.title));
    $('repo').placeholder=tr('prompt');
    title($('people'),'contributors');
    controls();
    pause(tank.paused);
    stage();
  }

  let authorIndex;
  function publishedAuthors() {
    if(!state.meta.published || state.source!=='public' || !assets.archive?.rows.length ||
      assets.archive.repo.toLowerCase()!==state.data.repo.toLowerCase())return null;
    return authorIndex??=ReefHistory.byAuthor(assets.archive);
  }

  function roster() {
    dialog(tr('profiles'),true);
    const search=el('input','field');
    search.placeholder=tr('find');
    search.type='search';
    search.setAttribute('aria-label',tr('find'));
    const list=el('div','list');
    const more=button(tr('loadMore'),()=>{size+=60;draw();},'pale');
    let size=60,full=false;
    const authors=publishedAuthors();
    if(authors?.size){
      const tabs=el('div','choice');
      const current=button(tr('inScene'),()=>switchList(false));
      const all=button(tr('allAuthors')+' · '+fmt(authors.size),()=>switchList(true));
      all.id='allAuthors';
      const hint=p(tr('archivedHint'));
      function switchList(value) {
        full=value;
        on(current,!full);
        on(all,full);
        hint.hidden=!full;
        size=60;
        draw();
      }
      on(current,true);
      on(all,false);
      hint.hidden=true;
      tabs.append(current,all);
      add(tabs,hint);
    }
    function draw() {
      list.replaceChildren();
      const input=search.value.trim().toLowerCase();
      const q=input.replace(/^[@#]/,'');
      function matches(who){
        if(input.startsWith('@'))return !who.local && who.author.toLowerCase()===q;
        if(input.startsWith('#')){
          if(!/^\d+$/.test(q))return false;
          const n=Number(q);
          return full?who.rows.some(row=>row[0]===n):
            who.entries.some(r=>r.number===n)||who.merges?.some(r=>r.number===n);
        }
        if(who.author.toLowerCase().includes(q))return true;
        return full?who.rows.some(row=>String(row[0]).includes(q)):
          who.entries.some(r=>String(r.number||r.sha||r.fork).toLowerCase().includes(q)) ||
          who.merges?.some(r=>String(r.number).includes(q));
      }
      let count=0;
      for (const who of full?authors.values():state.people){
        if(!matches(who))continue;
        if(++count>size)break;
        const b=full?link('',animalURL(who,'pulls'),'residentLink'):button('',()=>{
          state.page=Math.floor(state.people.indexOf(who)/limit());
          stage();
          details(who);
        });
        b.title=personName(who);
        const name=el('span','',personName(who));
        if(full) {
          const total=unit(who.rows.length,'pulls');
          b.title+=' · '+total;
          name.append(el('small','',total+' ↗'));
        }
        b.append(art(creature(who)),name);
        list.append(b);
      }
      if(!count)list.append(p(tr('emptySearch')));
      more.hidden=count<=size;
    }
    search.oninput=()=>{size=60;draw();};
    add(search,list,more);
    draw();
  }

  function details(who) {
    dialog(personName(who));
    tank.focus=who;
    tank.draw();
    const kind=core.kind(state.data);
    const item=creature(who);
    const top=el('div','detail'), body=el('div');
    body.append(el('strong','',item.name[state.lang]),el('small','',state.data.repo),
      el('small','',unit(who.weight??who.entries.length,kind)));
    top.append(art(item),body);
    add(top);
    if(who.local)add(p(tr('local')));
    const profile=core.profile(who,state.source==='demo');
    if(profile) {
      const links=el('div','actions');
      links.append(link(tr('profile'),profile,'outline'));
      if(state.source==='public' && (kind==='pulls'||kind==='commits')) {
        const url=animalURL(who);
        const copy=button(tr('copyAnimal'),()=>copyValue(url,copy),'pale','share');
        copy.id='copyAnimal';
        links.append(copy);
      }
      if(!state.view) {
        const picker=button(tr('assigned'),()=>pin(who),'pale','paw');
        picker.id='pin';
        links.append(picker);
      }
      add(links);
    }
    if(who.star) {
      add(p(tr('starInfo')));
      if(state.source!=='demo')add(link(tr('sourceCode'),repoURL()+'/stargazers','outline'));
    } else {
      const records=el('div','records');
      for (const record of who.entries) {
        const key=record.number?'#'+record.number:record.sha?record.sha.slice(0,8):record.fork;
        const when=record.mergedAt||record.committedAt||record.createdAt;
        const href=record.fork?'https://github.com/'+record.fork:repoURL()+(record.number?'/pull/'+record.number:'/commit/'+record.sha);
        const row=state.source==='demo'?el('div'):link('',href);
        row.append(el('small','',when.slice(0,10)+'  ·  '+key),el('span','',record.title||record.fork||key));
        const gift=record.number ? null : museum?.recordGift(record);
        if(gift){
          const pair=el('section','recordPair');
          pair.append(row,gift);
          records.append(pair);
        }else records.append(row);
      }
      if(who.merges) {
        const merged=el('div','records');
        for(const row of who.merges) {
          const entry=link('',repoURL()+'/pull/'+row.number);
          entry.append(el('small','',row.mergedAt.slice(0,10)),el('span','','PR #'+row.number+' ↗'));
          merged.append(entry);
        }
        add(el('h3','',unit(who.merges.length,'pulls')),merged);
      }
      add(records);
    }
    const actions=el('div','actions');
    actions.append(button(tr('profiles'),roster,'pale','users'));
    if(museum) museum.personActions(actions,who);
    add(actions);
  }

  function pin(who) {
    dialog(personName(who)+' · '+tr('assigned'),true);
    const grid=el('div','gallery');
    const key=who.author.toLowerCase();
    const original=Object.keys(state.assign).find(s=>s.toLowerCase()===key);
    const choose=id=>{
      if(original)delete state.assign[original];
      if(id)state.assign[key]=id;
      close();
      stage();
    };
    for (const item of pool()) {
      const b=button(item.name[state.lang],()=>choose(item.id));
      b.dataset.id=item.id;
      decorateAnimal(b,item);
      on(b,original!==undefined&&state.assign[original]===item.id);
      grid.append(b);
    }
    const actions=el('div','actions');
    actions.append(button(tr('unpin'),()=>choose(null),'pale','shuffle'));
    add(p(tr('pinHelp')),grid,actions);
  }

  function shuffle() {
    const items=pool();
    const available=state.people.filter(p=>p.local || !Object.keys(state.assign).some(a=>
      a.toLowerCase()===p.author.toLowerCase()));
    if(items.length<2||!available.length) return toast(tr('noDraw'));
    const who=available[0];
    const previous=creature(who).id;
    for (let tries=0;tries<128;tries++) {
      const seed=1+Math.floor(Math.random()*0xffffffff);
      if (habitat.pick(items,who,state.data.repo,{seed}).id!==previous) {
        state.seed=seed;
        break;
      }
    }
    stage();
    toast(tr('draw')+' · '+state.seed);
  }

  function animals() {
    const all=habitat.pool(assets.animals,state.theme,'all');
    const native=habitat.pool(assets.animals,state.theme);
    const special=habitat.SPECIAL[state.theme]||habitat.NEWCOMERS[state.theme].map(a=>a.id);
    const local=new Set(native.map(o=>o.id));
    const ordered=[...native.filter(o=>special.includes(o.id)),
      ...native.filter(o=>!special.includes(o.id)),...all.filter(o=>!local.has(o.id))];
    const wild=habitat.wild(state.theme);
    dialog(tr(state.theme)+' · '+all.length,true);
    let selected=new Set(pool().map(o=>o.id)), choice=state.pool;
    const presets=el('div','choice'), grid=el('div','gallery');
    const actions=el('div','actions animalActions');
    const filter=el('div','animalFilter');
    const search=el('input','field');
    search.type='search';
    search.placeholder=tr('findAnimal');
    search.setAttribute('aria-label',search.placeholder);
    search.id='findAnimal';
    const empty=p(tr('noAnimal'));
    empty.setAttribute('role','status');
    let previous;
    const one=button(tr('oneAnimal'),()=>{
      single=!single;
      on(one,single);
      if(single) {
        previous={choice,selected:new Set(selected)};
        if(selected.size!==1){selected.clear();choice=null;}
      } else if(!selected.size)({choice,selected}=previous);
      update();
    },'pale');
    one.id='oneAnimal';
    let single=false;
    on(one,single);
    const naps=button(tr('sleepPoses'),()=>{
      const enabled=grid.classList.toggle('sleeping');
      on(naps,enabled);
      for(const b of grid.children){
        const tile=b.querySelector('.tile');
        tile.style.backgroundImage=enabled?'url('+assets.naps[b.dataset.id]+')':'';
      }
    },'pale');
    naps.id='sleepPoses';
    on(naps,false);
    filter.append(search,one,naps);
    search.oninput=()=>{
      const q=search.value.trim().toLowerCase();
      for(const [i,item] of ordered.entries()){
        grid.children[i].hidden=![item.name.en,item.name.zh,item.id].some(s=>s.toLowerCase().includes(q));
      }
      empty.hidden=Boolean(grid.querySelector('button:not([hidden])'));
    };
    empty.hidden=true;
    const commit=(draw=false)=>{
      if(!selected.size)return;
      state.pool=choice||[...selected];
      state.page=Math.min(state.page,Math.max(0,Math.ceil(state.people.length/limit())-1));
      for(const [login,id] of Object.entries(state.assign))if(!selected.has(id))delete state.assign[login];
      close();
      stage();
      if(draw)shuffle();
    };
    const apply=button(tr('apply'),()=>commit(),'primary');
    const draw=button(tr('shuffle'),()=>commit(true),'pale','shuffle');
    draw.id='shuffle';
    function update(){
      for (const b of grid.children)on(b,selected.has(b.dataset.id));
      for (const b of presets.children)on(b,b.dataset.pool==='special'
        ? selected.size===special.length && special.every(id=>selected.has(id))
        : choice===b.dataset.pool);
      apply.disabled=!selected.size;
      draw.disabled=selected.size<2;
      draw.hidden=single;
      apply.textContent=selected.size?tr('apply')+' · '+selected.size:tr('choose');
    }
    const presetsForWater=wild?[]:['all',...Object.keys(species.POOLS)];
    for (const name of ['regional','special','native',...presetsForWater]) {
      const b=button(tr(wild && name==='special'?'newcomers':name),()=>{
        single=false;
        on(one,false);
        search.value='';
        search.oninput();
        choice=name==='special'?[...special]:name;
        selected=new Set(habitat.pool(assets.animals,state.theme,choice).map(o=>o.id));
        update();
      });
      b.dataset.pool=name;
      presets.append(b);
    }
    for(const item of ordered) {
      const b=button(item.name[state.lang],()=>{
        choice=null;
        if(single)selected=new Set([item.id]);
        else if(selected.has(item.id))selected.delete(item.id);else selected.add(item.id);
        update();
      });
      decorateAnimal(b,item);
      b.dataset.id=item.id;
      if(special.includes(item.id)){
        b.classList.add('special');
        b.setAttribute('aria-label',item.name[state.lang]+' · '+tr(wild?'newcomers':'special'));
      }
      b.title=item.id + (item.artist ? ' · @'+item.artist:'');
      grid.append(b);
    }
    actions.append(apply,draw,button(tr('clear'),()=>{
      selected.clear();choice=null;update();
    },'pale'));
    add(p(tr('animalHelp')),presets,filter,grid,empty,actions);
    if(state.source!=='demo')add(el('h3','',tr('pinned')+' · '+Object.keys(state.assign).length),
      p(tr('pinGuide')),button(tr('profiles'),roster,'outline','users'));
    update();
  }

  function settings() {
    dialog(tr('options'));
    const spin=el('select','field');
    spin.id='pages';
    for(const pages of [1,2,3,4,5,6,7,8,9,10])spin.add(new Option(String(pages),String(pages)));
    spin.value=String(state.pages);
    const bots=el('input');
    bots.type='checkbox';bots.checked=state.bots;
    const check=el('label','check',tr('bots'));
    check.prepend(bots);
    const label=el('label','',tr('higher'));
    label.htmlFor='pages';
    add(p(tr('onePage')),label,spin,check,p(tr('dataHelp')),button(tr('apply'),()=>{
      const settings={pages:Number(spin.value),bots:bots.checked};
      const changed=state.pages!==settings.pages;
      close();
      const mode=core.kind(state.data);
      if(changed && state.source==='public' && mode!=='stars')load(state.data.repo,mode,settings);
      else setData(state.data,state.source,state.meta,settings);
    },'primary'));
  }
  function help() {
    dialog(tr('guide'));
    for (const [label,body] of [['gh','ghHelp'],['play','playHelp'],['refresh','refreshHelp']]) {
      add(el('h3','',tr(label)),p(tr(body)));
    }
    add(link(tr('helpLink'),project+'#readme'));
  }

  function download(filename,data,mime) {
    const a=el('a');
    a.download=filename;
    const blob = data instanceof Blob ? data : new Blob([data],{type:mime});
    a.href=URL.createObjectURL(blob);
    document.body.append(a);
    a.click();
    a.remove();
    setTimeout(()=>URL.revokeObjectURL(a.href),15000);
  }
  async function copyValue(text,b) {
    try {
      await navigator.clipboard.writeText(text);
      b.textContent=tr('copied');
    } catch {
      b.textContent=tr('manual');
      const field=el('textarea','code');
      field.value=text;
      field.readOnly=true;
      b.after(field);
      field.select();
    }
  }
  function save() {
    dialog(tr('export'));
    const data=state.data;
    const preset={repo:data.repo,theme:state.theme,pool:state.pool,mode:core.kind(data),pages:state.pages,
      bots:state.bots,seed:state.seed,assign:state.assign};
    const code=el('textarea','code');
    code.readOnly=true;
    code.setAttribute('aria-label','Markdown');
    const interactive=shareURL();
    const options={...preset,atlases:assets.atlases,
      archive:state.source==='public'?assets.archive:null,demo:state.source==='demo'};
    const scene=()=>card.svg(data,assets.animals,assets.scenes[preset.theme],options);
    const block=ReefEmbeds.create(data,assets.animals,options,interactive,'mergewild/');
    const simple=block.scene.replace('(mergewild/reef.svg','(reef.svg');
    const about=p('');
    const strip=el('div','portraits');
    const single=button('reef.svg',()=>download('reef.svg',scene(),'image/svg+xml'),'primary','download');
    const bundle=button(tr('zip'),()=>{
      download('mergewild.zip',ReefZip.bundle(block,scene(),assets.license));
    },'primary','download');
    const modes=el('div','choice');
    const withPeople=button(tr('withPeople'),()=>show(true));
    const onlyScene=button(tr('onlyScene'),()=>show(false));
    modes.append(withPeople,onlyScene);
    modes.hidden=!block.targets.length;
    for(const {file,title,profile} of block.targets){
      const a=link('',profile);
      const pic=new Image();
      pic.alt=title;
      pic.src='data:image/svg+xml,'+encodeURIComponent(block.files[file]);
      a.title=title;
      a.append(pic);
      strip.append(a);
    }
    function show(full) {
      on(withPeople,full);
      on(onlyScene,!full);
      strip.hidden=bundle.hidden=!full;
      single.hidden=full;
      about.textContent=tr(full?'bundleHelp':'exportHelp');
      code.value=full?block.markdown:simple;
      code.scrollTop=0;
      copyButton.replaceChildren(icon('copy'),tr('snippet'));
    }
    const copyButton=button(tr('snippet'),()=>copyValue(code.value,copyButton),'outline','copy');
    const actions=el('div','actions');
    actions.append(bundle,single,copyButton);
    if(interactive) {
      const share=button(tr('share'),()=>copyValue(interactive,share),'pale','share');
      actions.append(share);
    }
    show(!modes.hidden);
    add(modes,strip,about,code,actions,el('h3','',tr('snapshot')),p(tr('snapHelp')),
      button('reef.json',()=>download('reef.json',JSON.stringify(data,null,2)+'\n','application/json'),'pale','download'));
    if(state.source==='public'){
      add(el('h3','',tr('config')),p(tr('ownerHelp')),
        el('code','code','node scripts/export.js --config reef.config.json --out reef.svg'));
      const row=el('div','actions');
      row.append(button('reef.config.json',()=>download('reef.config.json',
        JSON.stringify(preset,null,2)+'\n','application/json'),'pale','download'));
      add(row);
    } else add(p(tr('configOnly')));
  }

  // Keep share links small. Local files, arbitrary author names and raw titles
  // never enter the URL. Only a validated public slug can cause a request.
  function shareURL(extraAuthor) {
    if(state.source==='file'||state.meta.imported)return null;
    const base=new URL('https://junan-junan.github.io/MergeWild/');
    if(location.protocol==='https:' && !location.search.includes('preview=')) {
      base.host=location.host;
      base.pathname=location.pathname;
    }
    if(state.home && extraAuthor) {
      base.searchParams.set('home','1');
      return base.href;
    }
    if(state.source==='public')base.searchParams.set('repo',state.data.repo);
    base.searchParams.set('view','1');
    base.searchParams.set('mode',core.kind(state.data));
    base.searchParams.set('theme',state.theme);
    base.searchParams.set('pool',Array.isArray(state.pool)?state.pool.join(','):state.pool);
    base.searchParams.set('seed',String(state.seed));
    if(state.pages>1)base.searchParams.set('pages',String(state.pages));
    if(state.source==='public'){
      const visible=new Set(state.people.filter(who=>core.profile(who)).map(who=>who.author.toLowerCase()));
      if(extraAuthor)visible.add(extraAuthor.toLowerCase());
      for(const [who,id] of Object.entries(state.assign)) {
        if(visible.has(who.toLowerCase())) base.searchParams.append('pin',who+'~'+id);
      }
    }
    if(state.bots)base.searchParams.set('bots','1');
    return base.href;
  }

  function animalURL(who,mode=core.kind(state.data)) {
    const url=new URL(shareURL(who.author));
    url.searchParams.set('mode',mode);
    url.searchParams.set('author',who.author);
    if(who.rows || state.meta.archiveTotal)url.searchParams.set('archive','1');
    return url.href;
  }

  // Look the login up in the loaded data. Unknown names never produce an
  // animal, a profile link, or an additional GitHub request.
  function revealAuthor() {
    if(!state.view || state.source!=='public' || !$('feedback').hidden)return;
    const query=new URLSearchParams(location.search);
    const login=query.get('author')?.toLowerCase();
    if(!login || !(state.data.pulls||state.data.commits))return;
    let who=state.people.find(p=>core.profile(p) && p.author.toLowerCase()===login);
    if(!who || query.get('archive')==='1') {
      const archived=publishedAuthors()?.get(login);
      if(archived) {
        const data=ReefHistory.asSample(archived,state.pages);
        setData(data,'public',{published:true,archiveTotal:archived.rows.length});
        who=state.people[0];
      }
    }
    if(!who)return toast(tr('absentAuthor'));
    const page=Math.floor(state.people.indexOf(who)/limit());
    if(page!==state.page){
      state.page=page;
      stage();
    }
    tank.reveal(who);
  }

  async function start() {
    const query=new URLSearchParams(location.search);
    const theme=query.get('theme');
    const mode=query.get('mode')||'auto';
    const animals=query.get('pool');
    state.view=query.get('view')==='1'||query.get('home')==='1';
    document.body.classList.toggle('view',state.view);
    $('make').href=location.pathname;
    state.home=query.get('home')==='1';
    // A published landing page opens on its own contributors. Explicit
    // gallery links and a plain offline build still open fictional examples.
    const landing=assets.published.some(item=>item.repo===assets.owner.repo)
      && !['view','theme','repo','demo','mode','pool','seed'].some(k=>query.has(k));
    if(state.home||landing){
      Object.assign(state,ownerSettings());
      state.data=core.snapshot(assets.owner.repo,[]);
      state.source='public';
      state.meta={scanned:0};
      language();
      return openOwner(['commits','pulls'].includes(mode)?mode:undefined);
    }
    if(card.THEMES.includes(theme))Object.assign(state,freshCast(theme,true));
    if(query.has('repo'))state.seed=0;
    const seed=Number(query.get('seed'));
    if(query.has('seed') && Number.isInteger(seed) && seed>=0 && seed<=0xffffffff)state.seed=seed;
    const pages=Number(query.get('pages'));
    if(Number.isInteger(pages) && pages>=1 && pages<=10)state.pages=pages;
    if(animals && animals.length<1200) {
      const ids=Object.hasOwn(species.POOLS,animals)||['regional','native','all'].includes(animals)?animals:animals.split(',');
      try {habitat.pool(assets.animals,state.theme,ids);state.pool=ids;} catch { /* use the safe preset */ }
    }
    state.bots=query.get('bots')==='1';
    if(query.has('repo') && state.view){
      let name;
      try {name=core.slug(query.get('repo'));} catch {name=assets.owner.repo;}
      // An empty scene, never fictional data attributed to a real repository.
      state.data=core.snapshot(name,[]);
      state.source='public';
      state.meta={scanned:0};
    }
    state.people=core.school(state.data);
    language();
    if(!ReefConfig.MODES.includes(mode))return;
    if(query.has('repo')){
      const pins=query.getAll('pin').slice(0,1000).map(s=>s.split('~'));
      const assign=Object.fromEntries(pins.filter(p=>p.length===2));
      const settings={};
      if(pins.length)try {habitat.check({assign},pool());settings.assign=assign;} catch { /* ignore malformed pins */ }
      const repo=query.get('repo');
      if(state.view && mode==='pulls' && publishedPulls(repo,settings))return;
      const snapshot=assets.published.find(item=>item.repo.toLowerCase()===repo.toLowerCase());
      if(state.view && mode==='commits' && state.pages===1 && snapshot){
        setData(snapshot,'public',{published:true},settings);
        return;
      }
      await load(repo,mode,settings);
    }
    else if(mode!=='auto')localDemo(mode);
  }

  function zoom(){
    const large=$('tankBox').classList.toggle('solo');
    $('expand').replaceChildren(icon(large?'collapse':'expand'));
    title($('expand'),large?'shrink':'expand');
    on($('expand'),large);
  }
  document.querySelectorAll('[data-icon]').forEach(node=>node.innerHTML=ReefIcons.draw(node.dataset.icon));
  $('brand').onclick=e=>{
    e.preventDefault();
    if(state.view)location.href=location.pathname;
    else if(assets.published.length)openOwner();
    else localDemo();
  };
  $('repoForm').onsubmit=e=>{e.preventDefault();load($('repo').value);};
  $('lang').onclick=()=>{state.lang=state.lang==='zh'?'en':'zh';language();};
  $('ours').onclick=()=>openOwner();
  $('demo').onclick=()=>localDemo('pulls',freshCast('rainforest',true));
  $('import').onclick=()=>$('json').click();
  $('json').onchange=async e=>{
    const file=e.target.files[0];
    e.target.value='';
    if(!file)return;
    cancel();
    const job=new AbortController();
    request=job;
    try {
      if(file.size>12*1024*1024)throw new Error();
      const data=core.parseFile(await file.text());
      if(job!==request)return;
      cancel();
      $('repo').value='';
      setData(data,data.demo?'demo':'file',{imported:true});
    } catch {
      if(job!==request)return;
      cancel();
      feedback('invalidFile');
    }
  };
  for (const b of $('modes').children) b.onclick=()=>{
    if(state.source==='file'||state.meta.imported)return toast(tr('fileMode'));
    if(state.source==='demo') localDemo(b.dataset.mode);
    else if(state.meta.published && state.data.repo===assets.owner.repo)
      openOwner(b.dataset.mode,true);
    else load(state.data.repo,b.dataset.mode);
  };
  $('guide').onclick=help;
  $('people').onclick=roster;
  $('animals').onclick=animals;
  $('surprise').onclick=()=>{
    const other=sceneOrder.filter(k=>k!==region(state.theme));
    const random=list=>list[Math.floor(Math.random()*list.length)];
    const key=random(other);
    chooseScene(key==='ocean'?random(zones):key);
    toast(tr(state.theme));
  };
  $('export').onclick=save;
  $('options').onclick=settings;
  $('pause').onclick=()=>pause(!tank.paused);
  $('photo').onclick=()=>$('sea').toBlob(blob=>{if(blob)download('mergewild.png',blob);});
  $('prev').onclick=()=>{state.page--;stage();};
  $('next').onclick=()=>{state.page++;stage();};
  $('expand').onclick=zoom;
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&!$('dialog').open&&$('tankBox').classList.contains('solo'))zoom();
  });

  const postcard=(...args)=>ReefPostcard({tank,state,download,assets},...args);
  museum=ReefMuseum({ $,state,assets,tank,el,button,icon,link,add,p,dialog,tr,toast,roster,postcard });
  ReefWorlds({$,state,assets,dialog,el,button,add,link,tr,art,creature,personName,unit});
  start().then(revealAuthor);
})();
