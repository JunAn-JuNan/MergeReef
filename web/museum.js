/* The public REST view is a sample. The optional archive is a complete
 * build-time index and is never mixed into the competition counters. */
window.ReefMuseum = function createMuseum(ui) {
  'use strict';
  const { $,state,assets,tank,el,button,icon,link,add,p,dialog,tr,details,close,download,toast }=ui;
  const core=ReefCore, history=ReefHistory, gifts=ReefGifts;
  const archive=assets.archive?history.open(assets.archive):null;
  const WHOLE=archive?.repo.toLowerCase();
  const extra=$('extra');
  const t=(zh,en)=>state.lang==='zh'?zh:en;
  const names={
    shell:['晚霞贝','Sunset shell'],pearl:['潮汐珍珠','Tide pearl'],coral:['鹿角珊瑚','Antler coral'],
    starfish:['金砂海星','Gold starfish'],crystal:['深海水晶','Sea crystal'],chest:['沉船宝箱','Lost treasure']
  };
  let sample=null, items=[], selected=0, playing=false, timer=0, pins=[], buttons={}, startTime=-1;
  let lastData=null, lastBots=false, mode='pulls', firstSeen=new Map();
  const sprites={};
  let currentTheme,highlight=false;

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
  function stop() {
    playing=false;
    clearTimeout(timer);
    if(buttons.play) {
      buttons.play.replaceChildren(icon('play'),t('回放','Replay'));
      buttons.play.setAttribute('aria-pressed','false');
    }
  }
  function play() {
    if(playing){stop();return;}
    if(tank.paused)ui.pause(false);
    playing=true;
    if(selected>=items.length-1)seek(0);
    buttons.play.replaceChildren(icon('pause'),t('暂停','Pause'));
    buttons.play.setAttribute('aria-pressed','true');
    const advance=()=>{
      if(!playing)return;
      if(selected>=items.length-1){stop();return;}
      seek(selected+1);
      timer=setTimeout(advance,Math.max(320,Math.min(1450,20000/items.length)));
    };
    timer=setTimeout(advance,720);
  }
  function spotlight(row) {
    const who=state.people.find(person=>person.author.toLowerCase()===row.author?.toLowerCase()&&!!person.local===!!row.local);
    if(!who)return;
    const i=state.people.indexOf(who);
    const page=Math.floor(i/ui.limit());
    if(state.page!==page) {
      state.page=page;
      ui.stage(true);
    }
    tank.focus=who;
  }

  function seek(i,fromInput=false) {
    if(!items.length)return;
    if(fromInput)stop();
    selected=Math.max(0,Math.min(items.length-1,i));
    const row=items[selected];
    buttons.slider.value=String(selected);
    buttons.slider.setAttribute('aria-valuetext',ref(row)+' · '+showName(row));
    buttons.count.textContent=(selected+1)+' / '+items.length;
    buttons.chip.replaceChildren(glyph(row.gift));
    buttons.who.textContent=ref(row)+' · '+showName(row);
    buttons.when.textContent=date(row)+'  /  '+label(row.gift);
    buttons.record.title=buttons.who.textContent;
    buttons.record.setAttribute('aria-label',buttons.who.textContent);
    buttons.record.onclick=()=>{stop();show(row);};
    highlight=fromInput||playing;
    if(fromInput || playing)spotlight(row);
    // Page changes reset the scene clock. Start the delivery on the new page.
    startTime=tank.scene.time;
    if(mode==='pulls') {
      tank.works=ReefWorks.plan(items,selected,state,tank.items,state.data.repo);
      const {site,job,count}=tank.works;
      const animal=site.actor.name[state.lang];
      buttons.work.textContent=t('共建 '+count+' 次 · ','Build '+count+' · ')+
        showName(row)+t(' 的'+animal+job[0],' · '+animal+' '+job[1]);
    }
    if (selected===items.length-1 && !playing && !fromInput) tank.focus=null;
    syncVisibility();
  }

  function syncVisibility() {
    for(const f of tank.scene.fish){
      const first=firstSeen.get((f.person.local?'git:':'')+f.person.author.toLowerCase());
      f.hidden=first!==undefined && first>selected;
    }
    tank.syncChoices();
    tank.draw();
  }

  function refresh() {
    paints();
    if(lastData!==state.data || state.bots!==lastBots) {
      stop();
      lastData=state.data;
      lastBots=state.bots;
      mode=core.kind(state.data);
      const rows=core.records(state.data).filter(r=>state.bots||!r.bot);
      sample=mode==='pulls'?history.fromSample({...state.data,pulls:rows}):null;
      items=sample ? history.open(sample).rows : rows.map((row,i)=>({...row,
        at:Date.parse(row.committedAt||row.createdAt),gift:history.GIFTS[
          core.seed(row.sha||row.fork)%history.GIFTS.length], order:rows.length-i})).sort((a,b)=>a.at-b.at);
      selected=Math.max(0,items.length-1);
      firstSeen=new Map();
      for(const [idx,row] of items.entries()) {
        const key=(row.local?'git:':'')+row.author.toLowerCase();
        if(!firstSeen.has(key))firstSeen.set(key,idx);
      }
    }
    stop();
    extra.replaceChildren();
    tank.works=null;
    pins=[];
    buttons={};
    if(!items.length){
      if(mode==='stars' && state.data.stars>0) starsPanel();
      tank.draw();
      return;
    }
    const panel=el('section','museum');
    const head=el('div','museumHead');
    const headings={
      pulls:t('合并收藏馆','Merge collection'),commits:t('提交时间线','Commit timeline'),
      forks:t('分叉航线','Fork routes')
    };
    const heading=el('h2','',headings[mode]);
    const view=button(mode==='pulls'?t('打开收藏柜','Browse keepsakes'):tr('profiles'),open,'mini','right');
    view.id='shelf';
    head.append(heading,view);
    const band=el('div','band');
    const record=button('',()=>{},'keepsake');
    record.id='memento';
    const chip=el('span','medal');
    const who=el('strong'),when=el('small');
    const desc=el('span');
    desc.append(who,when);
    record.append(chip,desc);
    const range=el('input','timeline');
    range.type='range';
    range.min='0';
    range.max=String(items.length-1);
    range.step='1';
    range.disabled=items.length<2;
    range.setAttribute('aria-label',heading.textContent);
    range.oninput=()=>seek(Number(range.value),true);
    const count=el('span','serial');
    const start=button('',play,'pale','play');
    start.id='replay';
    start.disabled=items.length<2;
    buttons={chip,record,who,when,count,slider:range,play:start};
    band.append(record,range,count,start);
    panel.append(head,band);
    if(mode==='pulls'){
      buttons.work=el('strong');
      buttons.work.id='work';
      const line=el('p','caption');
      line.append(buttons.work,el('br'),t('拖动回放条，看动物如何一起建设栖息地。点击纪念物查看 PR。','Scrub to see the animals build together. Open a keepsake for its PR.'));
      panel.append(line);
    }
    extra.append(panel);
    stop();
    seek(selected);
  }

  function paint(ctx,w,h,time) {
    pins=[];
    if(mode==='stars'){paintStars(ctx,w,h,time);return;}
    if(!items.length)return;
    if(tank.works && highlight && !tank.paused) {
      const actor=tank.scene.fish.find(f=>f.person===tank.focus&&!f.hidden);
      const u=(time-startTime)/.83;
      if(actor && u>=0 && u<1) {
        const {site,job}=tank.works;
        const target=ReefWorks.place(site,w,h);
        const x=actor.x+(target.x-actor.x)*u;
        const y=actor.y+(target.y-actor.y)*u-h*.25*Math.sin(Math.PI*u);
        const z=target.z+1;
        ctx.save();
        ctx.translate(Math.round(x),Math.round(y));
        ctx.rotate(u*Math.PI);
        ctx.fillStyle='#173149';
        ctx.fillRect(-4*z,-2*z,8*z,4*z);
        ctx.fillStyle=job[2];
        ctx.fillRect(-3*z,-z,6*z,2*z);
        ctx.fillStyle='#ffffd1';
        ctx.fillRect(-2*z,-z,2*z,z);
        ctx.restore();
      }
    }
    if(tank.wild) {
      const age=time-startTime;
      if(!highlight || age>=2.2)return;
      const row=items[selected];
      const f=tank.scene.fish.find(a=>a.person===tank.focus);
      if(!f)return;
      const z=Math.max(2,Math.min(w/250,4));
      const x=Math.round(f.x),y=Math.round(Math.max(26,f.base-f.item.height*f.size*(f.air?.5:1)-age*18-23));
      ctx.save();
      ctx.globalAlpha=Math.min(1,(2.2-age)*2);
      ctx.shadowColor='#fff598';ctx.shadowBlur=14;
      ctx.drawImage(sprites[row.gift],x-6*z,y-6*z,12*z,12*z);
      ctx.restore();
      pins.push({x,y,rad:Math.max(17,z*7),row});
      return;
    }
    const small=w<1.55*h;
    const max=small?4:6;
    const list=items.slice(Math.max(0,selected-max+1),selected+1);
    const scale=small?Math.min(2,w/162):Math.min(3,w/342);
    const gap=scale*17;
    list.forEach((row,i)=>{
      const current=i===list.length-1;
      const x=Math.round(w*.485+(i-(list.length-1)/2)*gap);
      const floor=h*(small ? .803 : .858)+Math.sin(i*1.78)*4;
      const age=Math.max(0,time-startTime);
      const lift=current && !tank.paused ? Math.max(0,1-age/.93)**2*h*.55 : 0;
      const y=Math.round(floor+Math.sin(2*time+row.order)*3-lift);
      const z=scale*(current?1.13:.9);
      ctx.save();
      ctx.fillStyle='#07183490';
      ctx.beginPath();
      ctx.ellipse(x,floor+z*7,z*7,z*1.7,0,0,Math.PI*2);
      ctx.fill();
      if(current) {
        ctx.shadowColor='#fff6ae';ctx.shadowBlur=12;
        ctx.fillStyle='#fff39a';
        ctx.fillRect(x+z*4,y-z*10,2,8);
        ctx.fillRect(x+z*4-3,y-z*10+3,8,2);
      }
      ctx.drawImage(sprites[row.gift],x-z*6,y-z*6,z*12,z*12);
      ctx.restore();
      pins.push({x,y,rad:Math.max(16,z*7),row});
    });
  }
  function click(x,y) {
    if(mode==='stars')return collect(x,y);
    const item=pins.find(pin=>Math.hypot(x-pin.x,y-pin.y)<pin.rad);
    if(!item)return false;
    stop();
    show(item.row);
    return true;
  }

  function open(){
    stop();
    if(!sample||!items.length){ui.roster();return;}
    const map=history.open(sample);
    shelf(map,items[selected]?.shelf,false);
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
      shelf(map||history.open(sample),row.shelf,full);
    },'pale','left'));
    if(ui.postcard)actions.append(button(t('保存纪念卡','Save postcard'),()=>ui.postcard(row,repo,fromDemo,
      label(row.gift),sprites[row.gift]),'primary','download'));
    add(actions);
  }
  function personActions(actions,who){
    if(mode!=='pulls')return;
    const row=items.findLast(r=>r.author.toLowerCase()===who.author.toLowerCase());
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

  return {refresh,paint,click,open,personActions,stop,syncVisibility};
};
