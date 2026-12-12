Here is the draft for the next release. I haven't changed anything in the repo.

**Suggested version: v3.0.0.** Removing the Pocket import is a breaking change (`feat!`), and the deployment target is now macOS 14, so a major bump fits. If you would rather not call it a major, v2.4.0 is the alternative.

```markdown
## v3.0.0

### New
- Highlight passages as you read, then export your highlights as Markdown.
- The share menu now has a Read Later button.

### Changed
- Lantern now requires macOS 14 or later. Pocket import is gone, because Pocket shut down its export API; lists you have already imported stay put.

### Fixed
- Right-to-left articles no longer render backwards.
- The unread badge no longer counts archived articles.
```

That is five bullets, which is the limit in the authoring rules at the top of `RELEASE_NOTES.md`. I used British spelling and avoided the word "bug", as those rules require.

What I left out, and why:
- **iCloud reading-position sync (#94):** it was added and then reverted before release, because it duplicated articles on the second Mac. Nothing ships, so it isn't mentioned.
- **ArticleStore split, snapshot tests and the SwiftPM cache in CI:** internal changes that users won't notice.

I merged the Pocket removal and the macOS 14 requirement into one bullet to stay within five. The two changes are separate, so tell me if you would rather give each its own bullet and drop something else.

I read "macOS 14" from `MACOSX_DEPLOYMENT_TARGET = 14.0` in the project file. The commit message only says "deployment target 14.0".

The earlier entries in the file have a playful tone. I kept this draft plainer, and I can match the old tone if you like.

I have not added this to `RELEASE_NOTES.md`. Say so and I'll put it in.
