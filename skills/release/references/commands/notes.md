# notes

Draft the release notes, check them, and show them. Nothing is written,
committed or pushed.

Run SKILL.md ship steps 1 to 3: `gather.py` (skip `preflight.sh`), draft
from its commits after reading `notes.lastBlock` and `notes.corrections`, then
`audit.py <draft> --gather <json>` until it passes.

## Output

The draft exactly as it would be published, then two lines: the range
(`<lastTag>..HEAD`, <n> commits, <n> merged PRs) and the version it points to
(`recommend` from `gather.py`, with its reason). If `audit.py` left a warning
you chose to keep, say which and why in one line. Offer `bump` or `ship`.
