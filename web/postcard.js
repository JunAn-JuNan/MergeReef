/* A postcard is a locally rendered PNG. Only validated names, identifiers
 * and dates go on it. It never requests a remote image or user avatar. */
window.ReefPostcard = function postcard(ui, row, repo, demo, name, sprite) {
  'use strict';
  const {tank, state, download, assets} = ui;
  const pic = document.createElement('canvas');
  pic.width=1200;
  pic.height=800;
  const pen=pic.getContext('2d');
  const ink='#102e40', cream='#fffef1', teal='#08786f', mono='"Cascadia Mono",Consolas,monospace';
  const t=(zh,en)=>state.lang==='zh'?zh:en;
  const text=(value,x,y,size,color=ink,max=1040,font=mono)=>{
    pen.fillStyle=color;pen.font='bold '+size+'px '+font;
    let line=String(value);
    if(pen.measureText(line).width>max) {
      while(line && pen.measureText(line+'…').width>max)line=line.slice(0,-1);
      line+='…';
    }
    pen.fillText(line,x,y);
  };
  const box=(x,y,w,h,c,r=18)=>{
    pen.beginPath();pen.roundRect(x,y,w,h,r);pen.fillStyle=c;pen.fill();
  };
  const id = row.number?'PR #'+row.number:row.sha?'COMMIT '+row.sha.slice(0,8):'FORK';
  const author = row.author ? (row.local?'':'@')+row.author : t('已注销用户','Deleted account');
  pen.imageSmoothingEnabled=false;
  box(0,0,1200,800,'#c2ebdb',0);
  for(let i=0;i<1200;i+=20)for(let j=0;j<800;j+=20){
    pen.fillStyle='#a1d3c4';pen.fillRect(i,j,3,3);
  }
  box(49,51,1104,710,ink,33);
  box(46,42,1104,710,ink,33);
  box(51,47,1094,700,cream,28);
  text('MergeWild',88,113,43,teal);
  text(demo?t('虚构示例  /  DEMO','FICTIONAL DEMO'):t('自然图鉴  /  FIELD LOG','COLLECTOR EDITION'),810,110,24,ink,300);
  pen.save();
  pen.beginPath();pen.roundRect(79,144,1038,374,14);pen.clip();
  const frame = key=> {
    const layer=tank.planes[key];
    if(layer?.naturalWidth)pen.drawImage(layer,79,144,1038,374);
  };
  box(79,144,1038,374,'#144576');
  frame('water');frame('middle');
  for(let i=0;!tank.wild && i<25;i++) {
    pen.beginPath();pen.arc(120+(i*443)%922,175+(i*229)%300,2+i%6,0,2*Math.PI);
    pen.lineWidth=2;pen.strokeStyle='#ffffff88';pen.stroke();
  }
  const swimmer=ReefHabitats.pick(ReefHabitats.pool(assets.animals,state.theme,state.pool),
    {...row,author:row.author||id},repo,state);
  pen.save();
  if(tank.wild) {
    const flying=swimmer.anchor===28;
    pen.translate(503,flying?314:swimmer.gait==='paddle'?431:466);
    pen.scale(5,5);
    ReefTank.wildBody(pen,swimmer,flying?12:0);
  } else {
    pen.translate(503,319);pen.scale(16,16);
    ReefTank.body(pen,swimmer,0);
  }
  pen.restore();
  frame('near');frame('edge');
  pen.shadowColor='#fff89f';pen.shadowBlur=28;
  pen.drawImage(sprite,736,274,108,108);
  pen.shadowBlur=0;
  for(const [x,y] of [[755,243],[844,270],[683,360]]){
    pen.fillStyle='#fff9ad';pen.fillRect(x-12,y-3,24,6);pen.fillRect(x-3,y-12,6,24);
  }
  box(99,164,320,53,'#07182adc',10);text(id,118,201,28,'#f3fff6',285);
  pen.restore();
  text(author,85,592,46,ink,710);
  text(repo,87,648,29,teal,705);
  const address=row.number?t('第 '+row.shelf+' 区 / 第 '+(row.slot+1)+' 格',
    'SHELF '+row.shelf+' / SLOT '+(row.slot+1)):t('自然图鉴','FIELD LOG');
  text(address+'  ·  '+name,87,706,23,ink,690);
  pen.strokeStyle='#9cbdb6';pen.setLineDash([9,9]);pen.lineWidth=3;
  pen.beginPath();pen.moveTo(833,546);pen.lineTo(833,721);pen.stroke();
  text(new Date(row.at).toISOString().slice(0,10),864,592,29,ink,237);
  text(row.number?'MERGED':row.sha?'COMMITTED':'FORKED',864,644,31,teal,230);
  text('UTC  ·  '+state.theme.toUpperCase(),864,705,21,'#4d6b6d',241);
  pic.toBlob(blob=>{if(blob)download('mergewild-'+(row.number||row.sha?.slice(0,8)||'fork')+'.png',blob);});
};
