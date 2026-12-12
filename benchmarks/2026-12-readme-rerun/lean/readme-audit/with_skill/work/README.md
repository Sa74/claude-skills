<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&section=header&text=Driftwood" alt="" />

<img src="assets/hero.svg" alt="Driftwood" />

# Driftwood

<p align="center">
  <a href="#install"><img src="https://img.shields.io/badge/Install-000?style=for-the-badge" alt="Install" /></a>
  <a href="#-usage"><img src="https://img.shields.io/badge/Usage-000?style=for-the-badge" alt="Usage" /></a>
</p>

## Contents

- [Install](#install)
- [Usage](#-usage)
- [Benchmarks](#benchmarks)
- [Licence](#license)

Driftwood syncs a folder of Markdown notes to a static site in 340 ms.

## Features

- Incremental builds
- Wiki links
- Full-text search
- Dark mode

## Install

```bash
brew install driftwood
```

## ⚡ Usage

```bash
driftwood build ./notes
```

## Benchmarks

<img src="assets/bench-light.svg" />

A full rebuild of 2,000 notes takes 340 ms.

```mermaid
graphs LR
  notes --> site
```

## Quick start

```bash
brew install driftwood && driftwood build .
```

## Licence

MIT. See [LICENSE](LICENSE).
