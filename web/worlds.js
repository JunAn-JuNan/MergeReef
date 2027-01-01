/* The two landscapes use the same animal assignments. Only one shared
 * commit (the merge base) and commits exclusive to each side are shown. */
window.ReefWorlds = function(ui){
  'use strict';
  const {$,state,assets,dialog,el,button,add,link,tr,art,creature,personName,unit}=ui;
  const api=ReefGitHub,core=ReefCore,t=(zh,en)=>state.lang==='zh'?zh:en;
  const github='https://github.com/';
  const control=$('worlds');
  let job;
  function stop(){job?.abort();job=null;}
  $('dialog').addEventListener('close',stop);

  // Fictional comparisons exercise the same normalizer without a fetch.
  function example(){
    const info=repo=>({repo,branch:'main'});
    return {home:info(assets.demo.repo),forks:['soda/tidepool','kiwi/lagoon','finn/tidepool'].map(info)};
  }
  function sample(up,down,index){
    const commit=i=>{
      const row=assets.demo.pulls[i];
      return {sha:core.seed(row.title).toString(16).padStart(8,'0').repeat(5),
        author:{login:row.author},commit:{author:{date:row.mergedAt},message:row.title}};
    };
    const ancestor=commit(12);
    const left=index===1?[]:[8,6,4,3,2],right=index===0?[7,1,0]:[];
    const side=(a,b,rows,other)=>api.difference(b,{
      merge_base_commit:ancestor,commits:rows.map(commit),ahead_by:rows.length,behind_by:other.length
    },a);
    return [side(down,up,left,right),side(up,down,right,left)];
  }

  async function compare(up,down,signal){
    const right=await api.compare(up,down,{signal});
    if(!right.behind)return [{ahead:0,data:core.commitSnapshot(up.repo,[])},right];
    const left=await api.compare(down,up,{signal});
    // A branch can move between requests. A mismatched pair is not a snapshot.
    const changed=(a,b)=>a.forkHead && b.upstreamHead && a.forkHead!==b.upstreamHead;
    if(left.base!==right.base || left.behind!==right.ahead || left.ahead!==right.behind ||
       changed(left,right)||changed(right,left))throw new core.ReefError('changed');
    return [left,right];
  }

  function landscape(people,sky){
    const canvas=el('canvas','worldArt');
    canvas.width=480;canvas.height=204;
    canvas.setAttribute('aria-hidden','true');
    const ctx=canvas.getContext('2d');
    ctx.imageSmoothingEnabled=false;
    const theme=state.theme;
    const cast=people.slice(0,4).map(creature);
    const layers=Object.values(assets.scenes[theme]).map(src=>{
      const image=new Image();image.src=src;return image;
    });
    const sheets=cast.filter(item=>item.gait).map(item=>ReefTank.atlas(item));
    function paint(){
      if(!canvas.isConnected || [...layers,...sheets].some(img=>!img.naturalWidth))return;
      for(const image of layers)ctx.drawImage(image,0,0);
      ReefWeather.atmosphere(ctx,theme,sky,480,204,0,false);
      const z=cast.length<3?1.85:1.45;
      cast.forEach((item,i)=>{
        const x=240+(i-(cast.length-1)/2)*(cast.length>3?97:122);
        const fly=item.anchor===28;
        const y=!item.gait?91+i%2*33:fly?60+i%2*11:item.gait==='paddle'?169:177;
        ctx.save();
        ctx.translate(x,y);
        const size=item.gait?z:z*3;
        ctx.scale(x>240?-size:size,size);
        if(item.gait)ReefTank.wildBody(ctx,item,fly?12:0);
        else ReefTank.body(ctx,item,0);
        ctx.restore();
      });
    }
    for(const img of [...layers,...sheets])if(!img.naturalWidth)img.addEventListener('load',paint,{once:true});
    requestAnimationFrame(paint);
    return canvas;
  }

  function render(body,status,up,down,pair,demo){
    const [left,right]=pair;
    const common=right.common?.commits||[];
    const shared=right.common?core.school(right.common,state.bots)[0]:null;
    const base=right.base.slice(0,8);
    const ref=(title,path)=>demo?el('span','',title):link(title,github+path);
    status.replaceChildren(!left.ahead&&!right.ahead?t('已同步','In sync'):t('共同祖先','Merge base'),
      ' · ',ref(base,up.repo+'/commit/'+right.base),shared?' · '+personName(shared):'');
    const grid=el('div','worldPair');
    const now=demo?Date.parse(assets.demo.pulls[0].mergedAt):Date.now();
    for(const [i,info] of [up,down].entries()){
      const {data,ahead,truncated}=pair[i];
      const panel=el('section','world');
      const head=el('div','worldHeader');
      head.append(el('strong','',i?'Fork':t('上游','Upstream')),
        el('span','worldCount',t('独有 '+ahead+' 次提交',unit(ahead,'commits')+' only here')));
      const name=ref(info.repo,info.repo);
      name.className='worldName';
      const rows=[...common,...data.commits];
      const unique=core.school(data,state.bots);
      const visible=shared?[shared,...unique.filter(who=>who.local!==shared.local ||
        who.author.toLowerCase()!==shared.author.toLowerCase())]:unique;
      const sky=ReefWeather.climate({commits:rows},{bots:state.bots,now});
      const branch=el('div','worldHeader');
      branch.append(el('small','',info.branch));
      if(sky)branch.append(el('small','',t('活跃 ','Active ')+sky.days+' / 7'+t(' 天',' days')));
      panel.append(head,name,branch,landscape(visible,sky?.kind));
      const cast=el('div','worldCast');
      if(!ahead)cast.textContent=t('没有独有提交','No exclusive commits');
      else if(!unique.length)cast.textContent=t('样本中没有可显示的作者','No visible authors in this sample');
      const list=el('div','worldNames');
      function fill(n){
        list.replaceChildren();
        for(const who of unique.slice(0,n)){
          const tip=who.entries[0];
          const row=ref('',info.repo+'/commit/'+tip.sha);
          row.append(art(creature(who)),el('span','',personName(who)),el('small','',tip.sha.slice(0,7)));
          row.title=tip.title;
          list.append(row);
        }
        if(n<unique.length)list.append(button(tr('loadMore')+' (+'+(unique.length-n)+')',()=>fill(n+24),'mini'));
      }
      fill(3);
      cast.append(list);
      if(truncated)cast.append(el('small','',t('仅展示部分提交作者','Partial author sample')));
      panel.append(cast);
      const tip=pair[i].forkHead||pair[1-i].upstreamHead;
      if(!demo && ahead && tip)panel.append(link(t('查看差异 ↗','View changes ↗'),
        github+info.repo+'/compare/'+right.base+'...'+tip,'mini'));
      grid.append(panel);
    }
    const note=el('p','worldNote',t(
      '两侧按共同祖先和各自独有的提交计算天气，最多画四人。名单只列独有提交的作者，每人链接到最近一条。',
      'Each scene uses the merge base and its own exclusive commits for weather and up to four animals. Lists show authors of exclusive commits, linked to their latest entry.'));
    body.replaceChildren(grid,note);
  }

  control.onclick=async()=>{
    if(state.source==='file'||state.meta.imported)return;
    const demo=state.source==='demo';
    dialog(t('Fork 平行世界','Fork worlds'),true);
    stop();
    const status=el('p','',tr('read')),body=el('div'),tools=el('div','worldTools');
    status.id='worldStatus';
    status.setAttribute('role','status');
    add(tools,status,body);
    const fail=err=>{
      const messages={
        changed:t('比较期间分支有更新，请重新读取。','The branches changed. Try again.'),
        noHistory:t('默认分支没有可比较的共同历史。','No shared history for these default branches.'),
        notFound:t('仓库、分支或共同历史不可用。','Repository, branch or shared history unavailable.')
      };
      status.textContent=messages[err.code]||tr(ReefText[err.code]?err.code:'badResponse');
      body.replaceChildren(button(t('重新读取','Retry'),$('worldPick')?.onchange||control.onclick,'pale'));
    };
    const initial=job=new AbortController();
    try{
      const {home,parent,forks,hasMore}=demo?example():
        await api.worlds(state.data.repo,{pages:state.pages,signal:initial.signal});
      if(job!==initial)return;
      const options=parent?[parent,...forks]:forks;
      if(!options.length){
        status.textContent=t('当前仓库没有可对比的公开上游或 Fork。','No public parent or forks to compare.');
        return;
      }
      const pick=el('select','field');
      pick.id='worldPick';
      const caption=el('label','',demo?tr('demoNote'):t('比较默认分支','Compare default branches'));
      caption.htmlFor=pick.id;
      for(const other of options)pick.add(new Option(
        (other===parent?t('上游','Upstream'):'Fork')+' · '+other.repo,other.repo));
      tools.append(caption,pick);
      if(hasMore)tools.append(el('small','',tr('partial')));
      pick.onchange=async()=>{
        stop();
        const active=job=new AbortController();
        const index=pick.selectedIndex,other=options[index];
        const [up,down]=other===parent?[parent,home]:[home,other];
        status.textContent=tr('read');
        body.replaceChildren();
        try{
          const pair=demo?sample(up,down,index):await compare(up,down,active.signal);
          if(job===active)render(body,status,up,down,pair,demo);
        }catch(err){if(job===active)fail(err);}
      };
      pick.onchange();
    }catch(err){if(job===initial)fail(err);}
  };
};
