```
### Changed
- Lantern now needs macOS 14 or later. Macs still on macOS 13 will have to stay on the current version.
- Pocket import has gone, because Pocket closed its export door. Lists you already imported stay right where they are, so there is nothing to do.

### New
- Highlight the passages worth keeping and export them as Markdown. The share menu also has a Save for Later button for everything else.

### Fixed
- Right-to-left articles were reading backwards, like a book held up to a mirror. They now start on the right side.
- The unread badge kept counting articles you had already archived. It now counts only what is actually unread.
```

Range: v2.3.0..HEAD, 9 commits, 0 merged PRs. Points to 3.0.0 (major, because the Pocket removal is marked breaking; you may choose lower).

Notes on the draft:
- The notes file caps releases at five bullets, so the highlights feature and the share-menu button share one bullet.
- The Read Later button is called "Save for Later" because that is the label in the app's share menu.
- Unread badge and RTL fixes avoid the word "bug", per the file's rules. Spelling follows the British rule (none needed here).
- Left out as invisible to users: CI caching, the ArticleStore refactor, reader snapshot tests. The iCloud reading-position sync was reverted, so it is not listed.

Nothing was written, committed or pushed. Next: `bump` or `ship`.
