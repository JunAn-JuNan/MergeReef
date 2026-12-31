/* CSS-only renderer for the two rows of each wildlife atlas. Reuse the PNG
 * once per species and clip every instance to one frame. No remote images. */
(function(root,factory){
  if(typeof module==='object' && module.exports) module.exports=factory(require('./trails.js'));
  else root.ReefAtlas=factory(root.ReefTrails);
})(globalThis, trails => {
  'use strict';
  const number=n=>String(+n.toFixed(4));
  const pct=n=>number(n*100)+'%';
  const STYLE=[
    '@keyframes stride{to{transform:translateX(-1024px)}}',
    '.sheet{image-rendering:pixelated;pointer-events:none}',
    '.resident:hover .stance,.resident:focus .stance{animation:none!important;transform:translateY(-56px)}',
    '.resident:hover .orient,.resident:focus .orient{animation-play-state:paused!important}'
  ].join('\n');

  function svg(f,index,assets,defs,style) {
    const {item,period,phase,size,cycle}=f;
    const file=assets?.[item.id];
    if (!/^data:image\/png;base64,[a-zA-Z0-9+/]+=*$/.test(file)) throw new Error('Missing atlas '+item.id);
    const key='s-'+item.id;
    if(!defs.has(key)) defs.set(key,'<image id="'+key+
      '" class="sheet" width="1024" height="112" xlink:href="'+file+'"/>');
    const duration=number(period)+'s';
    const delay=number(-period*phase)+'s';
    const linear=duration+' linear '+delay+' infinite';
    const path=trails.keyframes(f);
    const frames=path.map(k=>pct(k.p)+'{transform:translate('+
      number(k.x)+'px,'+number(k.y)+'px)}');
    // The foreground nameplate shares the patrol, but never banks or flips.
    if(f.air)style.push('@keyframes bank'+index+'{'+path.map(k=>pct(k.p)+
      '{transform:rotate('+number(k.pitch)+'deg)}').join('')+'}');
    const hold=f.rest/f.total*.5;
    const turn=Math.min(.035,.19/period);
    style.push('@keyframes patrol'+index+'{'+frames.join('')+'}',
      '@keyframes orient'+index+'{0%,'+pct(.25-turn)+', '+pct(.75+turn)+',100%{transform:scaleX(1)}'+
      '24.98%{transform:scaleX(.66);animation-timing-function:step-end}'+
      '25%{transform:scaleX(-.66)}'+pct(.25+turn)+','+pct(.75-turn)+'{transform:scaleX(-1)}'+
      '74.98%{transform:scaleX(-.66);animation-timing-function:step-end}75%{transform:scaleX(.66)}}');
    if (hold) style.push('@keyframes rest'+index+'{0%,'+pct(.25+hold)+','+pct(.75+hold)+
      '{transform:translateY(0)}'+pct(.25-hold)+','+pct(.75-hold)+'{transform:translateY(-56px)}}');
    const stance=hold?'animation:rest'+index+' '+duration+' step-end '+delay+' infinite':'';
    const shadow=f.air?'':item.gait==='paddle'?
      '<ellipse rx="28" ry="2" fill="#403b70" opacity=".38"/>':
      '<ellipse rx="21" ry="3" fill="#43233a" opacity=".33"/>';
    const mid=f.air?0:-item.height*.46;
    const move=content=>`<g transform="translate(${number(f.cx)} ${number(f.cy)})">
      <g class="track" style="animation:patrol${index} ${linear}">${content}</g></g>`;
    const art=`
        <g class="orient" style="animation:orient${index} ${linear}">
          <g transform="scale(${number(size)})">${shadow}
            <svg x="-32" y="-${item.anchor}" width="64" height="56" viewBox="0 0 64 56" overflow="hidden" pointer-events="none">
              <g class="stance" style="${stance}">
                <g style="animation:stride ${number(cycle)}s steps(16,end) ${delay} infinite"><use xlink:href="#${key}"/></g>
              </g>
            </svg>
            <ellipse fill="transparent" cy="${mid}" rx="27" ry="${item.height*.46}"/>
          </g>
        </g>`;
    return {move,art:f.air?`<g class="track" style="animation:bank${index} ${linear}">${art}</g>`:art};
  }
  return {STYLE,svg};
});
