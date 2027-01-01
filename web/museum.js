/* The public REST view is a sample. The optional archive is a complete
 * build-time index and is never mixed into the competition counters. */
window.ReefMuseum = function createMuseum(ui) {
  'use strict';
  const { $,state,assets,tank,el,button,icon,link,add,p,dialog,tr,toast }=ui;
  const core=ReefCore, history=ReefHistory, gifts=ReefGifts;
  const archive=assets.archive?history.open(assets.archive):null;
  const WHOLE=archive?.repo.toLowerCase();
  const extra=$('extra');
  const t=(zh,en)=>state.lang==='zh'?zh:en;
  const names={
    shell:['晚霞贝','Sunset shell'],pearl:['潮汐珍珠','Tide pearl'],coral:['鹿角珊瑚','Antler coral'],
    starfish:['金砂海星','Gold starfish'],crystal:['深海水晶','Sea crystal'],chest:['沉船宝箱','Lost treasure']
  };
  let sample, lastData, lastBots;
  const sprites={};
  let currentTheme;

  function paints() {
    if(currentTheme===state.theme)return;
    currentTheme=state.theme;
    for(const key of history.GIFTS) {
      const buffer=document.createElement('canvas');
      buffer.width=buffer.height=12;
      const ctx=buffer.getContext('2d');
      gifts.pixels(key,(x,y,ink)=>{ctx.fillStyle=ink;ctx.fillRect(x,y,1,1);},state.theme);
      sprites[key]=buffer;
    }
  }

  function glyph(key) {
    const node=document.createElementNS('http://www.w3.org/2000/svg','svg');
    node.setAttribute('viewBox','0 0 12 12');
    node.setAttribute('class','pixel');
    node.setAttribute('aria-hidden','true');
    node.innerHTML=gifts.svg(key,state.theme);
    return node;
  }
  function label(id) {return t(...(gifts.label(id,state.theme)||names[id]));}
  function ref(row) {return row.number?'#'+row.number:row.sha?.slice(0,7)||row.fork;}
  function date(row) {return new Date(row.at).toISOString().slice(0,10);}
  function url(row,repo) {
    return 'https://github.com/'+(row.fork||repo+(row.sha?'/commit/'+row.sha:'/pull/'+row.number));
  }
  function showName(row){
    return row.author?(row.local?'':'@')+row.author:t('已注销用户','Deleted user');
  }
  function refresh() {
    if(lastData!==state.data || lastBots!==state.bots) {
      lastData=state.data;
      lastBots=state.bots;
      const pulls=state.data.pulls?.filter(row=>state.bots||!row.bot);
      sample=pulls?.length?history.open(history.fromSample({repo:state.data.repo,pulls})):null;
    }
    $('shelf').hidden=!sample;
    $('shelf').onclick=open;
    extra.replaceChildren();
    groupPins=[];
    if(state.data.stars>0)starsPanel();
    tank.draw();
  }

  function paint(ctx,w,h,time) {
    if(state.data.stars>0)paintStars(ctx,w,h,time);
  }
  function open() {
    if(!sample)return ui.roster();
    shelf(sample,sample.rows.at(-1).shelf,false);
  }

  function shelf(map,at,full) {
    const keys=[...map.shelves.keys()].sort((a,b)=>a-b);
    let i=Math.max(0,keys.indexOf(at));
    dialog(t('合并收藏柜','Merge collection'),true);
    const text=full ? t('发布时的全量合并档案，含机器人和已注销作者。','All merges at publication, including bots and deleted authors.'):
      state.source==='demo'?tr('demoNote'):t('当前快照中的 PR。编号与 Issue 共用，未占用的位置留空。','PRs in this sample. Gaps can be issues or PRs outside this view.');
    add(p(text));
    if(!map.rows.length)return;
    const nav=el('div','shelfNav');
    const prev=button('',()=>{i--;draw();},'pale','left');
    const next=button('',()=>{i++;draw();},'pale','right');
    prev.setAttribute('aria-label',tr('prev'));next.setAttribute('aria-label',tr('next'));
    const heading=el('strong');
    const lookup=el('input','field');
    lookup.placeholder=t('#编号 或 @作者','#PR or @author');
    lookup.setAttribute('aria-label',t('查找 PR 号或作者，纯数字账号请加 @','PR or author. Prefix numeric logins with @.'));
    lookup.type='search';
    const message=el('small');
    message.setAttribute('role','status');
    const matches=el('div','shelfMatches');
    const grid=el('div','shelfGrid');
    function locate(row){
      if(!row){message.textContent=tr('emptySearch');return;}
      i=keys.indexOf(row.shelf);draw();
      const b=grid.querySelector('[data-pr="'+row.number+'"]');
      b.classList.add('found');b.focus();
    }
    function clearSearch(){
      message.textContent='';
      matches.replaceChildren();
      grid.querySelector('.found')?.classList.remove('found');
    }
    const search=()=>{
      clearSearch();
      const query=lookup.value.trim();
      if(!query)return;
      if(/^#?\d+$/.test(query))return locate(map.find(Number(query.replace(/^#/,''))));
      const author=query.replace(/^@/,'').toLowerCase();
      // The current sample or archive is already in merge order.
      for(const row of map.rows){
        if(row.author?.toLowerCase()===author){
          matches.append(button(ref(row)+' · '+date(row),()=>locate(row),'pale'));
        }
      }
      if(matches.firstChild)matches.firstChild.focus();
      else message.textContent=tr('emptySearch');
    };
    lookup.oninput=()=>{
      clearSearch();
      const value=lookup.value.trim();
      if(/^\d+$/.test(value))message.textContent=t('按编号查 PR。查数字账号请加 @。','Digits find a PR. Use @ for numeric logins.');
    };
    lookup.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();search();}};
    const find=button(t('定位','Find'),search,'ink');
    const tools=el('div','shelfFind');
    tools.append(lookup,find,message);
    function draw(){
      prev.disabled=i===0;next.disabled=i===keys.length-1;
      message.textContent='';
      const key=keys[i];
      const rows=map.page(key);
      heading.textContent=t('第 '+key+' 区','Shelf '+key)+' · '+(i+1)+' / '+keys.length;
      grid.replaceChildren();
      for(let slot=0;slot<history.SLOTS;slot++){
        const row=rows.find(v=>v.slot===slot);
        if(!row){
          const empty=el('span','void','·');
          empty.setAttribute('aria-hidden','true');
          grid.append(empty);continue;
        }
        const b=button(ref(row),()=>show(row,map,full));
        b.prepend(glyph(row.gift));
        b.title=label(row.gift)+' · '+showName(row);
        b.dataset.pr=String(row.number);
        grid.append(b);
      }
    }
    nav.append(prev,heading,next);
    add(tools,matches,nav,grid);
    if(!full && state.source==='public' && WHOLE===map.repo.toLowerCase() && archive.rows.length){
      add(button(t('查看发布存档','Published archive'),()=>shelf(archive,archive.rows.at(-1)?.shelf,true),'pale'));
    }
    draw();
  }

  function show(row,map,full=false) {
    paints();
    const repo=map?.repo||state.data.repo;
    const fromDemo=!full&&state.source==='demo';
    dialog(label(row.gift)+' · '+ref(row));
    const title=el('div','detail');
    const text=el('div');
    text.append(el('strong','',showName(row)),el('small','',repo),el('small','',date(row)+' UTC'));
    title.append(glyph(row.gift),text);
    add(title);
    if(row.number)add(p(t('固定位置 · 第 '+row.shelf+' 区，第 '+(row.slot+1)+' 格',
      'Permanent position · Shelf '+row.shelf+' / Slot '+(row.slot+1))));
    const detail=state.data.pulls?.find(pr=>pr.number===row.number);
    if(row.title||detail?.title)add(p(row.title||detail.title));
    if(fromDemo)add(p(tr('demoNote')));
    const actions=el('div','actions');
    if(!fromDemo)actions.append(link(tr('sourceCode'),url(row,repo),'outline'));
    if(row.number)actions.append(button(t('返回收藏柜','Collection'),()=>{
      shelf(map||sample,row.shelf,full);
    },'pale','left'));
    if(ui.postcard)actions.append(button(t('保存纪念卡','Save postcard'),()=>ui.postcard(row,repo,fromDemo,
      label(row.gift),sprites[row.gift]),'primary','download'));
    add(actions);
  }
  function recordGift(row){
    const gift=history.GIFTS[core.seed(row.sha||row.fork)%history.GIFTS.length];
    const openCard=()=>show({...row,gift,at:Date.parse(row.committedAt||row.createdAt)});
    const b=button('',openCard,'recordGift');
    b.append(glyph(gift));
    b.title=t('纪念卡','Postcard')+' · '+ref(row);
    b.setAttribute('aria-label',b.title);
    return b;
  }
  function personActions(actions,who){
    const row=sample?.rows.findLast(r=>r.author.toLowerCase()===who.author.toLowerCase());
    if(row)actions.append(button(t('我的纪念物','My keepsake'),()=>show(row),'primary'));
  }

  // Stars represent ranges, not named users. Each group has a corresponding light.
  let lit=new Set(), counter, groupPins=[];
  function starsPanel(){
    lit=new Set();
    const panel=el('section','museum');
    const head=el('div','museumHead');
    counter=el('strong','serial');
    head.append(el('h2','',t('点亮星海','Light the sea')),counter);
    const row=el('div','starTokens');
    for(const [i,who] of state.people.entries()){
      const b=button('',()=>light(i),'starToken','star');
      b.title=who.author+' · '+unitStars(who.weight);
      b.setAttribute('aria-label',b.title);
      b.setAttribute('aria-pressed','false');
      row.append(b);
    }
    const restart=button(tr('reset'),()=>{starsPanel();tank.draw();},'mini');
    row.append(restart);
    panel.append(head,p(t('点击水中的星光或下方星星，每颗代表一组真实数量。','Tap the glints in the water or stars below. Each marks a group of stars.')),row);
    extra.replaceChildren(panel);
    tally();
  }
  function unitStars(n) {return n.toLocaleString()+' '+(state.lang==='en'&&n===1?'star':tr('stars'));}
  function tally(){
    if(!counter)return;
    const n=[...lit].reduce((sum,i)=>sum+state.people[i].weight,0);
    counter.textContent=n.toLocaleString()+' / '+unitStars(state.data.stars);
  }
  function light(i){
    if(lit.has(i))return;
    lit.add(i);
    const node=document.querySelectorAll('.starToken')[i];
    node?.setAttribute('aria-pressed','true');
    tally();
    if(lit.size===state.people.length)toast(t('星海已点亮！','The reef is aglow!'));
    tank.draw();
  }
  function paintStars(ctx,w,h,time) {
    groupPins=[];
    const n=state.people.length;
    for(let i=0;i<n;i++){
      const x=w*(.1+.8*((i*17+3)%n+.5)/n);
      const y=h*(.20+.54*((i*13+3)%17)/17)+Math.sin(time+i)*5;
      const active=lit.has(i);
      const s=active?10:6;
      ctx.save();
      ctx.fillStyle=active?'#fff29e':'#d1fcff';
      ctx.shadowColor=active?'#ffe16b':'#8feaff';
      ctx.shadowBlur=active?20:8;
      ctx.fillRect(x-s,y-1,s*2,3);ctx.fillRect(x-1,y-s,3,s*2);
      ctx.fillRect(x-3,y-3,7,7);
      ctx.restore();
      groupPins.push({x,y,i});
    }
  }
  function collect(x,y){
    const p=groupPins.find(a=>!lit.has(a.i)&&Math.hypot(x-a.x,y-a.y)<17);
    if(!p)return false;
    light(p.i);
    return true;
  }

  return {refresh,paint,click:collect,open,personActions,recordGift};
};
