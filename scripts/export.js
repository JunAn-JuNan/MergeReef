#!/usr/bin/env node
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const { parseArgs } = require('node:util');
const core = require('../src/core.js');
const github = require('../src/github.js');
const card = require('../src/card.js');
const catalog = require('./catalog.js');
const config = require('../src/config.js');
const habitats = require('../src/habitats.js');
const trails = require('../src/trails.js');

function atlases(theme) {
  const animals=theme ? (habitats.wild(theme)?habitats.LAND[theme]:[]) : Object.values(habitats.LAND).flat();
  return Object.fromEntries(animals.map(({id})=>{
    const bytes=fs.readFileSync(path.join(__dirname,'..','art','wildlife',id+'.png'));
    return [id,'data:image/png;base64,'+bytes.toString('base64')];
  }));
}

function background(theme = 'lagoon', small = false) {
  if (!card.THEMES.includes(theme)) throw new Error('Expected --theme ' + card.THEMES.join(', '));
  const name = theme + (small ? '-small' : '');
  return Object.fromEntries(card.PLANES.map(key => {
    const suffix = key === 'water' ? '' : '-' + key;
    const bytes = fs.readFileSync(path.join(__dirname, '..', 'art', name + suffix + '.png'));
    return [key,'data:image/png;base64,' + bytes.toString('base64')];
  }));
}

function render(data, options = {}) {
  return card.svg(data, catalog(), background(options.theme),
    {...options,atlases:atlases(options.theme||'lagoon')});
}

async function main() {
  const { values: opts, positionals } = parseArgs({
    allowPositionals: true,
    options: {
      from: { type: 'string' }, config: { type: 'string' }, mode: { type: 'string' },
      pool: { type: 'string' }, animals: { type: 'string' },
      seed: { type: 'string' }, shuffle: { type: 'boolean' },
      theme: { type: 'string' }, pages: { type: 'string' },
      out: { type: 'string', default: 'out/reef.svg' }, snapshot: { type: 'string' },
      bots: { type: 'boolean' }, help: { type: 'boolean', short: 'h' }
    }
  });
  if (opts.help || positionals.length + Number(Boolean(opts.from)) + Number(Boolean(opts.config)) !== 1) {
    console.log('node scripts/export.js OWNER/REPO | --from reef.json | --config reef.config.json\n' +
      '  [--mode auto|pulls|commits|forks|stars] [--theme ' + card.THEMES.join('|') + '] [--pages 1..10]\n' +
      '  [--pool regional|native|classic|all|polar|garden|deep|festival | --animals fennec,camel]\n' +
      '  [--seed 0..4294967295 | --shuffle]\n' +
      '  [--bots] [--out out/reef.svg] [--snapshot out/reef.json]');
    if (!opts.help) process.exitCode = 1;
    return;
  }
  const save = (target, text) => {
    fs.mkdirSync(path.dirname(target), { recursive: true });
    fs.writeFileSync(target, text, 'utf8');
  };
  if (!/\.svg$/i.test(opts.out) || (opts.snapshot && !/\.json$/i.test(opts.snapshot))) {
    throw new Error('Expected .svg output and .json snapshot paths.');
  }
  const preset = opts.config ? config.parse(JSON.parse(fs.readFileSync(opts.config, 'utf8')),catalog()) : {};
  const options = { ...preset,...opts };
  if(opts.theme && opts.theme!==preset.theme && !opts.pool) options.pool='regional';
  if(opts.theme && opts.theme!==preset.theme || opts.animals || opts.pool) options.assign={};
  if(opts.seed!==undefined && opts.shuffle) throw new Error('Choose --seed or --shuffle.');
  if(opts.seed!==undefined) options.seed=Number(opts.seed);
  if(opts.shuffle) {
    options.seed=1+Math.floor(Math.random()*0xffffffff);
    console.log('Repeat this draw with --seed',options.seed);
  }
  if (options.animals !== undefined) options.pool = options.animals.split(',').map(id => id.trim());
  habitats.check(options,habitats.pool(catalog(),options.theme,options.pool));
  const result = opts.from
    ? { data: core.parseFile(fs.readFileSync(opts.from, 'utf8')) }
    : await github.reef(options.repo ?? positionals[0], { mode: options.mode ?? 'auto',
      pages: Number(options.pages ?? 1), bots: options.bots });
  const { data } = result;
  const image = render(data, options);
  save(opts.out, image);
  if (opts.snapshot) save(opts.snapshot, JSON.stringify(data, null, 2) + '\n');
  if (result.fallback) console.log('No eligible PR authors in the sample. Showing commit authors.');
  console.log(data.repo, core.kind(data), data.stars ?? core.records(data).length,
    '· residents', Math.min(habitats.wild(options.theme) ? trails.LIMIT : card.MAX_FISH,
      core.school(data, options.bots).length), '·', opts.out);
  if (result.hasMore) console.log('Partial sample. Scanned', result.scanned, 'records.');
}

if (require.main === module) main().catch(err => {
  console.error('MergeWild:', err.message);
  process.exitCode = 1;
});
module.exports = { background, render, atlases };
