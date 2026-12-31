'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const species = require('../src/species.js');
const items = require('../scripts/catalog.js')();

test('all species pass validation and round trip through the editor format', () => {
  assert.ok(items.length >= 12);
  for (const item of items) {
    assert.deepEqual(JSON.parse(species.stringify(item)), item);
    const size = species.runs(item).reduce((total, [, , width]) => total + width, 0);
    assert.equal(size, item.pixels.join('').replaceAll('.', '').length);
  }
});

test('reject invalid palettes, dangerous names, empty sprites and repeated IDs', () => {
  const fish = items[0];
  for (const bad of [{ id: '../no' }, { name: { en: '<bad>', zh: '鱼' } }, { colors: ['white'] },
    { pixels: [] }, { pixels: Array(14).fill('.'.repeat(20)) }, { artist: 'bad/name' }, { href: 'url' }]) {
    assert.throws(() => species.validate({ ...fish, ...bad }), { code: 'badSpecies' });
  }
  assert.throws(() => species.collection([fish, fish]), { detail: 'duplicate' });
});

test('selection survives sorting and is controlled by the repository preset', () => {
  const a = species.pick(items, 'Fin');
  assert.equal(species.pick([...items].reverse(), 'fin'), a);
  const override = items.map(i => i === a ? i : { ...i, artist: 'FIN' });
  assert.equal(species.pick(override, 'fin'), a);
  for (const f of items) {
    if (a !== f) assert.equal(species.pick(items.filter(x => x !== f), 'Fin'), a);
  }
});

test('original presets and native water pools cover every species, with explicit IDs for maintainers', () => {
  assert.ok(items.length >= 24);
  const ids = new Set();
  for (const name of Object.keys(species.POOLS)) {
    for (const item of species.pool(items, name)) ids.add(item.id);
  }
  assert.ok(ids.size >= 24);
  const habitats=require('../src/habitats.js');
  const extra=new Set();
  for (const [theme,name] of Object.entries(habitats.WATER)) {
    const native=habitats.pool(items,theme,'native');
    const additions=habitats.SPECIAL[theme]||[];
    assert.deepEqual(native.map(i=>i.id),[...species.POOLS[name],...additions]);
    for (const id of additions) {
      assert.ok(!extra.has(id) && !ids.has(id));
      extra.add(id);
    }
  }
  assert.equal(ids.size+extra.size,items.length);
  assert.equal(species.pool(items, 'all'), items);
  assert.equal(species.pick(species.pool(items, ['tux']), 'anyone').id, 'tux');
  for (const invalid of ['constructor', 'bogus', [], ['tux', 'tux'], ['missing']]) {
    assert.throws(() => species.pool(items, invalid), { code: 'badPool' });
  }
});
