# bump

Recommend the next version. Nothing is tagged or written.

Run SKILL.md steps 0, 1 and 3, then the version part of step 5: read the
current version from `versionSource`, classify the changes since the last
tag, and recommend major, minor or patch with the reason.

## Output

```
Current: <version>
Since <tag>: <n> breaking · <n> features · <n> fixes
Recommend: <next version> (<level>), because <one line>
```
