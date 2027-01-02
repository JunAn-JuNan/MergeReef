#!/usr/bin/env node
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const base = path.resolve(__dirname,'..');
const read = file => fs.readFileSync(path.resolve(base,file),'utf8');
const card = require('../src/card.js');
const core = require('../src/core.js');
const config = require('../src/config.js');
const history = require('../src/history.js');
const catalog = require('./catalog.js');
const { background, atlases } = require('./export.js');
const { samples } = require('./public-samples.js');

// Keep the offline page within its size budget without changing multiline
// strings (including exported SVG). Keep newlines for stack traces and ASI.
function inlineScript(file) {
  const js=read(file+'.js');
  if (/`|\\\r?\n/.test(js)) return js;
  return js.replace(/^[ \t]+/gm,'');
}

function build(options = {}) {
  const animals = catalog();
  const owner = config.parse(JSON.parse(read('reef.config.json')),animals);
  const demo = core.parseFile(read('examples/tidepool.json'));
  const scenes = {};
  for(const theme of card.THEMES) {
    for (const small of [false,true]) scenes[theme+(small?'-small':'')] = background(theme,small);
  }
  const archive = options.archive ? JSON.parse(fs.readFileSync(options.archive,'utf8')) : null;
  if (archive && history.open(archive).repo !== owner.repo) throw new Error('Wrong repository archive.');
  const published=options.samples ? samples(JSON.parse(fs.readFileSync(options.samples,'utf8'))) : [];
  const naps = {};
  const sleep = path.join(base,'art/sleep');
  for (const file of fs.readdirSync(sleep).sort()) {
    if (/^[a-z]+\.png$/.test(file))
      naps[file.slice(0,-4)]='data:image/png;base64,'+fs.readFileSync(path.join(sleep,file)).toString('base64');
  }
  const assets = { animals,owner,scenes,demo,archive,published,atlases:atlases(),naps,license:read('LICENSE') };
  const mark = read('art/mark.svg').trim();
  const favicon = 'data:image/svg+xml;base64,'+Buffer.from(mark).toString('base64');
  const js = ['src/core','src/species','src/github','src/poses','src/history','src/gifts',
    'src/habitats','src/trails','src/atlas','src/weather','src/card','src/embeds','src/readme-zip','src/config',
    'src/motion','src/encounters','src/tank','web/icons','web/text','web/postcard','web/museum','web/climate','web/worlds','web/app'].map(inlineScript).join('\n;\n');
  const serialized = JSON.stringify(assets).replaceAll('<','\\u003c');
  const html = read('web/template.html')
    .replace('__ICON__',()=>favicon)
    .replace('__MARK__',()=>mark)
    .replace('/*__STYLE__*/',()=>read('web/reef.css'))
    .replace('/*__DATA__*/',()=> 'window.ReefAssets='+serialized+';')
    .replace('/*__JS__*/',()=>js);
  const dir = options.out || path.resolve(base,'out/site');
  fs.mkdirSync(dir,{recursive:true});
  fs.writeFileSync(path.join(dir,'index.html'),html);
  return Buffer.byteLength(html);
}

if(require.main===module) {
  const bytes = build({archive:process.argv[2],samples:process.argv[3]});
  console.log('Built out/site/index.html ·',bytes,'bytes');
}
module.exports = {build};
