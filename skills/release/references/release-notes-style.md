# Release notes style

The notes are for the people who use the app. They are not a changelog for the
people who built it.

## Structure

- Group bullets under `### Changed`, `### New`, `### Fixed` and `### Improved`,
  in that order. Leave a group out when it has nothing.
- `### Changed` holds anything a user must know or act on: a change marked
  breaking (`feat!:`, `fix!:` or a `BREAKING CHANGE:` footer), a moved or
  removed setting, file or feature, a dropped OS version. Never file these
  under Improved, even when a migration is automatic: say what moved and what
  the user has to do, or that they don't have to do anything.
- Use `###` only. A second `##` inside a block ends it for any tool that
  extracts a version's notes by heading.
- The block is headed `## <tag>` when it is written to the file. Draft the
  content without the heading.

## Before drafting: this project's own voice

Read the last shipped block (`notes.lastBlock` from `gather.py`) and every
saved correction (`notes.corrections`). Each correction is a draft the user
rewrote: write like the "after" side from the first line, at its length. The
rules below are the floor; the corrections are the bar. `audit.py` measures
bullet length against them.

## Rules for every bullet

1. **Write for users, not engineers.** No PR titles, branch names, file paths,
   ticket ids, class names or internal jargon.
2. **Lead with what the user sees.** Fixed, Added, Faster, Improved.
3. **One line per bullet.** The problem and the fix in one sentence. A second
   sentence only when it earns its place. If a bullet needs explaining, it is
   too big: cut it down, don't add to it.
4. **Only claim what ships.** Commit messages name things the way the
   developer thought of them; users see the name in the UI. Use the name in
   the source, or describe the effect. `audit.py` flags names it can't find in
   the source and suggests the closest one.
5. **Stand on facts when challenged.** If the user questions a checkable
   claim, verify it and either hold your ground with proof or correct it.
   Don't change a claim on a guess.
6. **Leave out what users can't notice.** Refactors, test changes and tooling
   don't belong.

## Tone: `plain`

Clear, short, neutral. One fact per bullet.

- Fixed search returning nothing when the query had a typo.
- Added export to CSV from the reports screen.
- Sync finishes faster on large libraries.

## Tone: `witty`

Lightly funny, in the manner of a well-written App Store update note. The wit
lives in the phrasing and never costs accuracy: the bug and the fix must both
stay unmistakable.

Accurate, polite bullets *feel* finished. In this tone they are not. Before
presenting a draft, check each bullet:

1. **Read the most recent shipped block in the notes file.** Actually read it;
   don't go from memory. That is the register to match.
2. **Could this sentence appear unchanged in any app's changelog?** Then it
   fails. "Fixed an issue where settings were not saved" fails.
3. **Name the thing that misbehaved and give it a little character.** The bug
   is the subject of the sentence, not a passive event.
4. **Land the fix as a beat, not a clause.** A short second sentence beats a
   trailing "which has now been fixed".
5. **One joke per bullet at most.** A bullet with no wit and no character
   isn't done. Rewrite it, or decide the change is too small to list.

Getting this right on the first draft is the bar. Dry notes that wait to be
corrected waste the single approval gate.

| Dry (fails) | Witty (passes) |
|---|---|
| Fixed an issue where settings were not saved after restart. | Dark mode forgot itself every time you restarted. It remembers now. |
| Fixed a bug where the sync indicator did not stop. | The sync spinner kept spinning long after the work was done. It has learned when to leave. |
| Improved search to handle typos. | Search used to give up at the first typo. It now reads past your spelling, like a good friend. |
| Added a keyboard shortcut for export. | Export has a keyboard shortcut now, for people whose mouse is all the way over there. |

Short and dry is the failure, not the goal: trim words, keep the wit.
