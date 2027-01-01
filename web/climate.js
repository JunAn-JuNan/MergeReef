/* Static snapshots end on their newest record. Live samples end at load time. */
window.ReefClimate = function(ui){
  'use strict';
  const {$,state,tank,el,button,icon,dialog,add,close,unit,p}=ui;
  const t=(zh,en)=>state.lang==='zh'?zh:en;
  const control=$('weather');
  let mode='auto',sample,report,now,bots;
  function label(kind){
    const land=ReefHabitats.wild(state.theme);
    switch(kind){
      case 'night':return land?t('静夜','Night'):t('夜光','Night glow');
      case 'dawn':return land?t('晨雾','Dawn'):t('薄雾','Mist');
      case 'sun':return land?t('晴日','Sun'):t('光束','Sunbeams');
      case 'rain':
        if(state.theme==='desert')return t('风沙','Sand gusts');
        if(state.theme==='arctic')return t('飘雪','Snow');
        return land?t('阵雨','Showers'):t('涌流','Surge');
      case 'off':return t('原景','Original');
      default:return t('跟随样本','Automatic');
    }
  }
  function refresh(){
    if(sample!==state.data || bots!==state.bots){
      sample=state.data;
      bots=state.bots;
      mode='auto';
      const last=Date.parse(sample.commits?.[0]?.committedAt||sample.pulls?.[0]?.mergedAt);
      const live=state.source==='public' && !state.meta.published;
      // The fictional demo has its own calendar, even on older devices.
      const demo=state.source==='demo' && !state.meta.imported;
      now=demo?last:live?Date.now():Math.min(Date.now(),last);
      report=ReefWeather.climate(sample,{bots,now});
    }
    control.hidden=!report;
    tank.sky=mode==='auto'?report?.kind:mode;
    if(!report)return;
    const name=label(tank.sky);
    control.dataset.kind=tank.sky;
    control.dataset.days=report.days;
    control.title=t('生态天气','Habitat weather')+' · '+name;
    control.setAttribute('aria-label',control.title);
    const prefix=mode==='auto'?t('天气','Weather'):t('预览','Preview');
    const mark=tank.sky!=='rain'?tank.sky:state.theme==='arctic'?'snow':
      !ReefHabitats.wild(state.theme)||state.theme==='desert'?'wind':'rain';
    control.replaceChildren(icon(mark==='off'?'sun':mark),prefix+' · '+name);
  }
  control.onclick=()=>{
    dialog(t('生态天气','Habitat weather'));
    const stamp=ms=>new Date(ms).toISOString().slice(0,10);
    const range=stamp(now-6*86400000)+' – '+stamp(now)+' UTC';
    const count=unit(report.count,sample.pulls?'pulls':'commits');
    add(el('strong','',range),p(t('当前样本有 '+count+'，覆盖 '+report.days+' 天。',
      'This sample has '+count+' across '+report.days+' active days.')));
    const grid=el('div','skies');
    const choose=k=>{
      const b=button('',()=>{mode=k;refresh();tank.draw();close();});
      b.dataset.sky=k;
      b.setAttribute('aria-pressed',String(mode===k));
      grid.append(b);
      return b;
    };
    for(const [key,days] of Object.entries({night:'0',dawn:'1–2',sun:'3–4',rain:'5–7'})){
      const b=choose(key);
      const c=el('canvas');
      c.width=240;c.height=tank.small?166:102;
      c.setAttribute('aria-hidden','true');
      const ctx=c.getContext('2d');
      ctx.imageSmoothingEnabled=false;
      const scene=tank.planes,theme=state.theme,small=tank.small;
      const draw=()=>{
        if(!c.isConnected || Object.values(scene).some(img=>!img.naturalWidth))return;
        for(const plane of ['water','middle','near','edge']){
          ctx.drawImage(scene[plane],0,0,c.width,c.height);
          if(plane==='middle')ReefWeather.atmosphere(ctx,theme,key,c.width,c.height,0,small);
        }
      };
      for(const img of Object.values(scene))if(!img.naturalWidth)img.addEventListener('load',draw,{once:true});
      requestAnimationFrame(draw);
      b.append(c,label(key),el('small','',days+t(' 天',' days')));
    }
    choose('auto').textContent=label('auto')+' · '+label(report.kind);
    choose('off').textContent=label('off');
    add(grid,p(t('点上方场景可临时预览。天气会出现在照片中，README 保留原景。',
      'Preview any sky. Photos include the weather. README images keep the original scene.')));
  };
  return refresh;
};
