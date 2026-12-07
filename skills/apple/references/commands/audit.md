# audit

Mechanical checks you can prove with a command. Report every hit with file
and line; never report a pass you did not run.

## 1. Run the script

```bash
python3 <this skill's directory>/scripts/audit.py --changed   # files changed against HEAD
python3 <this skill's directory>/scripts/audit.py Sources/     # or a path
```

No dependencies beyond Python 3.9. It blanks strings and comments before
matching, but it has no type checker: read every `apple-force-unwrap` hit
before counting it (`--list-rules` shows all rules and severities).

| Rule | Skill rule | Severity |
|---|---|---|
| `apple-force-unwrap` | Rule 6 | warning |
| `apple-try-as-bang` | Rule 6 | error |
| `apple-placeholder` | Rule 5 | error |
| `apple-crash-path` | Rule 6 | warning |
| `apple-ats-disabled` | Security | warning |
| `apple-todo` | Rule 5 | warning |
| `apple-observable-object` | Rule 4 | warning |
| `apple-deprecated-api` | Rule 4 map | error |
| `apple-gcd-in-async` | Concurrency model | warning |
| `apple-xctest` | Testing | warning |
| `apple-undocumented-public` | Code quality | error |
| `apple-empty-catch` | Code quality | error |
| `apple-platform-branch-in-domain` | Cross-platform architecture | warning |

A finding that is right to keep gets `// claude-skills-disable <rule-id>` on
its line or the line above, with the reason in the same comment.

## 2. By hand

- **Compiler warnings:** build once and list deprecation and concurrency
  warnings. The script cannot see them.
- **Deprecated APIs outside the script's list:** check the Rule 4 map for
  anything the project uses that the script does not name.

If Python is not available, run the same checks with `grep` and say so.

## Output

```
Audit: 11 rules on <n> files, plus compiler warnings
error [apple-try-as-bang] Sources/App/Loader.swift:12 try! Data(contentsOf:)
warning [apple-force-unwrap] Sources/App/Health.swift:42 quantityType(forIdentifier: .heartRate)!
pass apple-empty-catch
...
Compiler: <n> warnings (list)
```
