/* The owner chooses an ecosystem, then an optional subset of its residents.
 * A numeric seed lets a lucky draw travel with the README and the live view. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory(require('./core.js'),require('./species.js'));
  } else root.ReefHabitats = factory(root.ReefCore,root.ReefSpecies);
})(globalThis, (core,species) => {
  'use strict';
  const WATER = { lagoon:'classic', twilight:'festival', abyss:'deep',
    lotus:'garden', arctic:'polar', ruins:'garden' };
  // Three signature animals per scene, also selectable on their own.
  const SPECIAL = {
    arctic:['narwhal','beluga','seaangel'],
    ruins:['oarfish','cuttlefish','seadragon'],
    lotus:['goldfish','tadpole','medaka'],
    abyss:['nautilus','vampire','barreleye'],
    twilight:['parrotfish','lobster','sailfish'],
    lagoon:['mandarin','idol','dolphin']
  };
  // Each aquatic species has one home in the new default draw. WATER
  // above still maps old "native" URLs and owner files to their original pools.
  const REGIONAL = {
    lagoon:['blueberry','tangerine','sunbeam','bubble'],
    arctic:['ice','tux','orion','mint'],
    abyss:['dumbo','midnight','orchid','ribbon'],
    lotus:['koi','mochi','silk','prawn'],
    twilight:['poppy','saw','luna','pearl'],
    ruins:['pistachio','pumpkin','ember','bamboo']
  };
  // Distance per animation cycle (sprite pixels), cycle seconds, visual scale,
  // vertical anchor and visual height. Wing beats and strides are independent.
  const animal = (id,zh,en,gait,stride,cycle,scale,anchor=52,height=46) =>
    ({ id,name:{zh,en},gait,stride,cycle,scale,anchor,height });
  const ORIGINAL = {
    desert: [
      animal('fennec','耳廓狐','Fennec fox','walk',20,.79,1,52,46),
      animal('camel','单峰驼','Dromedary','walk',24,1.23,1.19),
      animal('jerboa','跳鼠','Jerboa','hop',32,1.13,.74),
      animal('falcon','猎隼','Falcon','fly',30,.76,.90,28,46),
      animal('tortoise','沙漠陆龟','Desert tortoise','walk',16,1.65,.74,52,32),
      animal('oryx','阿拉伯剑羚','Arabian oryx','walk',24,.96,1.15,52,50),
      animal('scorpion','红岩蝎','Red rock scorpion','walk',12,.76,.72,52,38),
      animal('owl','穴鸮','Burrowing owl','fly',18,.88,.82,28,44)
    ],
    rainforest: [
      animal('jaguar','美洲豹','Jaguar','walk',20,.88,1.1,52,39),
      animal('treefrog','红眼树蛙','Red-eyed tree frog','hop',34,1.32,.66),
      animal('toucan','巨嘴鸟','Toucan','fly',26,.79,.91,28,45),
      animal('macaw','绯红金刚鹦鹉','Scarlet macaw','fly',29,.66,1,28,46),
      animal('morpho','蓝闪蝶','Blue morpho','flutter',14,.59,.64,28,44),
      animal('tapir','马来貘','Malayan tapir','walk',20,1.13,1.09,52,39),
      animal('chameleon','豹纹变色龙','Panther chameleon','walk',12,1.5,.86,52,33),
      animal('hummingbird','红喉蜂鸟','Ruby-throated hummingbird','flutter',10,.36,.71,28,44)
    ],
    savanna: [
      animal('giraffe','长颈鹿','Giraffe','walk',20,1.03,1.26,52,50),
      animal('elephant','非洲象','African elephant','walk',16,1.14,1.27,52,40),
      animal('lion','狮子','Lion','walk',20,.86,1,52,42),
      animal('zebra','斑马','Zebra','walk',24,.9,1.08,52,46),
      animal('roller','紫胸佛法僧','Lilac-breasted roller','fly',25,.62,.78,28,46),
      animal('rhino','白犀牛','White rhinoceros','walk',16,1.08,1.22,52,39),
      animal('ostrich','鸵鸟','Ostrich','walk',28,.76,1.1,52,50),
      animal('meerkat','狐獴','Meerkat','walk',16,.73,.85,52,48)
    ],
    wetland: [
      animal('capybara','水豚','Capybara','paddle',22,1.43,1.04,43,42),
      animal('otter','水獭','Otter','paddle',27,.93,.93,43,33),
      animal('mallard','绿头鸭','Mallard','paddle',22,1.12,.93,43,39),
      animal('egret','白鹭','Egret','fly',36,1.17,1.07,28,45),
      animal('dragonfly','红蜻蜓','Red dragonfly','flutter',11,.38,.59,28,45),
      animal('swan','疣鼻天鹅','Mute swan','paddle',24,1.64,1.16,43,41),
      animal('beaver','河狸','Beaver','paddle',21,1.15,1.04,43,32),
      animal('kingfisher','翠鸟','Common kingfisher','fly',24,.56,.81,28,46)
    ]
  };
  const NEWCOMERS = {
    desert:[
      animal('roadrunner','走鹃','Roadrunner','walk',26,0.66,1,52,45),
      animal('bighorn','大角羊','Desert bighorn','walk',20,1.05,1.1,52,46),
      animal('armadillo','九带犰狳','Nine-banded armadillo','walk',12,0.82,0.97,52,32),
      animal('tarantula','沙漠捕鸟蛛','Desert tarantula','walk',14,1.06,0.78,52,31),
      animal('coyote','郊狼','Coyote','walk',20,0.85,1.06,52,44),
      animal('sandcat','沙猫','Sand cat','walk',16,0.86,0.97,52,41),
      animal('thornydevil','棘蜥','Thorny devil','walk',12,1.15,0.88,52,33),
      animal('sidewinder','角响尾蛇','Sidewinder','walk',17,1.13,0.9,52,37),
      animal('jackrabbit','黑尾长耳兔','Black-tailed jackrabbit','hop',38,1.08,0.93,52,51),
      animal('hoopoe','戴胜','Hoopoe','fly',23,0.79,0.91,28,47),
      animal('hedgehog','沙漠刺猬','Desert hedgehog','walk',12,.85,.86,52,42),
      animal('scarab','圣甲虫','Scarab beetle','walk',22,1.14,.82,52,37)
    ],
    rainforest:[
      animal('okapi','霍加狓','Okapi','walk',20,1.03,1.1,52,50),
      animal('tiger','孟加拉虎','Bengal tiger','walk',20,0.91,1.1,52,40),
      animal('atlasmoth','皇蛾','Atlas moth','flutter',13,0.85,0.86,28,45),
      animal('lemur','环尾狐猴','Ring-tailed lemur','hop',31,1.29,0.9,52,49),
      animal('cassowary','鹤鸵','Southern cassowary','walk',24,0.98,1.1,52,49),
      animal('redpanda','小熊猫','Red panda','walk',16,0.88,1.03,52,40),
      animal('hornbill','犀鸟','Rhinoceros hornbill','fly',30,0.93,1.05,28,48),
      animal('leafcutter','切叶蚁','Leafcutter ant','walk',12,0.78,0.79,52,46),
      animal('anteater','大食蚁兽','Giant anteater','walk',16,1.32,1.13,52,36),
      animal('orangutan','红毛猩猩','Orangutan','walk',20,1.2,1.08,52,43),
      animal('squirrelmonkey','松鼠猴','Squirrel monkey','walk',20,.76,.96,52,46),
      animal('flyingfox','大狐蝠','Large flying fox','fly',25,.74,.94,28,45)
    ],
    savanna:[
      animal('hyena','斑鬣狗','Spotted hyena','walk',20,0.93,1.02,52,43),
      animal('wildebeest','角马','Blue wildebeest','walk',20,1.11,1.12,52,42),
      animal('porcupine','冠豪猪','Crested porcupine','walk',12,1.13,0.96,52,43),
      animal('guineafowl','珍珠鸡','Helmeted guineafowl','walk',16,0.74,0.88,52,44),
      animal('wilddog','非洲野犬','African wild dog','walk',20,0.8,1.03,52,43),
      animal('cheetah','猎豹','Cheetah','walk',24,0.66,1.03,52,39),
      animal('warthog','疣猪','Warthog','walk',16,0.94,0.97,52,38),
      animal('vulture','白背兀鹫','White-backed vulture','fly',30,1.26,1.08,28,48),
      animal('aardvark','土豚','Aardvark','walk',16,1.04,0.97,52,43),
      animal('kudu','大捻角羚','Greater kudu','walk',20,0.95,1.12,52,51),
      animal('secretarybird','蛇鹫','Secretarybird','walk',24,1.04,1.09,52,50),
      animal('pangolin','南非穿山甲','Ground pangolin','walk',16,1.13,.97,52,36)
    ],
    wetland:[
      animal('grebe','凤头䴙䴘','Great crested grebe','paddle',23,1.35,0.95,43,42),
      animal('ibis','美洲红鹮','Scarlet ibis','fly',30,0.92,1,28,46),
      animal('coot','白骨顶','Eurasian coot','paddle',22,0.88,0.85,43,37),
      animal('softshell','中华鳖','Chinese softshell turtle','paddle',18,1.29,0.93,43,30),
      animal('watersnake','水蛇','Water snake','paddle',24,1.15,0.87,43,35),
      animal('hippo','河马','Hippopotamus','paddle',19,1.69,1.19,43,37),
      animal('flamingo','大红鹳','Greater flamingo','fly',31,0.94,1.13,28,45),
      animal('platypus','鸭嘴兽','Platypus','paddle',24,0.92,1,43,31),
      animal('bullfrog','牛蛙','Bullfrog','paddle',18,1.22,0.85,43,34),
      animal('firefly','萤火虫','Firefly','flutter',12,0.63,0.63,28,42),
      animal('alligator','短吻鳄','Alligator','paddle',22,1.22,1.12,43,27),
      animal('pelican','白鹈鹕','Great white pelican','paddle',23,1.52,1.1,43,41)
    ]
  };
  const LAND=Object.fromEntries(Object.entries(ORIGINAL).map(([theme,animals])=>
    [theme,[...NEWCOMERS[theme],...animals]]));
  const THEMES = [...Object.keys(WATER),...Object.keys(LAND)];
  // Curated draws keep the fictional example varied. Real repositories
  // never depend on these seeds.
  const EXAMPLES = {
    arctic:7169,ruins:4012,lotus:3923,abyss:5026,twilight:11465,lagoon:1603,
    desert:51980,rainforest:38086,savanna:11332,wetland:27017
  };
  const wild = theme => Object.hasOwn(LAND,theme);
  const bad = id => { throw new core.ReefError('badPool',id); };

  function pool(fish,theme='lagoon',choice='regional') {
    if (!THEMES.includes(theme)) throw new core.ReefError('badConfig','theme');
    if (!wild(theme)) {
      if(choice==='regional')return species.pool(fish,[...SPECIAL[theme],...REGIONAL[theme]]);
      if(choice==='native')return species.pool(fish,[...species.POOLS[WATER[theme]],...SPECIAL[theme]]);
      return species.pool(fish,choice);
    }
    const local = LAND[theme];
    if (choice==='native') return ORIGINAL[theme];
    if (choice==='regional' || choice==='all') return local;
    if (!Array.isArray(choice) || !choice.length || choice.length>local.length ||
        new Set(choice).size!==choice.length) bad();
    return choice.map(id=>local.find(a=>a.id===id)||bad(id));
  }

  function check(options,available) {
    const {seed=0,assign={}}=options;
    const fail = field => { throw new core.ReefError('badConfig',field); };
    if (!Number.isSafeInteger(seed) || seed<0 || seed>0xffffffff) fail('seed');
    if (!assign || typeof assign!=='object' || Array.isArray(assign)) fail('assign');
    const names=new Set();
    for (const [login,id] of Object.entries(assign)) {
      if (!/^[a-z\d][a-z\d-]{0,38}$/i.test(login) || names.has(login.toLowerCase()) ||
          !available.some(item=>item.id===id)) fail('assign');
      names.add(login.toLowerCase());
    }
  }

  function pick(available,who,repo,options={}) {
    const {seed=0,assign={}}=options;
    if (!who.local && !who.star) {
      const match=Object.keys(assign).find(login=>login.toLowerCase()===who.author.toLowerCase());
      if (match) return available.find(item=>item.id===assign[match])||bad(assign[match]);
    }
    return species.pick(available,who.author,seed ? repo+'#'+seed : repo);
  }

  return { WATER, SPECIAL, LAND, NEWCOMERS, THEMES, EXAMPLES, wild, pool, check, pick };
});
