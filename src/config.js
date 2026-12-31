/* Presets are data only. The owner of the destination repository chooses
 * what is published. An author, a PR title and URL parameters cannot edit it. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory(require('./core.js'),require('./habitats.js'));
  } else root.ReefConfig = factory(root.ReefCore,root.ReefHabitats);
})(globalThis, (core,habitats) => {
  'use strict';
  const MODES = ['auto','pulls','commits','stars','forks'];
  function parse(value,items) {
    const fail = field => { throw new core.ReefError('badConfig',field); };
    if (!value || typeof value!=='object' || Array.isArray(value)) fail('config');
    const config = { mode:'auto', theme:'lagoon', pool:'native', seed:0, assign:{}, bots:false, pages:1, ...value };
    const keys = ['repo','mode','theme','pool','labels','bots','pages','seed','assign'];
    for (const k of Object.keys(config)) if (!keys.includes(k)) fail(k);
    config.repo = core.slug(config.repo);
    if (!MODES.includes(config.mode)) fail('mode');
    if (!habitats.THEMES.includes(config.theme)) fail('theme');
    if (!Number.isInteger(config.pages) || config.pages<1 || config.pages>10) fail('pages');
    if (('labels' in config && typeof config.labels!=='boolean') || typeof config.bots!=='boolean') fail('flags');
    delete config.labels; // Legacy option. README names are always visible.
    habitats.check(config,habitats.pool(items,config.theme,config.pool));
    return config;
  }
  return { MODES,parse };
});
