/* Immutable addresses for merge mementos. PR numbers share a sequence with
 * issues, so only non-empty shelves are displayed and their IDs may have gaps. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./core.js'));
  else root.ReefHistory = factory(root.ReefCore);
})(globalThis, core => {
  'use strict';
  const SLOTS = 12;
  const VERSION = 'mergereef/history/1';
  const GIFTS = ['shell', 'pearl', 'coral', 'starfish', 'crystal', 'chest'];

  function place(number) {
    if (!Number.isSafeInteger(number) || number < 1) throw new core.ReefError('invalidPull');
    return { shelf: 1+Math.floor((number-1)/SLOTS), slot: (number-1)%SLOTS };
  }

  function gift(repo, number) {
    const n = core.seed(repo + '/pull/' + number) % 100;
    return GIFTS[n < 30 ? 0 : n < 52 ? 1 : n < 71 ? 2 : n < 87 ? 3 : n < 97 ? 4 : 5];
  }

  /** Keep no title, PR text, avatar or email. A deleted author still leaves a shell. */
  function pack(repo, nodes) {
    if (!Array.isArray(nodes)) throw new core.ReefError('invalidFile');
    const unique = new Map();
    for (const node of nodes) {
      const { number, mergedAt, author } = node ?? {};
      place(number);
      if (typeof mergedAt !== 'string' || !/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,3})?Z$/.test(mergedAt) ||
          !Number.isFinite(Date.parse(mergedAt))) throw new core.ReefError('invalidPull');
      const login = author?.login ?? null;
      if (login != null && (typeof login !== 'string' || !/^[A-Za-z0-9-]{1,39}(?:\[bot\])?$/.test(login))) {
        throw new core.ReefError('invalidPull');
      }
      const row = [number, Date.parse(mergedAt), login, Number(author?.__typename === 'Bot' || !!node.bot)];
      const prev = unique.get(number);
      if (prev && prev[1] !== row[1]) throw new core.ReefError('conflict', number);
      unique.set(number,row);
    }
    const rows = [...unique.values()].sort((a,b) => a[1]-b[1] || a[0]-b[0]);
    return { format:VERSION, repo:core.slug(repo), rows };
  }

  function fromSample(data) {
    return pack(data.repo, data.pulls.map(row => ({...row, author:{ login:row.author }})));
  }

  function open(archive) {
    if (archive?.format !== VERSION || !Array.isArray(archive.rows)) throw new core.ReefError('invalidFile');
    const repo = core.slug(archive.repo);
    const shelves = new Map(), index = new Map();
    const rows = [];
    let last = 0;
    for (const row of archive.rows) {
      if (!Array.isArray(row) || row.length !== 4) throw new core.ReefError('invalidFile');
      const [number, at, author, bot] = row;
      const {shelf,slot} = place(number);
      if (index.has(number) || !Number.isSafeInteger(at) || at < last || at >= 8640000000000000 ||
          (author !== null && (typeof author !== 'string' || !/^[A-Za-z0-9-]{1,39}(?:\[bot\])?$/.test(author))) ||
          ![0,1].includes(bot)) throw new core.ReefError('invalidFile');
      const item = { number, at, author, bot:Boolean(bot), gift:gift(repo,number), shelf, slot, order:rows.length+1 };
      last = at;
      if (!shelves.has(shelf)) shelves.set(shelf, []);
      shelves.get(shelf).push(item);
      index.set(number,item);
      rows.push(item);
    }
    return { repo, rows, shelves, find:n => index.get(n), page:n => shelves.get(n) || [] };
  }

  // Published PRs enrich a commit view only for a linked GitHub account in
  // this exact repo. Never turn a matching local Git display name into a PR.
  function withMerges(people,repo,archive) {
    if(!archive || repo.toLowerCase()!==archive.repo.toLowerCase())return people;
    const linked=new Map(people.filter(p=>core.profile(p)).map(p=>[p.author.toLowerCase(),p]));
    for(let i=archive.rows.length-1;i>=0;i--){
      const [number,at,login,bot]=archive.rows[i];
      const person=login&&!bot&&linked.get(login.toLowerCase());
      if(person)(person.merges??=[]).push({number,mergedAt:new Date(at).toISOString(),author:login});
    }
    return people;
  }

  function human(row) {
    return row[2] && !row[3] && !/\[bot\]$/i.test(row[2]);
  }

  function asSample(archive,pages=1,includeBots=true) {
    const recent=archive.rows.filter(r=>includeBots?r[2]:human(r)).slice(-pages*100);
    return core.snapshot(archive.repo,recent.map(([number,at,author,bot])=>({
      number,author,bot:!!bot,mergedAt:new Date(at).toISOString()
    })));
  }

  // Index only public human logins. Each list holds references to the original
  // chronological rows, so opening one resident does not clone the archive.
  function byAuthor(archive) {
    const authors=new Map();
    for(let i=archive.rows.length-1;i>=0;i--){
      const row=archive.rows[i], login=row[2];
      if(!human(row))continue;
      const key=login.toLowerCase();
      if(!authors.has(key))authors.set(key,{repo:archive.repo,author:login,rows:[]});
      authors.get(key).rows.push(row);
    }
    for(const who of authors.values())who.rows.reverse();
    return authors;
  }

  return { SLOTS, VERSION, GIFTS, place, gift, pack, open, fromSample, withMerges, asSample, byAuthor };
});
