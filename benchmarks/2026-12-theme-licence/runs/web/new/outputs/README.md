<div align="center">

<img src="assets/logo-card.svg" alt="contrastkit" width="260" />

# contrastkit

**Check whether a text colour and a background colour are readable together.**

A small JavaScript library and command line tool, installable from npm. No dependencies.

![node](https://img.shields.io/badge/node-%3E%3D18-339933?style=flat) ![language](https://img.shields.io/badge/language-JavaScript%20ESM-f7df1e?style=flat) ![dependencies](https://img.shields.io/badge/dependencies-0-blue?style=flat) ![standard](https://img.shields.io/badge/WCAG-2.1-0b5cad?style=flat)

<img src="assets/hero-cli.svg" alt="Terminal output of contrastkit for five colour pairs: black on white 21.00:1 AAA, 0b5cad on white 6.67:1 AA, 767676 on white 4.54:1 AA, 777777 on white 4.48:1 AA large, e0e0e0 on white 1.32:1 fail" width="560" />

</div>

## Features

<table>
<tr>
<td valign="top" width="50%">

> **📐 WCAG 2.1 contrast ratio**
>
> `ratio(a, b)` compares the relative luminance of two hex colours and returns a number from 1 to 21. Order does not matter.

</td>
<td valign="top" width="50%">

> **🏷 Level lookup**
>
> `level(r)` returns `AAA`, `AA`, `AA large` or `fail`. Pass `{ large: true }` for large text (24 px, or 19 px bold), which moves up one level.

</td>
</tr>
<tr>
<td valign="top" width="50%">

> **⌨️ Command line**
>
> `contrastkit <foreground> <background>` prints the ratio and level. It exits with 2 when the pair fails, so it can gate a CI job.

</td>
<td valign="top" width="50%">

> **🎨 Hex input**
>
> Accepts `#rgb` and `#rrggbb`, with or without the `#`. The luminance code is adapted from Google's material-color-utilities (see Licence).

</td>
</tr>
</table>

## Install

Needs Node 18 or later.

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

The command exits with 2 when the pair fails, so it can gate a CI job. With a missing argument it prints a usage line and exits with 1.

## Levels

<img src="assets/levels-scale.svg" alt="Contrast ratio scale from 1 to 21: below 3 fails, 3 to 4.5 is AA large, 4.5 to 7 is AA, 7 and above is AAA" width="560" />

<details>
<summary>Thresholds as a table</summary>

| Ratio | Level |
|---|---|
| 7 or more | AAA |
| 4.5 or more | AA |
| 3 or more | AA large |
| below 3 | fail |

Large text (24 px, or 19 px bold) moves up one level.

</details>

## Tests

3 tests, 3 passed (`node --test`, Node 25.6.1). They cover black on white, identical colours and every level threshold including large text. The CLI has no tests.

```bash
npm test
```

## Limits

| Item | Effect |
|---|---|
| Colour input is not validated | A value that is not hex prints `NaN:1  fail` and exits with 2 |
| Hex only | Named colours, `rgb()` and `hsl()` are not parsed |
| No alpha | An 8-digit hex is read as its first six digits |

## Licence

No licence file is in the repository yet, so reuse terms are not stated. `src/vendor/luminance.js` is adapted from [material-color-utilities](https://github.com/material-foundation/material-color-utilities), Copyright Google LLC, Apache License 2.0.

Created by [Mira Okafor](https://mira.example.org).
