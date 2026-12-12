# preflight

The readiness gate on its own. Nothing is written, tagged or pushed.

No config → run `setup` first. Otherwise run `gather.py` and `preflight.sh`
in the same turn and report.

## Output

```
Repo: <path>, branch <releaseBranch>, in sync: <yes/no>
Last release: <lastTag>, <n> commits since
Preflight: <n> pass · <n> warn · <n> fail
  ✗ <blocker> — <how to fix>
  ⚠ <warning>
Ready: <yes | no, fix the ✗ items first>
```
