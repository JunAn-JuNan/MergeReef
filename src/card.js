/* Self-contained SVG for GitHub's image sandbox: no scripts, fonts or network. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory(require('./core.js'), require('./species.js'), require('./poses.js'),
      require('./history.js'), require('./gifts.js'), require('./habitats.js'), require('./trails.js'), require('./atlas.js'), require('./weather.js'));
  } else root.ReefCard = factory(root.ReefCore, root.ReefSpecies, root.ReefPoses,root.ReefHistory,root.ReefGifts,
    root.ReefHabitats,root.ReefTrails,root.ReefAtlas,root.ReefWeather);
})(globalThis, (core, species, poses, history, gifts, habitats, trails, atlas,weather) => {
  'use strict';
  const THEMES = habitats.THEMES;
  const PLANES = ['water','middle','near','edge'];
  const MAX_FISH = 15;

  function esc(value) {
    return String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;')
      .replaceAll('>', '&gt;').replaceAll('"', '&quot;').replaceAll("'", '&apos;');
  }

  function pathsFor(runs) {
    const paths = new Map();
    for (const [x, y, w, ink] of runs) {
      paths.set(ink, (paths.get(ink) || '') + 'M' + x + ' ' + y + 'h' + w + 'v1h-' + w + 'Z');
    }
    return [...paths].map(([ink, path]) => '<path fill="' + ink + '" d="' + path + '"/>').join('');
  }

  function sprite(item) {
    return pathsFor(species.runs(species.validate(item)));
  }

  function swimmer(item,used) {
    return poses.layers(item).map(([part,runs]) => {
      used.add(part);
      return '<g class="part-' + part + '">' + pathsFor(runs) + '</g>';
    }).join('');
  }

  // GitHub embeds the SVG as a single image. Keep names in the picture and
  // reserve the longer credit for standalone SVGs and the linked portraits.
  function nameTag(person, columns, size) {
    const {name,detail}=core.credit(person);
    // Allow for two moving neighbours, the border and inner padding. Wrap
    // long logins without dropping a suffix that distinguishes two authors.
    const space=Math.floor(960/columns)-24;
    const limit=Math.min(290,space-18);
    const split=name.length*9>limit ? Math.ceil(name.length/2) : name.length;
    const lines=[name.slice(0,split),name.slice(split)].filter(Boolean);
    const font=Math.min(size,Math.max(10,Math.floor(limit/(.6*split))));
    const unit=Math.min(font*.6,limit/split);
    const half=Math.ceil(split*unit/2)+9;
    const h=lines.length*(font+2)+8;
    const text=lines.map((line,i)=>{
      const y=4+Math.round(font*.84)+i*(font+2);
      return `<tspan x="0" y="${y}" textLength="${Math.round(line.length*unit)}" lengthAdjust="spacingAndGlyphs">${esc(line)}</tspan>`;
    }).join('');
    const plate=`<path class="paper" d="M${4-half} 0H${half-4}v2h2v2h2V${h-4}h-2v2h-2v2H6v2H4v2H2v2h-4v-2h-2v-2h-2v-2H${4-half}v-2h-2v-2h-2V4h2V2h2Z"/>`;
    // Scale from the pointer tip on small embeds. Budget the largest size
    // for both patrols, so resizing never detaches a name from its animal.
    const boost=size===21?1.4:size===18?1.24:1.14;
    const fits=Math.floor(100*space/(half*2))/100;
    const zoom=lines.length===1?Math.min(boost,fits):1;
    const label=plate+`<text class="nickname" text-anchor="middle" font-size="${font}">${text}</text>`;
    return {half:Math.ceil(half*zoom),height:Math.ceil((h+6)*zoom),credit:esc(name+(detail?' · '+detail:'')),
      svg:`<g class="badge" style="--zoom:${zoom}"><g transform="translate(0 -${h+6})">${label}</g></g>`};
  }

  function resident(person, demo, slot, i, drawing, style, labels) {
    const url=core.profile(person,demo);
    const {badge,head}=slot;
    const tag=url?'a':'g';
    const href=url?' href="'+url+'" target="_blank" rel="noopener noreferrer"':'';
    // Reuse the very same movement in the last paint layer. Leaves and coral
    // can cover a tail without hiding the name. Pause both tracks together.
    style.push(`#r${i}:is(:hover,:focus)~#n${i}{--play:paused;--paper:#bcffdf}`);
    const label=`<g transform="translate(0 ${-head})">${badge.svg}</g>`;
    labels.push(`<g id="n${i}" aria-hidden="true" pointer-events="none">${drawing.move(label)}</g>`);
    return `<${tag} id="r${i}" class="resident" aria-label="${badge.credit}"${href}><title>${badge.credit}</title>${drawing.move(drawing.art)}</${tag}>`;
  }

  // GitHub treats the large scene as a single image. A separate, transparent
  // portrait lets Markdown expose one native hover target per contributor.
  function portrait(item,atlases) {
    let animation,art;
    if(item.gait) {
      const file=atlases?.[item.id];
      if(!/^data:image\/png;base64,[a-zA-Z0-9+/]+=*$/.test(file))throw new core.ReefError('badSpecies');
      animation=atlas.STYLE+'.frames{animation:stride '+item.cycle+'s steps(16,end) infinite}';
      const row=item.anchor===28 ? 0 : 56;
      art='<image width="1024" height="112" y="-'+row+'" class="sheet frames" xlink:href="'+file+'"/>';
    } else {
      const used=new Set();
      art='<g transform="translate(2 7) scale(3)" shape-rendering="crispEdges">'+swimmer(item,used)+'</g>';
      animation=poses.style(used);
    }
    return '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '+
      'width="80" height="70" viewBox="0 0 64 56" overflow="hidden"><title>'+esc(item.name.en)+'</title>'+
      '<style>'+animation+'@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>'+art+'</svg>\n';
  }

  // Readable labels require extra headroom in the exported picture. Leave
  // the interactive Canvas free to use the full patrol and flight paths.
  function wildlife(slots) {
    let ceiling=400;
    for(const air of [false,true]) {
      const row=slots.filter(f=>f.air===air);
      if(!row.length)continue;
      const count=row.length;
      for(const f of row)f.badge=nameTag(f.person,count,slots.length<=2?21:18);
      const step=count===1 ? 960 : Math.max(row[1].cx-row[0].cx,
        ...row.map(f=>f.badge.half*2+24));
      for(const [i,f] of row.entries()) {
        f.cx=480+(i-(count-1)/2)*step;
        f.dx=Math.min(f.dx,step/2-f.badge.half-6);
        const top=air?26:Math.min(f.item.anchor,f.item.height+2);
        f.head=Math.ceil(top*f.size)+4;
        const above=f.head+f.badge.height;
        if(!air) {
          ceiling=Math.min(ceiling,f.cy-f.dy-above-4);
        } else {
          const minY=above+9;
          const maxY=Math.max(minY+12,ceiling-23*f.size);
          f.dy=Math.min(f.dy,(maxY-minY)/2);
          f.cy=Math.max(minY+f.dy,Math.min(f.cy,maxY-f.dy));
        }
      }
    }
    return slots;
  }

  function positions(shown) {
    const n=shown.length;
    if (!n) return [];
    const rows = n < 3 ? 1 : n <= 8 ? 2 : 3;
    const scale = n===1 ? 7.2 : n===2 ? 5.8 : n<=4 ? 4.6 : n<=8 ? 3.8 : 3.3;
    const head=Math.ceil(7*scale)+8;
    const slots = [];
    let left = n;
    for (let row = 0; row < rows; row++) {
      const count = Math.ceil(left / (rows - row));
      const badges=shown.slice(n-left,n-left+count).map(p=>nameTag(p,count,n<=2?21:n<=8?18:16));
      const step=Math.max(820/count,...badges.map(b=>b.half*2+24));
      const reach=[0,327,133,83,60,42][count];
      // Allow for the four-pixel bob and the largest vertical pulse, even
      // with two-line names at the surface. Keep the seabed for PR keepsakes.
      const dive=n===1 ? 58 : n<=4 ? 22 : n<=8 ? 12 : 6;
      const surface=head+Math.max(...badges.map(b=>b.height))+Math.ceil(dive*1.15)+14;
      const y=Math.max(surface,rows===1 ? 191 : rows===2 ? 125+row*142 : 90+row*109);
      for (let col = 0; col < count; col++) {
        const badge=badges[col];
        const x=Math.round(480+(col-(count-1)/2)*step);
        const travel=Math.floor(Math.min(reach,step/2-badge.half-6));
        slots.push({x,y,travel,dive,scale,head,badge});
      }
      left -= count;
    }
    return slots;
  }

  function keepsakes(data, bots) {
    if (!data.pulls) return '';
    const recent=data.pulls.filter(row=>bots || !row.bot).slice(0,6).reverse();
    return recent.map((row,i)=>{
      const key=history.gift(data.repo,row.number);
      const x=480+(i-(recent.length-1)/2)*45;
      const y=350+Math.round(7*Math.sin(i*1.7));
      return `<g transform="translate(${x} ${y})"><title>PR #${row.number}</title>
        <ellipse cx="0" cy="17" rx="18" ry="4" fill="#091739" opacity=".74"/>
        <g class="bob" style="animation-delay:${-i*.53}s">
          <g transform="scale(2.5) translate(-6 -6)" shape-rendering="crispEdges">${gifts.svg(key)}</g>
          <path class="glint" fill="#feffcd" d="M12 -23h2v4h3v2h-3v4h-2v-4h-3v-2h3Z"/>
        </g></g>`;
    }).join('');
  }

  function svg(data, items, background, options = {}) {
    if (!PLANES.every(key => /^data:image\/png;base64,[a-zA-Z0-9+/]+=*$/.test(background?.[key]))) {
      throw new core.ReefError('invalidBackground');
    }
    const plane = (key, pad = 0) => `<image class="${key}" width="${960+2*pad}" x="${-pad}" height="408" preserveAspectRatio="none" style="image-rendering:pixelated" xlink:href="${background[key]}"/>`;
    const people = core.school(data, options.bots);
    if(data.commits && options.archive)history.withMerges(people,data.repo,options.archive);
    const available = habitats.pool(items,options.theme,options.pool);
    habitats.check(options,available);
    const wild = habitats.wild(options.theme);
    const shown = people.slice(0, wild ? trails.LIMIT : MAX_FISH);
    const slots = wild ? wildlife(trails.layout(shown,available,data.repo,options,960,408)) : positions(shown);
    const type = { commits: 'COMMIT AUTHOR', pulls: 'PR AUTHOR', forks: 'FORK OWNER', stars: 'STAR' }[core.kind(data)];
    const count = data.stars ?? people.length;
    const demo=options.demo || data.demo===true;
    const caption = (demo ? 'DEMO  ·  ' : '') + (shown.length < people.length
      ? shown.length + '/' + count : count) + ' ' + type + (count === 1 ? '' : 'S');
    const title = data.repo + ' · ' + caption + ' · MergeWild';
    const style = [
      '.nickname{font-family:ui-monospace,Consolas,monospace;font-weight:bold;fill:#16394a}',
      '.paper{fill:#fff9e4;fill:var(--paper,#fff9e4);stroke:#214654;stroke-width:2;stroke-linejoin:round}',
      '@media(max-width:560px){.badge{transform:scale(var(--zoom))}}',
      '.resident:is(:hover,:focus){--play:paused}',
      '.track,.flip{animation-play-state:var(--play,running)!important}',
      '.edge,.near,.bubble,.glint{pointer-events:none}',
      wild ? atlas.STYLE : '',
      '.bob{animation:bob 4s ease-in-out infinite}',
      '.flip{animation:turn linear infinite}',
      '.bubble{animation:rise 8s linear infinite}',
      '.glint{animation:twinkle 2.4s ease-in-out infinite}',
      '.middle{animation:swell 12s ease-in-out infinite alternate}',
      '.near{animation:swell 8s ease-in-out infinite alternate-reverse}',
      '.edge{animation:surge 6s ease-in-out infinite alternate}',
      '@keyframes swell{0%{transform:translateX(-3px)}100%{transform:translateX(3px)}}',
      '@keyframes surge{0%{transform:translateX(-7px)}100%{transform:translateX(7px)}}',
      '@keyframes turn{0%,23%,77%,100%{transform:scaleX(1)}24.5%{transform:scaleX(.65);animation-timing-function:step-end}25%,74.5%{transform:scaleX(-.65);animation-timing-function:step-end}27%,73%{transform:scaleX(-1)}75%{transform:scaleX(.65)}}',
      '@keyframes bob{0%,100%{transform:translateY(-4px)}50%{transform:translateY(5px)}}',
      '@keyframes pulse{0%,100%{transform:translateY(5px) rotate(1deg)}32%{transform:translateY(-8px) rotate(-4deg)}65%{transform:translateY(-6px) rotate(3deg)}}',
      '@keyframes glide{0%,100%{transform:rotate(4deg)}50%{transform:rotate(-5deg)}}',
      '@keyframes dart{0%,100%{transform:rotate(-2deg)}22%{transform:rotate(3deg) translateX(5px)}58%{transform:rotate(-4deg) translateY(-2px)}}',
      '@keyframes scuttle{0%,100%{transform:translate(2px,-4px) rotate(4deg)}24%{transform:translate(-6px,4px) rotate(-5deg)}65%{transform:translate(0,1px)}}',
      '@keyframes rise{0%{opacity:0;transform:translate(0,35px)}15%,75%{opacity:.7}100%{opacity:0;transform:translate(9px,-185px)}}',
      '@keyframes twinkle{0%,100%{opacity:.08}50%{opacity:1}}',
      '@media(prefers-reduced-motion:reduce){*{animation:none!important}}'
    ];
    const defs = new Map(), used=new Set(), labels=[];
    const fish = shown.map((person, i) => {
      const slot=slots[i];
      if (wild) {
        return resident(person,demo,slot,i,atlas.svg(slot,i,options.atlases,defs,style),style,labels);
      }
      const { x, y, travel, scale, dive } = slot;
      const solo = shown.length === 1;
      const item = habitats.pick(available, person, data.repo,options);
      if (!defs.has(item.id)) defs.set(item.id, '<g id="s-' + item.id + '">' + swimmer(item,used) + '</g>');
      const gait = poses.gait(item.id);
      const cycle = {dart:1.8,glide:3.5,pulse:1.87,scuttle:2.4}[gait];
      const duration = Math.round(7+travel/28) + (person.seed % 5) + Number(gait==='pulse')*2;
      const delay = solo ? 0 : -Math.round((person.seed % 91) / 100 * duration*100)/100;
      const turns = [[0,0,0,1],[6,.20,-.2,1],[9,.46,-.46,1],[17,.82,.1,.94],[22,.97,.84,.87],
        [25,1,1,.84],[30,.926,.5,.82],[37,.63,-.1,.82],[49,.07,-.42,.85],
        [60,-.49,.31,.94],[70,-.94,.97,1],[75,-1,.7,1.02],[80,-.95,.08,1.03],
        [88,-.64,-.43,1.01],[94,-.29,-.28,1],[100,0,0,1]];
      if(i===0)style.push('@keyframes depth{'+turns.map(([p,,,s])=>p+'%{transform:scale('+s+')}').join('')+'}');
      const timeline = turns.map(([p,dx,dy]) => {
        const a=p*Math.PI/50;
        if(gait==='glide') {
          dx=Math.sin(a);dy=.88*Math.sin(2*a-.42);
        } else if (gait==='pulse') {
          dx*=.77;dy=.88*dy+.27*Math.sin(4*a);
        } else if(gait==='scuttle'){
          dx*=.86;dy=.48*dy+.23*Math.cos(6*a);
        } else {
          // The pauses either side of a quick dash make a larger shoal less mechanical.
          if (p===37) dx=.77;
          if (p===49) dx=-.14;
          if (p===60) dx=-.39;
        }
        return p+'%{transform:translate('+Math.round(dx*travel)+'px,'+
          Math.round(dy*dive)+'px)}';
      }).join('');
      style.push('@keyframes swim'+i+'{'+timeline+'}');
      const timing=`${duration}s linear ${delay}s infinite`;
      const move=content=>`<g transform="translate(${x} ${y})">
        <g class="track" style="animation:swim${i} ${timing}">
          <g class="bob track" style="animation-delay:-${i % 4}s">${content}</g>
        </g>
      </g>`;
      const art=`<g class="track" style="animation:depth ${timing}">
            <g class="flip" style="animation-duration:${duration}s;animation-delay:${delay}s"><g style="animation:${gait} ${cycle}s ease-in-out ${-i*.33}s infinite">
              <use xlink:href="#s-${item.id}" transform="scale(${scale}) translate(-10 -7)" shape-rendering="crispEdges"/>
            </g></g>
          </g>`;
      return resident(person,demo,slot,i,{move,art},style,labels);
    });
    if(!wild)style.push(poses.style(used));
    const bubbles = Array.from({ length: wild?0:21 }, (_, i) => {
      const x = 43 + (i * 239) % 865;
      const y = 207 + (i * 53) % 141;
      return `<g transform="translate(${x} ${y})"><circle class="bubble" style="animation-delay:-${(i * 3.73 % 8).toFixed(2)}s;animation-duration:${7+i%5}s" r="${2+i%4}" fill="none" opacity=".45" stroke="#b1ffff" stroke-width="1.5"/></g>`;
    });
    // Lower or solo swimmers can cross the dense coral at the sides.
    const near=i=>wild?slots[i].layer===1:shown.length===1 || slots[i].y>=220 || i%3===1;
    const order=core.paintOrder(shown);
    const weatherLayer=weather.svg(options.theme || 'lagoon',style);
    return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 960 408" width="960" height="408" role="img" aria-labelledby="title desc">
<title id="title">${esc(title)}</title>
<desc id="desc">${esc(shown.map(p => p.author).join(', ') || 'No authors in this sample')}</desc>
<defs><style>${style.join('\n')}</style><clipPath id="glass"><rect width="960" height="408" rx="18"/></clipPath>${[...defs.values()].join('')}</defs>
<g clip-path="url(#glass)">
<rect width="960" height="408" fill="#075088"/>
${plane('water')}
${plane('middle', 4)}
${weatherLayer}
${bubbles.join('\n')}
${order?'':fish.filter((_,i)=>!near(i)).join('\n')}
${plane('near', 5)}
${wild?'':keepsakes(data,options.bots)}
${(order?order.map(i=>fish[i]):fish.filter((_,i)=>near(i))).join('\n')}
${plane('edge', 8)}
${wild?'':'<path class="glint" fill="#fffcb3" d="M736 304h3v6h5v3h-5v6h-3v-6h-5v-3h5z"/>'}
${labels.join('\n')}
</g></svg>\n`;
  }

  return { svg, sprite, portrait, THEMES, PLANES, MAX_FISH };
});
