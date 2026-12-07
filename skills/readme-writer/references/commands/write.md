# write

Write a new README, or rebuild an existing one. With a section name, rebuild only that section. This is also what runs when the skill loads from a plain request ("write a README", "improve my docs"). Every rule in SKILL.md (Critical Rules 1–5 and Lessons L1–L10) applies.

## Steps

1. **Facts first.** Read `.skill-context/readme.md` if it exists. If not,
   do `init`'s steps 1–4 inline (no file needed): every number with its
   source, brand assets, install methods, what to confirm with the user.
2. **Understand the input and the project type** (below).
3. **Plan the structure** (below) and pick the toolkit pieces that fit.
   For a long existing README, follow L10: section by section with the user
   when one is present.
4. **Write** `README.md` and every SVG it references (Rule 4; use the `svg`
   steps in references/commands/svg.md for each one).
5. **Self-check** (the checklists at the end of this file), then run the
   `audit` checks in references/commands/audit.md and fix what they find.
6. **Deliver** per "Output" in SKILL.md.

## How to Approach Any README Task

### Understand the Input

**Existing codebase / repo** — Explore the project structure, read key files, and infer purpose, tech stack, architecture, and audience.

**Existing README to improve** — Read it thoroughly. Identify what's already strong (keep it). Identify what's dated or missing (fix it). Your value-add comes from: animated banners, SVG data visualizations, creative new sections (use cases, before/after, comparisons), and Mermaid diagram variety. Not from reformatting what already works.

**User description** — Ask targeted questions if needed, then generate a complete README.

### Determine the Project Type

| Project Type | Visual Priorities |
|:---|:---|
| Mobile app | Screenshots, device mockups, app store badges, journey diagram |
| Backend service | Architecture sequence diagram, API flow, deployment badges, performance gauges |
| SDK / Library | Code snippet hero, API table, package manager badges, benchmark SVG charts |
| AI/ML project | SVG gauges for metrics, benchmark bar charts, training pipeline diagram |
| CLI tool | Terminal SVG mockup, command reference, installation matrix |
| Web app | Live demo badge, screenshot, tech stack badges, bundle pie chart |

### Handle Large / Complex Projects

For projects with large codebases (10k+ LOC, multiple modules, extensive test suites):

- **Validate all numbers.** Sum component LOC counts and verify they match the stated total. If they don't, add a note explaining the gap (e.g., "Remaining LOC includes generated code, test fixtures, and configuration files").
- **Add summary statistics.** After detailed breakdowns, add a high-level summary: "3 layers, 11 services, 5 screens."
- **Use collapsible sections aggressively.** Large projects have lots of detail. Wrap deep-dive content (class diagrams, file trees, API references) in `<details>` blocks. The main flow should be scannable in 30 seconds.
- **Create a visual stats dashboard.** For projects with rich data (test counts, coverage, LOC), create an SVG with animated gauges showing 2-3 key metrics.

---

## The Visual Toolkit

These are non-negotiable. Every README must use these. For copy-paste SVG and HTML examples to adapt per project, read `references/visual-patterns.md`.

### 1. Animated Gradient Banners

Use capsule-render for the header and footer:

**Header:**
```markdown
<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,12,20&height=180&section=header&text=ProjectName&fontSize=42&fontColor=fff&animation=fadeIn&fontAlignY=36&desc=Your%20tagline&descAlignY=56&descSize=18" />
```

**Footer:**
```markdown
<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,12,20&height=120&section=footer" />
```

Customize `customColorList` for the project's identity.

### 2. Custom SVG Assets

Create at least one `.svg` file per README. Choose what fits the project:

- **Performance Gauge** — Animated arc showing a key metric (speed, coverage, accuracy)
- **Terminal Mockup** — Styled SVG resembling a terminal app window with commands + output
- **Benchmark Bar Chart** — Animated growing bars comparing this project vs alternatives
- **Hero with dark/light variants** — Via `<picture>` for theme-aware rendering

See `references/visual-patterns.md` for complete, copy-paste SVG code.

Remember Rule 4: if you reference it, you MUST create it.

### 3. Feature Display — Choose the Best Format

**For 3-6 features:** Use an HTML table grid with emoji icons and short descriptions:
```html
<table>
<tr>
<td align="center" width="33%">

### ⚡ Lightning Fast
Sub-millisecond startup. No runtime overhead.

</td>
<td align="center" width="33%">

### 🔄 Live Reload
Auto-refresh on file changes. Zero config.

</td>
<td align="center" width="33%">

### 🌐 CORS Built-in
Cross-origin ready out of the box.

</td>
</tr>
</table>
```

**For 8+ detailed features:** Use blockquote cards in a 2-column HTML table. This scales better for rich feature descriptions:
```html
<table>
<tr>
<td width="50%" valign="top">

> **📸 Feature Name**
>
> Detailed description with technical specifics. Benefit-oriented — explains why this matters, not just what it does.

> **✂️ Another Feature**
>
> More detail here.

</td>
<td width="50%" valign="top">

> **🔗 Third Feature**
>
> Description.

</td>
</tr>
</table>
```

**Never use a plain bullet list for features.** That's the #1 sign of a lazy README.

