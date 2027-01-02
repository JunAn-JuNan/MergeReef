# MergeWild 中文指南

一位提交或合并 PR 作者对应一只像素动物。仓库主人选择场景和物种。README 动画和静止画面都显示姓名框，在线观赏页只在悬停、长按或用键盘选中时显示作者卡片。远处的剪影和草木属于背景。

## 三分钟把动物放进仓库

1. 打开[制作页](https://junan-junan.github.io/MergeWild/)，输入公开仓库的 GitHub 地址。已发布的首页展示项目自己的作者，点「体验示例」会切换到标明虚构的多人示例。加载后留意数据来源。
2. 点缩略图选择沙漠、雨林、草原、湿地或海底。「随机场景」会从其余四类中选一类。海底下可以切换浅湾、冰海、沉船、荷塘、晶洞和遗迹，离开再回来会记住上次选择。切回之前的场景会恢复本次编辑中的动物搭配、随机编号和固定分配。刷新页面前请导出配置。
3. 点 **动物**，用中文、英文或编号搜索，悬停预览动作。选 **只用一种** 再点一只就能统一形象。陆地和湿地可点 **✦ 新朋友** 选中新居民，水下点 **✦ 本场专属** 可选中三种代表动物。多选后点 **重新随机** 可获得新的搭配。想固定某个人，点作者人数打开 **居民名册**，再点姓名、**指定动物**。固定分配在该物种离开候选范围后解除。
4. 点 **导出 README**。有可关联的作者时，选 **场景和作者**，先在预览里悬停小动物核对姓名。下载并解压 ZIP，把 `mergewild/` 文件夹放在 README 旁边，粘贴生成的 Markdown，一起提交。压缩包里的 `mergewild-snippet.md` 也有这段文字，不会覆盖已有 README。

**场景和作者** 在大图下列出最多 12 位已关联账号的作者，悬停看编号，点击进入作者主页。读者可以在公开观赏页的名册中查阅当前样本里的所有作者。只需要一张图时选 **只要场景**，将 `reef.svg` 与对应的简短 Markdown 一起提交。两种导出都是当时的快照。仓库主人可以另外保存 `reef.config.json`，下次生成时复用。

[主仓展示](https://junan-junan.github.io/MergeWild/?home=1)使用仓库自己的真实记录。其他示例数据见 [tidepool.json](../examples/tidepool.json)。所有选择都仅影响本地预览，网页没有写仓库的权限。访客可以另开制作页，无法通过浏览器修改你已发布的 README。

## 观赏与查询

- GitHub 把 README 里的 SVG 作为整张图片显示，无法对图中每只动物分别响应悬停。两种导出的姓名框都会跟随动物移动。点开有观赏页链接的大图，悬停、长按或按 Tab 后用左右键查看作者、提交或 PR 编号。点击动物或按回车访问已关联的 GitHub 主页。直接下载并用兼容浏览器打开 SVG 也能逐只点击。
- [找到仓库主人的耳廓狐](https://junan-junan.github.io/MergeWild/?home=1&author=JunAn-JuNan)。提交视图的头像会保留直接提交的作者。若有同仓合并存档，也会列出 PR 作者。同一账号只出现一次，有可核对贡献的仓库主人排在最前。纯 PR 视图只展示已合并 PR 的提交者。
- 点作者人数打开 **居民名册**，选择已关联的公开作者，再点 **复制动物链接**。例如[找到猎隼](https://junan-junan.github.io/MergeWild/?home=1&mode=pulls&author=Enrilefty)。打开时会自动翻到对应页，短暂显示作者卡片。示例和本地导入不提供此操作。
- 发布了完整合并档案的仓库可以在名册中点 **全部 PR 作者**。按名字搜索，或输入完整的 `@账号`、`#编号` 精确查找。点头像在新标签页查看这个人的动物和合并记录，点 **返回近期记录** 回到原来的样本。超过取样上限时，会同时标明个人合并总数和当前展示条数。旧链接里的账号如果离开了近期样本，会在同一仓库的公开存档里查找。两个来源都没有时会给出提示。
- [本仓 PR 作者](https://junan-junan.github.io/MergeWild/?home=1&mode=pulls)和提交作者来自各自的发布快照。提交视图会从本仓已发布的合并档案中补充同一账号的相关 PR。常规 PR 视图从最近更新的已关闭 PR 中取样。
- 点一下沙地或草地，附近动物会走过来，再回到原来的路线。湿地会有涟漪，水下可以投喂。拍照保存当前帧，放大后按 Esc 返回。系统启用减少动态效果时默认暂停。
- 切换到 **PR**，打开画面下方的 **PR 收藏柜**，支持按编号或作者查找。输入 `#5` 或 `5` 可以定位 PR，输入 `Enrilefty` 或 `@Enrilefty` 会按合并时间列出这位作者的记录，忽略大小写。纯数字账号需要加 `@`。默认只搜当前样本，点 **查看发布存档** 可搜索已发布的全部合并记录。点击纪念物能查原始记录并保存纪念卡。PR 和 Issue 共用编号，柜中留空的位置不代表数据丢失。
- 观赏页和制作页都能翻页查看。陆地与湿地宽屏每页 6 人，窄屏或示例每页 5 人。水下宽屏每页 24 人，窄屏每页 12 人，默认水下示例每页 7 人。SVG 按最近记录展示陆地或湿地最多 6 人、水下最多 15 人。名册仍列出当前样本中所有符合条件的作者。完整合并档案需要在发布时单独生成。

### Fork 平行世界

点画面下方的 **平行世界**，选择一个公开 Fork，或从 Fork 选择它的直接上游。两边按默认分支比较，使用相同的动物分配。共同祖先是两个分支都包含的提交。两边各自列出独有提交的作者，复制过来的历史不会重复计数。点作者可查该侧样本里最近一条独有提交，点「查看差异」可看相对共同祖先的改动。

这个入口打开时才查询 GitHub。即使主场景是发布快照，对比也使用查询时的公开分支。Fork 列表每页最多 100 个，沿用数据设置的页数。两侧数字包含全部独有提交，作者列表和天气各取最多 250 条独有提交，沿用机器人设置。共同祖先也参与两侧画面和天气计算，每侧最多画四人。默认分支里没有独有提交时，不会给 Fork 创建者额外记一次贡献。

导入本地文件后入口隐藏。点「体验示例」可离线切换三种虚构情况，分别展示双方都有更改、完全同步、仅上游有更改。

### 生态天气

点画面下方的天气，可以查看七天的日期范围和记录数。PR 模式统计有合并的天数，Commit 模式统计有提交的天数，同一 UTC 日期只算一天。在线取样以加载当天为准，示例、导入和发布快照以最新记录为准。计算仅覆盖当前样本，沿用机器人筛选设置。没有可用记录时沿用原景。

0 天为静夜，1–2 天有晨雾，3–4 天放晴，5–7 天有阵雨。沙漠用风沙、冰海用飘雪、其他水下场景用涌流表现活跃的一周。点缩略图可临时预览，选择「跟随样本」恢复自动显示。拍照会保留天气，README 图片保留原景。

### 动物互动

在观赏页和制作页中，相邻动物偶尔会互相点头、追逐或一起休息。悬停、长按、投喂和召唤动物会优先响应。暂停时可以查看静止画面。切换到 **Commit**，点作者人数进入名册，选择作者后点提交旁的纪念物可保存该次提交的纪念卡。

动物可以从彼此身前穿过。画面有 PR 记录时，按每位作者在当前数据里的最大 PR 编号分层。编号越大表示在同一仓库里提交得越晚，重叠时显示在上面，点击也会优先选中它。用方向键仍能选中被挡住的动物。没有 PR 记录的场景沿用原来的景深。导出的 README 采用相同的 PR 层级，活动范围会收窄，以便读清姓名框。

在制作页打开 **动物 → 睡姿预览**，就能查看该场景候选动物的[八帧睡姿](gallery/sleep.gif)。切换预览不会改变已选动物。系统开启「减少动态效果」时，预览停在第一帧。

122 种动物各有自己的睡姿。大狐蝠倒挂在树枝上，用翅膀裹住身体。大红鹳落到浅水里单脚站立。宽吻海豚休息时仍会缓慢游动。保持场景播放，移开指针，动物会轮流打盹，两轮呼吸后回到原来的路线。悬停、召唤或投喂可以提前叫醒它。独立的 [Windows 桌宠](../extras/desktop-pet/README.md) 可以手动点「小睡」。导出的 README 保留原来的巡游动作。

## 本地命令

### 版本合照

在安装 Python 和 Pillow 10.1 以上版本后，运行 `node scripts/release-photo.js --demo` 即可用虚构作者预览合照。发布时按版本范围统计可关联的提交作者。详见[合照的统计范围和输出文件](releases.md)。

### 运行和导出

安装 Node.js 20 或更高版本，在源码目录运行 `npm run build`，双击 `out/site/index.html`。构建、运行、导出都不需要安装 npm 包。将下方的 `owner/repo` 换成公开仓库名。

```sh
node scripts/export.js owner/repo --theme savanna --shuffle --out out/reef.svg
node scripts/export.js owner/repo --mode commits --theme wetland --animals otter,capybara --seed 42 --snapshot out/data.json
node scripts/export.js --from out/data.json --theme desert --animals fennec --out out/fox.svg
node scripts/export.js --config reef.config.json --out out/owner.svg
```

`--shuffle` 每次抽取一个新编号并打印到终端。`--seed` 复用编号，保留相同仓库、作者和候选集合的分配结果。两者只选其一。`--animals` 以逗号分隔。命令行显式更换动物集合或切换场景时会清除原配置中的固定分配，避免物种错配。

```json
{
  "repo": "owner/repo",
  "mode": "auto",
  "theme": "savanna",
  "pool": ["giraffe", "zebra", "elephant"],
  "assign": { "octo": "giraffe" },
  "seed": 42,
  "pages": 1,
  "bots": false
}
```

## 物种编号

制作页和命令行默认使用「本地物种」`regional`。122 种动物各有一个默认栖息地。沙漠、雨林、草原和湿地各有 20 种，海底六个分区合计 42 种。搜索时可以输入中文名、英文名或物种编号。

点 **动物 → ✦ 新朋友** 可以选中下表中当前场景的 12 种动物。悬停在头像上可预览动作。

| 场景 | 新朋友 | 观察提示 |
| --- | --- | --- |
| 沙漠 | `roadrunner` 走鹃、`bighorn` 大角羊、`armadillo` 九带犰狳、`tarantula` 沙漠捕鸟蛛、`coyote` 郊狼、`sandcat` 沙猫、`thornydevil` 棘蜥、`sidewinder` 角响尾蛇、`jackrabbit` 黑尾长耳兔、`hoopoe` 戴胜、`hedgehog` 沙漠刺猬、`scarab` 圣甲虫 | 沙漠刺猬背着花，圣甲虫推着沙球走。 |
| 雨林 | `okapi` 霍加狓、`tiger` 孟加拉虎、`atlasmoth` 皇蛾、`lemur` 环尾狐猴、`cassowary` 鹤鸵、`redpanda` 小熊猫、`hornbill` 犀鸟、`leafcutter` 切叶蚁、`anteater` 大食蚁兽、`orangutan` 红毛猩猩、`squirrelmonkey` 松鼠猴、`flyingfox` 大狐蝠 | 松鼠猴停下会吃香蕉，切叶蚁扛着一整片叶子走。 |
| 草原 | `hyena` 斑鬣狗、`wildebeest` 角马、`porcupine` 冠豪猪、`guineafowl` 珍珠鸡、`wilddog` 非洲野犬、`cheetah` 猎豹、`warthog` 疣猪、`vulture` 白背兀鹫、`aardvark` 土豚、`kudu` 大捻角羚、`secretarybird` 蛇鹫、`pangolin` 南非穿山甲 | 冠豪猪竖起背刺，非洲野犬停下会吐舌头。 |
| 湿地 | `grebe` 凤头䴙䴘、`ibis` 美洲红鹮、`coot` 白骨顶、`softshell` 中华鳖、`watersnake` 水蛇、`hippo` 河马、`flamingo` 大红鹳、`platypus` 鸭嘴兽、`bullfrog` 牛蛙、`firefly` 萤火虫、`alligator` 短吻鳄、`pelican` 白鹈鹕 | 凤头䴙䴘背着幼鸟游，牛蛙会鼓起鸣囊。 |

以下是各场景原有的 8 种动物。选「原版组合」`native` 可单独使用它们。

| 场景参数 | 可选物种 |
| --- | --- |
| `desert` 落日沙漠 | `fennec` 耳廓狐、`camel` 单峰驼、`jerboa` 跳鼠、`falcon` 猎隼、`tortoise` 沙漠陆龟、`oryx` 阿拉伯剑羚、`scorpion` 红岩蝎、`owl` 穴鸮 |
| `rainforest` 雾瀑雨林 | `jaguar` 美洲豹、`treefrog` 红眼树蛙、`toucan` 巨嘴鸟、`macaw` 绯红金刚鹦鹉、`morpho` 蓝闪蝶、`tapir` 马来貘、`chameleon` 豹纹变色龙、`hummingbird` 红喉蜂鸟 |
| `savanna` 金色草原 | `giraffe` 长颈鹿、`elephant` 非洲象、`lion` 狮子、`zebra` 斑马、`roller` 紫胸佛法僧、`rhino` 白犀牛、`ostrich` 鸵鸟、`meerkat` 狐獴 |
| `wetland` 霞光湿地 | `capybara` 水豚、`otter` 水獭、`mallard` 绿头鸭、`egret` 白鹭、`dragonfly` 红蜻蜓、`swan` 疣鼻天鹅、`beaver` 河狸、`kingfisher` 翠鸟 |

水下每个场景的 7 种本地动物由下面两列组成。点「✦ 本场专属」可以只选最后一列。

| 水下场景 | 本地动物 | 本场专属 |
| --- | --- | --- |
| `lagoon` 珊瑚浅湾 | `blueberry`、`tangerine`、`sunbeam`、`bubble` | `mandarin` 五彩麒麟鱼、`idol` 角镰鱼、`dolphin` 宽吻海豚 |
| `arctic` 极光冰海 | `ice`、`tux`、`orion`、`mint` | `narwhal` 独角鲸、`beluga` 白鲸、`seaangel` 海天使 |
| `abyss` 深海晶洞 | `dumbo`、`midnight`、`orchid`、`ribbon` | `nautilus` 鹦鹉螺、`vampire` 吸血乌贼、`barreleye` 透明头鱼 |
| `twilight` 落日沉船 | `poppy`、`saw`、`luna`、`pearl` | `parrotfish` 青绿鹦嘴鱼、`lobster` 赤焰龙虾、`sailfish` 蓝旗鱼 |
| `lotus` 夏日荷塘 | `koi`、`mochi`、`silk`、`prawn` | `goldfish` 琉金金鱼、`tadpole` 小蝌蚪、`medaka` 金色青鳉 |
| `ruins` 水下遗迹 | `pistachio`、`pumpkin`、`ember`、`bamboo` | `oarfish` 皇带鱼、`cuttlefish` 法老乌贼、`seadragon` 叶海龙 |

旧链接中的 `pool=native` 和写有 `"pool": "native"` 或省略 `pool` 的配置文件仍沿用原版组合。水下的原版组合包含该场景原有的基础组合和 3 种专属动物。「全部」可跨水下场景选用。以下是基础组合里的 24 种动物，对应的像素图和中英文名称都在 [species](../species/) 目录。

| 类别 | 物种编号 |
| --- | --- |
| 游鱼 | `blueberry` 蓝莓倒吊、`bubble` 河豚、`koi` 丹顶锦鲤、`luna` 翻车鱼、`midnight` 星灯鱼、`poppy` 狮子鱼、`ribbon` 丝带鳗、`silk` 斗鱼、`sunbeam` 蝶鱼、`tangerine` 小丑鱼 |
| 鳐、鲨和海马 | `pearl` 珍珠鳐、`saw` 小鲨、`bamboo` 海马 |
| 海洋哺乳动物、海龟和企鹅 | `ice` 海豹、`mint` 小鲸、`orion` 虎鲸、`pistachio` 海龟、`tux` 企鹅 |
| 其他 | `dumbo` 小飞象章鱼、`ember` 余烬章鱼、`mochi` 六角龙、`orchid` 水母、`prawn` 樱花虾、`pumpkin` 寄居蟹 |

## 数据边界

默认 `auto` 从最近更新的已关闭 PR 中选取已合并且作者可识别的记录。样本里没有符合条件的作者时改用默认分支提交记录。可用 `pulls` 或 `commits` 明确指定。每类默认读一页，每页最多 100 条，`--pages` 可取 1 到 10。默认排除机器人，未关联账号的 Git 作者单列，不能仅凭名字判定两个身份属于同一人。旧版的 Fork 和 Star 命令行参数仍可读取旧数据，制作页聚焦作者。

SVG 是导出时的快照，更新后需重新生成。一般公开分享链接会在访问时读取 GitHub API，可能遇到限流，也可能比图片更新。本站部分仓库的观赏页使用标明日期的发布快照。提交标题、编号和作者名可能出现在导出的 JSON 中，分享前请先检查。导入本地 JSON 不会自动上传，但点击记录会打开对应的 GitHub 链接。不要在公开链接中填写私有仓库名或令牌。

完整合并档案与公开快照的更新方式见 [发布指南](PUBLISH.md)。
