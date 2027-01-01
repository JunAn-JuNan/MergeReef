// Optional developer importer. Run node tools/import-animals.cjs.
// Reads the original MergeWild artwork and rigs locally; the pet embeds the result.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const {execFileSync} = require('node:child_process');
const source = path.resolve(__dirname, '../../..');
const assets = path.resolve(__dirname, '../assets');
const habitat = require(path.join(source, 'src/habitats.js'));
const poses = require(path.join(source, 'src/poses.js'));
const catalog = require(path.join(source, 'scripts/catalog.js'))();
const swims = {dart: [18, .95], glide: [24, 1.36], pulse: [16, 1.76], scuttle: [13, 1.25]};

function rig(item) {
  const gait = poses.gait(item.id);
  const [stride, cycle] = swims[gait];
  // Lock each joint to a whole number of strokes per sheet loop. Preserve
  // the original pivots, phase offset, and asymmetry of every power stroke.
  const layers = poses.parts(item).map(([key, runs]) => {
    const period = key === 'body' ? 1 : Number(poses.style([key]).match(/animation:pose-\w+ ([.\d]+)s/)[1]);
    const beats = Math.max(1, Math.round(cycle / period));
    const frames = Array.from({length: 32}, (_, i) => {
      const rest = i >= 16;
      const phase = (i % 16) / 16;
      const p = poses.pose(key, period * phase * (rest ? 1 : beats));
      const effort = rest ? .48 : 1;
      return [p.x, p.y, p.angle * effort, 1 + (p.sx - 1) * effort, 1 + (p.sy - 1) * effort];
    });
    return {runs, frames};
  });
  return {gait, anchor: 28, stride, cycle, layers};
}

const records = [];
const aquatic = {};
const names = new Set();
const themes = [...Object.keys(habitat.LAND), ...Object.keys(habitat.WATER)];
const destination = path.join(assets, 'animals');
fs.mkdirSync(destination, {recursive: true});
for (const theme of themes) {
  for (const item of habitat.pool(catalog, theme, 'regional')) {
    const {id, name} = item;
    if (!/^[a-z][a-z0-9-]*$/.test(id) || names.has(id)) throw Error('Invalid or duplicate ID: ' + id);
    names.add(id);
    const motion = habitat.wild(theme) ? item : rig(item);
    if (motion.layers) {
      aquatic[id] = motion.layers;
    }
    const fields = [id, name.zh, name.en, theme, motion.gait, motion.anchor, motion.stride, motion.cycle];
    if (fields.some(value => !value || /[\t\r\n]/.test(value))) throw Error('Bad animal metadata: ' + id);
    records.push(fields.join('\t'));
  }
}
if (records.length !== 122 || Object.keys(aquatic).length !== 42) throw Error('Unexpected lineup');
execFileSync(process.env.PYTHON || 'python', [path.join(__dirname, 'render-animals.py'), destination, path.join(source, 'art/wildlife')], {
  input: JSON.stringify({names: [...names], aquatic}), windowsHide: true, stdio: ['pipe', 'inherit', 'inherit']
});
fs.writeFileSync(path.join(assets, 'animals.tsv'), records.join('\n') + '\n', 'utf8');