### 4. Mermaid Diagrams — At Least 2 Different Types

Go beyond basic flowcharts. Pick at least TWO from: `pie`, `gantt`, `journey`, `sequenceDiagram`, `stateDiagram`, `mindmap`, `timeline`, `classDiagram`, `gitGraph`.

Choose diagram types that add genuine insight:
- **pie** → code composition, test distribution, budget breakdown
- **gantt / timeline** → roadmap (replaces boring checkbox lists)
- **journey** → user experience flow with satisfaction scores
- **sequenceDiagram** → API flows, architecture interactions
- **mindmap** → design decisions, tech stack overview
- **stateDiagram** → lifecycle, state machines, workflows

### 5. Unicode Visual Elements

For inline data that doesn't warrant a separate SVG:

```
Coverage    ███████░░░  71%
Tests       ██████████  412 passing
Memory      ████░░░░░░  24 MB
```

Use alongside tables, not instead of them. Great for coverage breakdowns, performance comparisons, and language completion percentages.

### 6. For-the-Badge Navigation CTAs

```html
<p align="center">
  <a href="#-quick-start"><img src="https://img.shields.io/badge/⚡_Quick_Start-2ea44f?style=for-the-badge" /></a>&nbsp;
  <a href="#-features"><img src="https://img.shields.io/badge/✨_Features-6366f1?style=for-the-badge" /></a>&nbsp;
  <a href="#-benchmarks"><img src="https://img.shields.io/badge/📊_Benchmarks-f59e0b?style=for-the-badge" /></a>&nbsp;
</p>
```

These replace a traditional table of contents — don't use both.

### 7. Collapsible Sections

Wrap secondary content in `<details>` blocks: installation variants, advanced config, full API docs, project structure trees, troubleshooting. The main flow should be scannable in 30 seconds.

### 8. Data Tables with Visual Indicators

```markdown
| Feature | This Project | Alt A | Alt B |
|:---|:---:|:---:|:---:|
| Feature X | ✅ | ❌ | ⚠️ |
```

---

## README Structure

Adapt based on project. Not every section applies, but visual elements are non-negotiable.

```
 1. ANIMATED HEADER BANNER (capsule-render)

 2. CENTERED HERO
    - Title with emoji
    - Tagline
    - For-the-badge navigation CTAs (these replace a TOC)
    - Metadata badges (version, CI, license, platform)

 3. VALUE PROPOSITION (2-3 sentences — why this exists)

 4. FEATURES (HTML grid or blockquote cards — never bullet list)

 5. QUICK START (numbered emoji steps 1️⃣ 2️⃣ 3️⃣ with expected output)

 6. REAL-WORLD USE CASES (creative scenarios — see Rule 3)

 7. BENCHMARKS / DATA (SVG gauges + Unicode bars + comparison table ✅❌)

 8. BEFORE vs AFTER (problem-solution table — see Rule 3)

 9. ARCHITECTURE (Mermaid diagram — sequence, graph, or mindmap)

10. INSTALLATION (ONE collapsible section, multiple methods inside)

11. USAGE EXAMPLES (realistic code with expected output)

12. COMPETITOR COMPARISON (honest feature matrix — see Rule 3)

13. API / MODULE REFERENCE (collapsible)

14. ROADMAP (Mermaid gantt or timeline — not checkbox list)

15. CONTRIBUTING (welcoming tone)

16. LICENSE

17. ANIMATED FOOTER BANNER (capsule-render)
```

Sections 6, 8, and 12 are new creative additions that most READMEs miss — this is where you differentiate.

---

## Writing Style

**Professional but energetic.** Technically precise, zero fluff. Short punchy sentences — 2-3 per paragraph max.

**Lead with value, not mechanics.** "Why" before "How."

**Benefit-oriented features.** Not "Supports WebSocket connections" but "Real-time updates via WebSockets — no polling, no delays."

**Emojis as visual anchors** in section headers and feature icons — not in prose.

---

## Self-Check Before Delivering

### Visual Checklist
- [ ] Animated gradient banner at top (capsule-render)
- [ ] At least one custom .svg file — AND the file actually exists on disk
- [ ] Features use HTML grid or blockquote cards — NOT bullet list
- [ ] 2+ different Mermaid diagram types (not just flowchart)
- [ ] Unicode visual elements (progress bars, star ratings, or block comparisons)
- [ ] For-the-badge navigation CTAs linked to sections
- [ ] 2+ collapsible `<details>` sections
- [ ] Footer banner (capsule-render)

### Content Integrity Checklist
- [ ] Zero content loss from original (if improving existing README)
- [ ] No information appears more than once (check stats, installation, badges)
- [ ] All numbers verified (LOC totals, test counts, metrics add up)
- [ ] All referenced files (SVGs, images) actually exist and are saved to disk
- [ ] Original visual patterns preserved where they were already strong

### Creative Value Checklist
- [ ] At least 2 new creative sections added (use cases, before/after, competitor comparison, user journey, troubleshooting flowchart)
- [ ] Comparison table with ✅ ❌ against alternatives (if alternatives exist)
- [ ] Real-world scenarios that help users imagine using the project

If any are missing, go back and fix before delivering.

