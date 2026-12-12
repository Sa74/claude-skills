# preflight

The readiness gate on its own. Nothing is written, tagged or pushed.

Run SKILL.md steps 0 (only to confirm the config exists; if not, run
`setup` first), 1 (locate and check) and 2 (the preflight gate). Report
the gate's result in its own format, then stop.

## Output

```
Repo: <path>, branch <releaseBranch>, in sync: <yes/no>
Last release: <tag>, <n> commits since
Preflight: <n> pass · <n> warn · <n> fail
  ✗ <blocker> — <how to fix>
  ⚠ <warning>
Ready: <yes | no, fix the ✗ items first>
```
