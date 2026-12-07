# distill

Shorter and faster to scan, with zero facts lost.

## Steps

1. **List the facts** in the target: every number, command, link, claim.
2. **Cut repeats** and filler sentences; each fact once.
3. **Move reference material** (full config, architecture, every option)
   into `<details>` with a summary that says what is inside.
4. **Remove decoration** the rules ban; it carries no facts.
5. **Keep verbatim** code blocks, `--help` output and diagrams.
6. **Re-check the facts list**: every item still present.

## Output

The edited README, then:
`Lines: <before> → <after>. Facts: <n> of <n> kept. Collapsed: <list>.`
