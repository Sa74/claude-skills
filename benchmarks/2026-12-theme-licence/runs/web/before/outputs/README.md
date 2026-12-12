<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg" />
  <img src="assets/logo-light.svg" alt="contrastkit" />
</picture>

# contrastkit

Check whether a text colour and a background colour have enough contrast to be readable, from JavaScript or the command line.

A small library and CLI, published as the `contrastkit` npm package. No dependencies.

![Node >=18](https://img.shields.io/badge/node-%3E%3D18-339933?style=flat) ![JavaScript ES modules](https://img.shields.io/badge/JavaScript-ES%20modules-f7df1e?style=flat) ![dependencies 0](https://img.shields.io/badge/dependencies-0-lightgrey?style=flat) ![WCAG 2.1](https://img.shields.io/badge/WCAG-2.1-blue?style=flat)

<img src="docs/images/grey-ratios.svg" alt="Five greys on white with their contrast ratios and levels: #000000 21.00:1 AAA, #595959 7.00:1 AAA, #767676 4.54:1 AA, #949494 3.03:1 AA large, #aaaaaa 2.32:1 fail" width="880" />

</div>

## Features

<table>
<tr>
<td valign="top" width="50%">

> **Contrast ratio**
>
> `ratio(a, b)` returns a number from 1 to 21, using the WCAG 2.1 relative luminance of each colour. Order does not matter.

</td>
<td valign="top" width="50%">

> **WCAG level**
>
> `level(ratio, { large })` returns `AAA`, `AA`, `AA large` or `fail`. Pass `large: true` for large text (24 px, or 19 px bold) and the result moves up one level.

</td>
</tr>
<tr>
<td valign="top">

> **Command line**
>
> `npx contrastkit <foreground> <background>` prints the ratio and level.

</td>
<td valign="top">

> **CI gate**
>
> The command exits with 2 when the pair fails, so it can stop a CI job.

</td>
</tr>
<tr>
<td valign="top">

> **Hex input**
>
> Six-digit and three-digit hex colours, with or without `#`.

</td>
<td valign="top">

> **No dependencies**
>
> The luminance code is vendored in `src/vendor/luminance.js`. Needs Node 18 or later.

</td>
</tr>
</table>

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

## Tests

3 tests, 3 passed (`npm test`, Node's built-in test runner).

<details>
<summary>What they cover</summary>

`test/ratio.test.js` checks black on white is 21:1, a colour against itself is 1:1, and every level boundary, including `large: true`.

</details>

## Limits

| Case | What happens |
|---|---|
| Colour names (`red`) or `rgb()` / `hsl()` values | Not parsed. The CLI prints `NaN:1  fail` and exits 2 |
| Large text on the command line | No flag. Only `level(r, { large: true })` in code handles it |

## License

No `LICENSE` file or `license` field is in the repo, so no licence is stated.

`src/vendor/luminance.js` is adapted from [material-color-utilities](https://github.com/material-foundation/material-color-utilities), Copyright Google LLC, Apache License 2.0.

Author: [Mira Okafor](https://mira.example.org).
