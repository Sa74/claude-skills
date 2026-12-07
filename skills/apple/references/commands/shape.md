# shape

Decide before coding. For architecture, framework, persistence, concurrency
or distribution choices.

## Steps

1. **Check prior decisions** in `.skill-context/apple.md` and in the
   conversation. If the new question conflicts with one, say so and ask
   whether to revisit it (SKILL.md Rule 3).
2. **Name what is unclear** and why it matters. If an answer would change
   the recommendation, ask before going on (Rule 1).
3. **Look up only what you are unsure of:** `grep -n` the topic in
   `references/` and read that section alone, never a whole file.
4. **Lay out 2–4 options** in a tradeoff table: what each costs now, what
   it costs in 3 OS releases, platform coverage, testability, risk. Prefer
   the first-party API unless it has a documented limit that blocks this
   case; never a deprecated API that has a replacement; prefer what is on
   every target platform.
5. **Recommend one**, with the reason in one or two lines.
6. **Wait for a yes** on anything non-trivial. On a yes, record it in the
   context file under Decisions.

## Output

```
Question: <one line>
Unclear: <what, and why it matters> (or: nothing)

| Option | Now | In 3 releases | Platforms | Testability | Risk |
|---|---|---|---|---|---|

Recommendation: <option>, because <reason>.
Conflicts with earlier decisions: <none | which>
```
