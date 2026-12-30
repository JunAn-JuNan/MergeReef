# Publish a MergeWild habitat

The source branch contains code and preset artwork. Only the built HTML and a
`.nojekyll` marker are put on the publication branch. You can also open
`out/site/index.html` directly after `npm run build`.

1. Use a public repository. Set `repo` in `reef.config.json` to its canonical
   name, choose a theme and an animal pool, and push the reviewed source to
   `main`. A fork must update the owner config before publishing.
2. In a clean checkout, run `git fetch origin` and `npm test`. Use Node 20+
   and a signed-in GitHub CLI for the public merge history. Review the output
   for names and PR numbers before publishing.
3. Run these commands, replacing `owner/repo` with your project's name.

```sh
node scripts/archive.js owner/repo out/history.json
node scripts/pages.js out/history.json
git ls-tree gh-pages
git push origin gh-pages
```

4. In Settings → Pages, choose **Deploy from a branch** and publish the root of
   `gh-pages`. Use an otherwise unused Pages branch. Never force-push over an existing site.

Refresh the deployment by repeating steps 2–3. The archive only covers merged PRs
read at build time. The demo and imported JSON stay offline. Loading a live
repository in the browser uses GitHub's public REST API and displays a bounded
sample. A new deployment is independent of images previously committed to READMEs.

`scripts/pages.js` only prepares a local branch. It refuses to replace a branch
with an unexpected file list and never pushes or requests account permissions.

## Optional public snapshots

To make a published commit scene work offline or during GitHub API rate
limits, include a publication-time snapshot. The signed-in CLI checks that
each requested repository is public and belongs to the configured owner.
The sample contains at most 100 recent commits per repository, without
titles, email addresses or commit bodies. Review the sample before use.

```sh
node scripts/public-samples.js owner/repo
node scripts/build.js out/history.json out/public-samples.json
node scripts/pages.js out/history.json out/public-samples.json
```

Only pass output from the public sampler to these commands. Never include
private repository files in a Pages build.

## Refresh both the README and the viewer

For a fork hosting its own copy of MergeWild, retain the two
`<!-- mergereef:begin -->` and `<!-- mergereef:end -->` markers in the README.
Choose `auto`, `pulls` or `commits` in `reef.config.json`. Use one page for
commit snapshots. The generated viewer link uses the default GitHub Pages
URL of the configured project. Check the rest of your README for links to
the upstream project, especially if you use a custom domain.

Run this after accepting a contribution. Replace `owner/repo` in both commands.

```sh
node scripts/archive.js owner/repo out/own-history.json
node scripts/public-samples.js owner/repo
node scripts/readme.js
node scripts/readme.js --check
git diff -- README.md .mergereef
git status --short
```

Review new portraits in `.mergereef/animals/` as well as the diff. Commit the
README and its images, push the source branch, then prepare the site using
the **same** files. This keeps the pictured identities and hover credits in
sync. The snapshot predates its own publishing commit.

```sh
node scripts/pages.js out/own-history.json out/public-samples.json
git ls-tree gh-pages
git push origin gh-pages
```

For a regular project using the hosted maker, download a fresh README ZIP
and replace the previous snippet and images. No Pages branch is needed.
