'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const core = require('../src/core.js');
const { render, background } = require('../scripts/export.js');
const { MAX_FISH, THEMES } = require('../src/card.js');
const row = { number: 1, author: 'reef', title: '<script>danger</script>',
  mergedAt: '2026-12-01T12:00:00Z' };

test('SVG is deterministic and self-contained, with a reduced-motion fallback', () => {
  const data = core.snapshot('reef/lab', [row]);
  const svg = render(data);
  assert.equal(svg, render(data));
  assert.match(svg, /1 PR AUTHOR/);
  assert.match(svg, /@reef/);
  assert.match(svg, /prefers-reduced-motion/);
  assert.doesNotMatch(svg, /<script|<foreignObject|<image[^>]+href="http|danger|onload=/i);
  assert.match(svg,/href="https:\/\/github.com\/reef"/);
  assert.doesNotMatch(svg,/fill="#06162c"|>MERGEREEF</);
  assert.match(svg,/<title>@reef · PR #1<\/title>/);
  assert.match(svg,/<text class="nickname"[^>]*><tspan[^>]*>@reef<\/tspan><\/text>/);
  assert.doesNotMatch(svg,/\.nickname\{[^}]*opacity:0/);
  assert.doesNotMatch(render(data,{demo:true}), /href="https:/);
  assert.match(svg, /data:image\/png;base64,/);
  for (const t of THEMES) for (const size of [true, false]) {
    const layers = background(t, size);
    assert.deepEqual(Object.keys(layers), ['water','middle','near','edge']);
    assert.ok(Object.values(layers).every(layer => layer.length > 850));
    for (const [key,layer] of Object.entries(layers)) {
      const png = Buffer.from(layer.split(',')[1],'base64');
      assert.equal(png.readUInt32BE(16),size ? 240 : 480);
      assert.equal(png.readUInt32BE(20),size ? 228 : 204);
      if (key !== 'water') {
        // Transparent planes may be RGBA or losslessly indexed with alpha.
        assert.ok(png[25]===6 || (png[25]===3 && png.includes('PLTE') && png.includes('tRNS')));
      }
    }
  }
  assert.ok(svg.indexOf('class="middle"')<svg.indexOf('<use '));
  assert.ok(svg.indexOf('class="edge"')>svg.indexOf('<use '));
  assert.throws(() => background('../private'));
});

test('a crowded card reports its visible sample and caps SVG complexity', () => {
  const rows = Array.from({ length: 100 }, (_, i) => ({ ...row, author: 'eel-' + i, number: i+1 }));
  const image = render(core.snapshot('reef/lab', rows));
  assert.match(image, new RegExp(MAX_FISH + '/100 PR AUTHORS'));
  assert.equal((image.match(/<use /g) || []).length, MAX_FISH);
  assert.equal((image.match(/class="nickname"/g)||[]).length,MAX_FISH);
  assert.ok(image.length < 200000);
  const wild=render(core.snapshot('reef/lab', rows),{theme:'savanna',pool:['giraffe']});
  assert.match(wild,/6\/100 PR AUTHORS/);
  assert.equal((wild.match(/class="resident"/g)||[]).length,6);
  assert.equal((wild.match(/class="nickname"/g)||[]).length,6);
});

test('nameplates keep complete logins above the scenery in every habitat',()=>{
  const names=['a'.repeat(38)+'1','a'.repeat(38)+'2','robot[bot]','lake','tree','sky'];
  const data=core.snapshot('reef/lab',names.map((author,i)=>({...row,author,number:names.length-i})));
  for(const theme of THEMES) {
    const image=render(data,{theme,bots:true});
    const foreground=image.slice(image.indexOf('class="edge"'));
    const tags=[...foreground.matchAll(/<text class="nickname"[^>]*>(.*?)<\/text>/g)];
    assert.deepEqual(tags.map(m=>m[1].replace(/<[^>]+>/g,'')),names.map(n=>'@'+n));
    assert.equal(tags[0][1].match(/<tspan /g).length,2);
    assert.doesNotMatch(foreground,/PR #|Commit |<image|<use /);
    assert.doesNotMatch(image,/github\.com\/robot/);
  }
  assert.doesNotMatch(render(data),/robot/);
  assert.doesNotMatch(render(core.snapshot('reef/lab',[])),/class="nickname"/);
  const stars=render(core.starSnapshot('reef/lab',500));
  assert.match(stars,/>★ 1–/);
  assert.doesNotMatch(stars,/@★|https:\/\/github.com/);
});

test('local git names are not presented as GitHub users', () => {
  const svg = render(core.commitSnapshot('reef/lab', [{
    author: 'git-fish', local: true, sha: 'a'.repeat(40), committedAt: row.mergedAt
  }]));
  assert.match(svg, /1 COMMIT AUTHOR/);
  assert.match(svg, />git-fish<\/tspan>/);
  assert.doesNotMatch(svg, /@git-fish/);
  assert.doesNotMatch(svg,/href="https:/);
});

test('habitat cards reuse one embedded atlas per animal and keep links author-specific', () => {
  const data = core.snapshot('reef/lab', [
    row,{...row,author:'Jun',number:2},{...row,author:'May',number:3}
  ]);
  const options = {theme:'desert',pool:['fennec','camel'],seed:20,assign:{jun:'fennec',may:'camel'}};
  const svg = render(data,options);
  assert.equal(svg,render(data,options));
  assert.equal((svg.match(/data:image\/png;base64/g)||[]).length,6);
  assert.match(svg,/href="https:\/\/github.com\/Jun"[^>]*>[\s\S]*?href="#s-fennec"/);
  assert.equal((svg.match(/class="resident"/g)||[]).length,3);
  assert.ok(svg.includes('steps(16,end)') && svg.includes('@keyframes rest'));
  assert.doesNotMatch(svg,/class="bubble"|<script|<foreignObject|<image[^>]+href="http/i);
  assert.throws(()=>render(data,{...options,pool:['macaw']}));
  assert.throws(()=>render(data,{...options,assign:{jun:'egret'}}));
  for (const theme of THEMES) {
    const image=render(data,{theme,demo:true});
    assert.doesNotMatch(image,/href="https:/);
    assert.ok(image.length<220000);
  }
});
