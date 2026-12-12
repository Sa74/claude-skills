<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg" />
    <img src="assets/logo-light.svg" alt="contrastkit" />
  </picture>
</p>

# contrastkit

contrastkit is a small JavaScript library and command line tool that checks whether a text colour and a background colour have enough contrast to be readable. It follows the WCAG 2.1 definition of contrast ratio, which compares the relative luminance of the two colours and gives a number from 1 to 21. It needs Node 18 or later and has no dependencies.

## Install

```bash
npm install contrastkit
```

## Usage

```js
import { ratio, level } from 'contrastkit';

ratio('#767676', '#ffffff'); // 4.54
level(4.54);                 // 'AA'
```

From the command line:

```bash
npx contrastkit '#767676' '#ffffff'
# 4.54:1  AA
```

The command exits with 2 when the pair fails, so it can gate a CI job.

## Levels

| Ratio | Level |
|---|---|
| 7 or more | AAA |
| 4.5 or more | AA |
| 3 or more | AA large |
| below 3 | fail |

Large text (24 px, or 19 px bold) moves up one level.
