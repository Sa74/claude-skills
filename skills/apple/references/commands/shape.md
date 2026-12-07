# shape

Decide before coding. For architecture, framework, persistence, concurrency
or distribution choices.

## Steps

1. **Check prior decisions** in `.skill-context/apple.md` and in the
   conversation. If the new question conflicts with one, say so and ask
   whether to revisit it (Non-Negotiable Rule 3).
2. **Name what is unclear** and why it matters. If an answer would change
   the recommendation, ask before going on (Rule 1).
3. **Read the reference** that covers the area (table in SKILL.md), and the
   platform reference for every platform affected.
4. **Lay out 2–4 options** in a tradeoff table: what each costs now, what
   it costs in 3 OS releases, platform coverage, testability, risk.
   Apply the Framework Selection Criteria in SKILL.md.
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
