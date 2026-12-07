# init

Read the project once and write the fact sheet every other command reads:
`.skill-context/readme.md` at the project root. Ask only what the code and
the existing README cannot answer.

## Steps

1. **Read the project.** Existing README, package manifest, licence,
   release tags, CI config, docs folder, any `assets/` or images.
2. **List every number with its source.** Test counts, LOC, stars,
   downloads, benchmark results, versions, prices. Each one names the file,
   command or page it came from. A number whose source you can't find goes
   under "Confirm", not into the facts (L9).
3. **List what must not change.** Brand assets (logos, hero images,
   existing SVGs; L5), strong visual patterns already in the README (Rule 5),
   code blocks and `--help` output to keep verbatim (Rule 1).
4. **List install methods and alternatives.** Every way to install, in one
   place (Rule 2). Real alternatives, for a comparison table, only if they
   exist.
5. **Ask once, in one batch,** for what is still missing: audience,
   licence or pricing, open source or not, alternatives, anything under
   "Confirm". Propose an answer for each so the user can just say yes.
6. **Write the file** and show it.

## File format

```markdown
# README facts: <project>
Updated: <date>

## Project
Type: <mobile app | backend | SDK | CLI | AI/ML | web app>
Audience: <who reads the README and what they decide>
One line: <what it is, in the project's own words>

## Numbers (each appears ONCE in the README)
- <value> <what> — source: <file/command/URL>

## Do not touch
- <asset or section> — why

## Install
- <method>: <command>

## Alternatives
- <name>: <what it does differently>

## Confirm with the user
- <fact> — why it is uncertain
```

End with the next step: `write`, or `critique` if a README already exists.
