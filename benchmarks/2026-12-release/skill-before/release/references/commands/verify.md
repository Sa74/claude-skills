# verify

Check a published release. Default tag: the latest release.

Run step 9's checks in references/ship.md only (no publishing): the release exists and is
not a draft, every expected asset is attached with a non-zero size, the notes
match the notes file, and, if `publish.appcastURL` is set, the update feed
lists the new version (retry once after a minute before calling a missing
entry a failure; it is usually cache lag).

## Output

```
Release <tag>: published <date>
Assets: <name> (<size>) ✓ ...
Notes: match ✓ | differ (show the diff)
Update feed: lists <version> ✓ | missing ✗ | not configured
```
