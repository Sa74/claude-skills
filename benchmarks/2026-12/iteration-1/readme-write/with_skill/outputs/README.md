<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,12,20&height=180&section=header&text=tidyup&fontSize=42&fontColor=fff&animation=fadeIn&fontAlignY=36&desc=Old%20downloads%2C%20filed%20by%20month.%20Nothing%20deleted.&descAlignY=56&descSize=18" />

<div align="center">

# 🧹 tidyup

**Moves old files out of your Downloads folder into dated archive folders. It never deletes anything.**

<p>
  <a href="#-quick-start"><img alt="Quick Start" src="https://img.shields.io/badge/⚡_Quick_Start-2ea44f?style=for-the-badge" /></a>&nbsp;
  <a href="#-what-you-get"><img alt="What you get" src="https://img.shields.io/badge/✨_What_you_get-6366f1?style=for-the-badge" /></a>&nbsp;
  <a href="#-how-it-decides"><img alt="How it decides" src="https://img.shields.io/badge/🧭_How_it_decides-f59e0b?style=for-the-badge" /></a>&nbsp;
  <a href="#-options"><img alt="Options" src="https://img.shields.io/badge/🔧_Options-0ea5e9?style=for-the-badge" /></a>
</p>

<img alt="Version 0.4.2" src="https://img.shields.io/badge/version-0.4.2-6366f1?style=flat-square" />
<img alt="Python 3.10 or newer" src="https://img.shields.io/badge/python-3.10%2B-3776ab?style=flat-square" />
<img alt="Platforms: macOS and Linux" src="https://img.shields.io/badge/platform-macOS%20%7C%20Linux-lightgrey?style=flat-square" />
<img alt="MIT license" src="https://img.shields.io/badge/license-MIT-2ea44f?style=flat-square" />
<img alt="No dependencies" src="https://img.shields.io/badge/dependencies-none-2ea44f?style=flat-square" />

</div>

<br />

<p align="center">
  <img alt="First run on the author's Downloads folder: 1,214 files in the folder, 1,031 moved into archive/YYYY-MM, finished in 0.8 seconds." src="./first-run.svg" width="800" />
</p>

<details>
<summary><b>Why does this exist?</b> — <i>a Downloads folder only ever grows</i></summary>

<br />

Downloads fills up with installers, receipts and one-off PDFs you will never open again, and nobody sorts them by hand. `tidyup` does one boring job: every file older than a cutoff goes into `archive/YYYY-MM`, named for the month it was last modified. You can still find everything. It just stops being in the way.

</details>

## ✨ What you get

<table>
<tr>
<td width="50%" valign="top">

> **🗂️ Dated archive folders**
>
> Each old file lands in `archive/YYYY-MM`, based on the month it was last modified. Looking for that tax PDF from March? One folder.

> **🔍 Dry run first**
>
> `--dry-run` prints every move and touches nothing. Read the list, then run it for real.

</td>
<td width="50%" valign="top">

> **🛡️ Move, never delete**
>
> Files are only ever moved. Nothing is removed, so an archive run cannot cost you a file.

> **📌 Keep what matters**
>
> `--keep` takes a glob for files that must stay put. Repeat it as many times as you need.

</td>
</tr>
</table>

## ⚡ Quick Start

**1️⃣ Install**

```bash
pipx install tidyup
```

Published on PyPI as `tidyup`. Python 3.10 or newer, no dependencies. Works on macOS and Linux; it has not been tested on Windows.

**2️⃣ Preview what would move**

```bash
tidyup --dry-run
```

```text
would move installer-v2.dmg -> archive/2025-09/
would move receipt-march.pdf -> archive/2025-03/
2 file(s) to move
```

<sub>Example output; your file names will differ. The line format is exactly what the tool prints.</sub>

**3️⃣ Do it**

```bash
tidyup
```

```text
2 file(s) moved
```

With no folder argument, `tidyup` works on `~/Downloads`. Pass a folder to tidy somewhere else: `tidyup ~/Desktop`.

<details>
<summary><b>What does the folder look like afterwards?</b> — <i>one look at the before and after</i></summary>

<br />

| Before | After |
|:---|:---|
| `Downloads/installer-v2.dmg` | `Downloads/archive/2025-09/installer-v2.dmg` |
| `Downloads/receipt-march.pdf` | `Downloads/archive/2025-03/receipt-march.pdf` |
| `Downloads/this-week.zip` (recent) | `Downloads/this-week.zip` (stays) |

</details>

## 🧭 How it decides

For every file directly inside the folder, `tidyup` asks three questions. Subfolders are skipped, including `archive` itself, so running it twice never shuffles the archive.

```mermaid
flowchart TD
    A[File in the folder] --> B{Regular file?}
    B -->|No, a folder| S[Skip]
    B -->|Yes| C{Matches a --keep glob?}
    C -->|Yes| S
    C -->|No| D{Last modified before the cutoff?}
    D -->|No| S
    D -->|Yes| E{--dry-run?}
    E -->|Yes| F[Print the move]
    E -->|No| G[Move to archive/YYYY-MM]
```

## 🔧 Options

```text
tidyup [folder] [--days DAYS] [--dry-run] [--keep GLOB]
```

| Option | Default | What it does |
|:---|:---:|:---|
| `folder` | `~/Downloads` | Folder to tidy. |
| `--days N` | `30` | Age in days before a file is archived. |
| `--dry-run` | off | Print what would move, move nothing. |
| `--keep GLOB` | none | Glob of files to never move. Repeatable. |

<details>
<summary><b>Show me some real invocations</b> — <i>copy, paste, adjust</i></summary>

<br />

```bash
tidyup --days 90                          # only files older than a quarter
tidyup --keep "*.torrent" --keep "*.iso"  # never touch these
tidyup ~/Desktop --dry-run                # preview a different folder
```

</details>

## 🕰️ History

```mermaid
timeline
    title Release notes
    0.3.0 : Files go into archive/YYYY-MM by modification month
    0.4.0 : --dry-run prints what would move
    0.4.2 : --keep can be given more than once
```

## ⚠️ Good to know

- Only files directly inside the folder are considered. Nothing is searched recursively.
- The month in `archive/YYYY-MM` is the file's last-modified month, not the month you downloaded it.

## 📄 License

MIT

<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,12,20&height=120&section=footer" />
