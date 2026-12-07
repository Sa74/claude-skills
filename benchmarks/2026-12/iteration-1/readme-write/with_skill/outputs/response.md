I wrote `outputs/README.md` and one asset, `outputs/first-run.svg`. The audit script reports 0 findings across its 12 rules, and `xmllint` passes on the SVG.

I rendered the SVG with a static copy of its end state to check the layout. I did not look at the README on GitHub, so the capsule-render banners, the Mermaid diagrams and the SVG animation are unchecked there. Please open it on GitHub or the PyPI page before you publish.

**What's in it**
- **Hero:** the capsule-render header banner, a title and tagline, navigation badges (these replace a table of contents), and version, Python, platform, licence and "no dependencies" badges.
- **First-run numbers:** the 1,214 / 1,031 / 0.8 s figures from NOTES.md appear only in the animated SVG. Its alt text spells them out.
- **Features:** four cards covering dated archive folders, dry run, never deletes, and `--keep`.
- **Quick Start:** `pipx install tidyup`, then `tidyup --dry-run`, then `tidyup`. This is the only place install appears.
- **How it decides:** a Mermaid flowchart that follows `tidy/cli.py`.
- **Options:** a table of the four options.
- **History:** a Mermaid timeline taken from CHANGELOG.md.
- **Good to know:** short limitations list.
- **License:** MIT.
- **Footer:** the capsule-render footer banner.
- **Collapsibles:** a "Why does this exist?" section, a before and after table of the folder, and a few example invocations.

**What I left out and why**
- **No competitor table:** NOTES.md names no alternatives, and I did not invent any.
- **No roadmap, contributing section or repo links:** there was no source for them.
- **No user-journey diagram:** it would need made-up satisfaction scores.
- **No tests, coverage or lines-of-code numbers:** none exist in the input.

**Please confirm**
1. **Example file names:** `installer-v2.dmg` and `receipt-march.pdf` in the dry-run output and the before/after table are made up. The README labels them as examples. The line format matches what the code prints.
2. **Possible overwrite (found in `cli.py`):** `shutil.move(str(f), dest / f.name)` can silently overwrite a same-named file already in that month's archive folder. That would contradict "never deletes anything", which comes from your NOTES.md. I used the claim as given but did not add any guarantee beyond it. Do you want me to leave it as is, or should the README say how name clashes behave?
3. **Dates:** the `--days 90` example and the `~/Desktop` example are my illustrations. Both are valid options in the code.
4. **Audience, install and licence:** I assumed the audience is anyone with a cluttered Downloads folder. I used `pipx` as the only install method because that is the one in NOTES.md. MIT comes from `pyproject.toml`, but there is no LICENSE file in the input.
