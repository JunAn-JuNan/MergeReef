# Working on MergeWild

Use a topic branch for every change, including small fixes and documentation. Commit and push each independently tested change promptly. Open a pull request to `main` and use GitHub's normal review and merge process. AI contributors must follow [AGENTS.md](AGENTS.md).

Run `npm test` and `npm run build` with Node.js 20+. Open `out/site/index.html` directly and check both desktop and phone layouts. The bundled authors are fictional.

## Your first animal

1. Pick a task in [open issues](https://github.com/JunAn-JuNan/MergeWild/issues) or suggest a species. Check the [existing IDs](docs/zh.md#物种编号) across land and water. The README stores portraits by ID, so the wetland otter (`otter`) and the proposed sea otter (`seaotter`) need different names.
2. Copy a nearby species file, change the filename and `id` together and draw your own sprite. Register the ID in its pool, then run `node scripts/catalog.js` to check the file format.
3. Run `npm run build` and open **Animals** in the maker. Search by ID and choose **Just one** to see your animal in motion. Try it against two backgrounds and include a preview with your PR. For a Chinese and English name, use `name.zh` and `name.en`.

第一次画动物可以从[开放任务](https://github.com/JunAn-JuNan/MergeWild/issues)开始。先查[物种编号](docs/zh.md#物种编号)，避免水下、湿地和陆地动物重名。构建后在「动物」里按编号搜索，点「只用一种」预览动作。欢迎附上一张预览图和复现步骤。

## Adding art

- **Aquatic animals** use one JSON file in `species/`. Start with an existing 20 × 14 grid, an eight-color palette and a unique lowercase ID. Use a dot for transparency. Give the animal one home in `REGIONAL` in `src/habitats.js`. A new joint mapping in `src/poses.js` is optional.
- **Wildlife** uses 64 × 56 frames facing right. Each PNG has two rows of 16 frames, one for travel and one for resting. The generator lives in `art/wildlife/`. Set the anchor, stride and pace in `NEWCOMERS` in `src/habitats.js`. Walkers should touch the same baseline in every stance. Check the smallest screen for foreground occlusion.
- **Sleep poses** use a transparent `art/sleep/<id>.png` for every species. Draw eight 64 × 56 frames facing right in a single row, with at least four distinct frames per 2.88-second loop. Keep paws at y=52 and the wetland waterline at y=43. Center perching and aquatic animals at (32, 28). Aquatic cells are three pixels wide. Run the matching Python generator in `art/sleep/` with Pillow, then `npm run build` and `python test/living.py`. Check the landing in the habitat and the loop in **Animals → Sleep poses**.
- **Demo draws** use `EXAMPLES` in `src/habitats.js`. Check the first page after adding residents. Keep the original collections intact so existing `pool=native` links stay reproducible.
- **Habitats** have two compositions, each split into background, middle, near and edge planes. Use `python art/paint.py lagoon` or `python art/landscapes.py wetland` to rebuild one scene with Pillow. The shipped files let everyone else run MergeWild without Python.

Preview an animal using its ID.

```sh
node scripts/export.js --from examples/tidepool.json --theme arctic --animals ice --out out/seal.svg
node scripts/export.js --from examples/tidepool.json --theme desert --animals fennec --out out/fox.svg
```

## Reviewing a change

1. Include a screenshot or a precise reproduction case. Check the reduced-motion frame, name on hover and linked vs. unlinked author behavior.
2. Keep external images, trackers, arbitrary SVG, tokens and personal snapshots out of the bundle. Only submit artwork that you can license under MIT.
3. Run `npm test`. If the checked-in demo art changes, rebuild with `node scripts/gallery.js` and review the diff. The owner maintains the real repository snapshot separately.
4. For browser checks install Pillow, Playwright and its Chromium build. Run `npm run build`, then `python test/browser.py`, `python test/landing.py` and `python test/image.py`.

中文交流也欢迎。改动物时请附上预览和复现命令。只提交原创或有权以 MIT 授权的素材，示例请使用仓库内的虚构数据。
