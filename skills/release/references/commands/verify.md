# verify

Check a published release. Default tag: the newest release.

Run `verify_release.py [tag]` once and report what it returns. It changes
nothing.

## Output

```
Release <tag>: published <date> | draft
Assets: <name> (<size>) ✓ | ✗ empty
Notes: match ✓ | differ: <the missing or extra lines>
Update feed: lists <version> ✓ | missing ✗ (<why it is not cache lag, or retried>) | not configured
Verdict: shipped cleanly | <what to fix, in order>
```
