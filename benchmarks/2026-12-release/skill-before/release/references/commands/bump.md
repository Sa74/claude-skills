# bump

Recommend the next version. Nothing is tagged or written.

Run SKILL.md steps 0, 1 and 3, then the version part of step 5: read the
current version from `versionSource`, classify the changes since the last
tag, and recommend major, minor or patch with the reason.

## Output

```
Current: <version>
Since <tag>: <n> breaking · <n> features · <n> fixes
Not counted: <each internal commit (refactor, chore, docs, ci, test), a few words each>
Recommend: <next version> (<level>), because <one line>
```

Always fill the "Not counted" line, or write "none". It is how the user
checks the count: a breaking change hidden in a refactor shows up there.
