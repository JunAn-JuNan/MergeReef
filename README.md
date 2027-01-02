<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/brand/mergewild-dark.png">
    <img src="docs/brand/mergewild.png" alt="MergeWild" width="630">
  </picture>
</h1>

<p align="center">
  <strong>Turn GitHub contributors into pixel animals in your README.</strong><br>
  让贡献者住进仓库的像素世界。
</p>

<p align="center">
  <a href="https://junan-junan.github.io/MergeWild/"><strong>Make yours ↗</strong></a> &nbsp;·&nbsp;
  <a href="https://junan-junan.github.io/MergeWild/?demo=1&amp;theme=rainforest">Demo</a> &nbsp;·&nbsp;
  <a href="docs/zh.md">中文指南</a>
</p>

<div align="center">

<!-- mergereef:begin -->

[![MergeWild · JunAn-JuNan/MergeWild · @JunAn-JuNan Commit da8ea68 · @Enrilefty PR #5 #4](.mergereef/reef.svg)](https://junan-junan.github.io/MergeWild/?home=1)

[**Contributors · 贡献者**](https://junan-junan.github.io/MergeWild/?home=1)　·　[PR history · 合并记录](https://junan-junan.github.io/MergeWild/?home=1&mode=pulls)

[![@JunAn-JuNan](.mergereef/animals/fennec.svg "@JunAn-JuNan · Commit da8ea68")](https://github.com/JunAn-JuNan "@JunAn-JuNan · Commit da8ea68") [![@Enrilefty](.mergereef/animals/falcon.svg "@Enrilefty · PR #5 #4")](https://github.com/Enrilefty "@Enrilefty · PR #5 #4")

<!-- mergereef:end -->

<sub>Meet our <a href="https://junan-junan.github.io/MergeWild/?home=1&amp;author=JunAn-JuNan">fennec fox</a> and <a href="https://junan-junan.github.io/MergeWild/?home=1&amp;author=Enrilefty">falcon</a>. Open the scene to explore their work or a portrait to visit their GitHub profile.</sub>

</div>

## Quick start

MergeWild reads merged pull requests or commits from public repositories. You don’t need a token or write access.

1. **[Open the maker](https://junan-junan.github.io/MergeWild/)** and enter `owner/repo` or a GitHub URL. Each sampled author gets one animal.
2. **Pick a habitat.** Choose species in **Animals**. To pin one to a contributor, click the author count and select their name.
3. **Select Export README → Scene + authors.** Unzip the download. Place `mergewild/` beside your README. Copy the Markdown from `mergewild-snippet.md` into your README, then commit the README and folder.

For a single image, choose **Scene only** and save `reef.svg` beside your README. Embed it with one line of Markdown.

```md
![Our contributors in MergeWild](./reef.svg)
```

GitHub treats the whole scene as one image. The portraits below it link to individual profiles. Both exports are snapshots. Export again to pick up new contributions.

## Explore the habitats

**[122 species](docs/zh.md#物种编号) across 10 habitats.** Open a scene to meet the [fictional contributors](examples/tidepool.json) who live there.

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://junan-junan.github.io/MergeWild/?theme=rainforest"><img src="docs/gallery/rainforest.svg" alt="Rainforest demo"><br><strong>Rainforest · 雾瀑雨林</strong></a>
    </td>
    <td width="50%" align="center">
      <a href="https://junan-junan.github.io/MergeWild/?theme=savanna"><img src="docs/gallery/savanna.svg" alt="Savanna demo"><br><strong>Savanna · 金色草原</strong></a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="https://junan-junan.github.io/MergeWild/?theme=wetland"><img src="docs/gallery/wetland.svg" alt="Wetland demo"><br><strong>Wetland · 霞光湿地</strong></a>
    </td>
    <td width="50%" align="center">
      <a href="https://junan-junan.github.io/MergeWild/?theme=lagoon"><img src="docs/gallery/lagoon.svg" alt="Lagoon demo"><br><strong>Lagoon · 珊瑚浅湾</strong></a>
    </td>
  </tr>
</table>

<p align="center">
  <a href="https://junan-junan.github.io/MergeWild/?theme=desert">Desert</a> &nbsp; · &nbsp;
  <a href="https://junan-junan.github.io/MergeWild/?theme=arctic">Ice floes</a> &nbsp; · &nbsp;
  <a href="https://junan-junan.github.io/MergeWild/?theme=abyss">Abyss</a> &nbsp; · &nbsp;
  <a href="https://junan-junan.github.io/MergeWild/?theme=twilight">Shipwreck</a> &nbsp; · &nbsp;
  <a href="https://junan-junan.github.io/MergeWild/?theme=lotus">Lotus pond</a> &nbsp; · &nbsp;
  <a href="https://junan-junan.github.io/MergeWild/?theme=ruins">Sunken gate</a>
</p>

## Inside the habitat

- **Follow a contributor.** Hover or long-press an animal to see its author. Select a public profile in the roster and choose **Copy animal link** to share it.
- **Find a merge.** In the [PR viewer](https://junan-junan.github.io/MergeWild/?home=1&mode=pulls), search **PR collection** by author or number to open the original PR or save an illustrated postcard.
- **Compare forks.** Open **Fork worlds** in the [desert demo](https://junan-junan.github.io/MergeWild/?demo=1&theme=desert) to see which authors contributed commits unique to each branch.
- **Watch the weather.** A quiet week brings nightfall. Five active days can stir up a desert sandstorm. Photos capture the weather, while README images keep the original sky.
- **Catch a nap.** Watch a flying fox wrap itself in its wings in the [sleep gallery](docs/gallery/sleep.gif). Every species has a pose under **Animals → Sleep poses**.

<details>
<summary><strong>Controls and accessibility</strong></summary>

In **Animals**, search by name or ID. **Just one** gives everyone the same species. Try **New arrivals** on land or in wetlands, or **Specials** underwater.

Click the ground to call an animal or click underwater to feed a swimmer. Neighbors sometimes greet each other, play tag or rest together. When animals overlap in PR mode, the author with the highest PR number appears in front.

Use <kbd>Tab</kbd> to enter the habitat, <kbd>←</kbd> and <kbd>→</kbd> to move between animals, and <kbd>Enter</kbd> to open a profile or demo record. <kbd>Esc</kbd> returns from the record. With reduced motion enabled, the viewer starts paused and the SVG still shows author names.

</details>

<details>
<summary><strong>Data sources, limits and privacy</strong></summary>

- **Sources.** Auto checks recently updated closed PRs for merges with an author, then falls back to commits if none qualify. Choose `--mode pulls` or `--mode commits` to pick a source. Bots are excluded by default. Unlinked Git authors stay separate from GitHub accounts.
- **Sampling.** The default is one page of up to 100 records. Use `--pages 1` through `--pages 10`. The roster lists the whole sample. Sites with a [published archive](docs/PUBLISH.md) also offer **All PR authors** and exact lookup by `@login` or `#123`.
- **Exports.** A scene shows up to 6 authors on land or in wetlands and 15 underwater. The portrait row links up to 12 accounts. A shared public viewer can load newer data than the saved SVG.
- **Weather.** MergeWild counts UTC days with commits or merges over seven days. Live samples end today. Saved scenes use the newest record as their reference.
- **Forks.** MergeWild compares default branches against their common ancestor. Counts cover all exclusive commits. Author lists sample up to 250 per side.
- **Privacy.** The maker reads public data directly from GitHub without a token. It cannot write to your repository. Imported JSON stays in your browser. Check names and links before publishing.

</details>

## Run locally

Use **Node.js 20+** to build the maker and export the bundled example. No npm packages are required.

```sh
git clone https://github.com/JunAn-JuNan/MergeWild.git
cd MergeWild
npm run build
node scripts/export.js --from examples/tidepool.json --theme rainforest --out out/reef.svg
```

Open `out/site/index.html` to use the maker offline, or `out/reef.svg` to inspect your export.

<details>
<summary><strong>CLI recipes and reproducible assignments</strong></summary>

Replace `owner/repo` with a public repository. Save a sample with `--snapshot` and try different scenes offline using `--from`.

```sh
node scripts/export.js owner/repo --theme desert --animals fennec,camel --shuffle --out out/reef.svg
node scripts/export.js owner/repo --mode commits --theme wetland --animals capybara --snapshot out/authors.json --out out/wetland.svg
node scripts/export.js --from out/authors.json --theme rainforest --seed 143 --out out/jungle.svg
node scripts/export.js --config reef.config.json --out out/owner.svg
```

Use `--shuffle` for a new draw or `--seed` to repeat one. Save the [owner configuration](reef.config.json) to reuse your settings. For example, `"assign": { "octo": "fennec" }` gives one account a fennec fox. Use `"pool": "regional"` for the current lineup or provide a list of [species IDs](docs/zh.md#物种编号). Older configurations with `"pool": "native"` or no pool retain their original lineups.

</details>

## Project guides

| Goal | Guide |
| --- | --- |
| Host a viewer with your repository’s PR history | [Publish on GitHub Pages](docs/PUBLISH.md) |
| Thank contributors in release notes | [Generate release portraits](docs/releases.md) |
| Bring an animal to your desktop | [Optional Windows pet](extras/desktop-pet/README.md) |
| Choose species and pin authors | [Animal IDs](docs/zh.md#物种编号) · [Example configuration](reef.config.json) |

## Contributing

Choose an [open issue](https://github.com/JunAn-JuNan/MergeWild/issues) or [draw a pixel animal](CONTRIBUTING.md#your-first-animal). The [contribution guide](CONTRIBUTING.md) covers sprite dimensions, animation frames and browser checks. Run these checks before opening a pull request.

```sh
npm test
npm run build
node scripts/gallery.js --check
```

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" srcset="docs/brand/fox.svg">
    <img src="docs/brand/fox.png" alt="Sleeping fennec fox" width="164">
  </picture><br>
  <sub>MergeWild &nbsp; · &nbsp; <a href="art/">Original artwork</a> &nbsp; · &nbsp; <a href="LICENSE">MIT license</a></sub>
</p>
