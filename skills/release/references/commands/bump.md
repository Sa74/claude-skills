# bump

Recommend the next version. Nothing is tagged or written.

Run `gather.py` and report its `recommend`, with the counts.

## Output

```
Current: <version>
Since <lastTag>: <n> breaking · <n> features · <n> fixes
Not counted: <each internal commit, a few words each>
Flagged: <internal commits gather.py marked userFacing, or "none">
Recommend: <next> (<level>), because <reason>
```

Always fill "Not counted" and "Flagged". They are how the user checks the
count: a breaking change hidden in a chore shows up there.
