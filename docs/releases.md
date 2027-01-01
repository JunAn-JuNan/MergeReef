# Release portraits · 版本合照

A published GitHub Release supplies the tag and commit SHA. The photo job uses the repository’s `reef.config.json` theme, seed, pool and pinned species. It produces `mergewild-01.png`, additional numbered pages when needed, and `mergewild-notes.md`. Copy the Markdown into the release description after the PNG assets are uploaded. Existing notes are left intact.

发布时，每页最多安排 12 位贡献者。下载附件中的 `mergewild-notes.md` 就能取得图片引用。把它粘贴到该版本的 Release Notes 即可。合照不会自动覆盖发布说明。

## Who appears

- Each linked author of a non-merge commit in the release range appears once. The job skips bots, unlinked Git authors and merge commits. It does not infer logins from names, email addresses, commit messages, co-author trailers or reviews.
- The range ends at the published SHA. It excludes commits in the last published release whose tag is an ancestor of that SHA. Stable releases skip prereleases. A prerelease can follow either kind. Drafts and unrelated branches do not set the baseline.
- If there is no earlier reachable release, the job walks all commits reachable from the tag. Missing tags cannot establish an earlier boundary. With zero linked authors the image explicitly says so.
- The job reads paginated public author information via the GitHub API. The image contains only the repository, tag, credited logins, animals and counts.

正式版从上一个能追溯到的正式发布标签之后开始统计。预发布版也会参考之前的预发布标签。首次发布统计截至该版本的可达历史。只计 GitHub 已关联的普通提交作者，每个账号出现一次。机器人、合并提交、未关联的 Git 署名、仅参与评审或仅在提交说明中列为共同作者的账号不计入。

## Local preview

Install Node.js 20+, Python 3.10+ and Pillow 10.1+. Run `node scripts/release-photo.js --demo` from the repository root. It reads the fictional example and writes to `out/release-demo/`. No token or network connection is required. Real release files go to `out/release/`.
