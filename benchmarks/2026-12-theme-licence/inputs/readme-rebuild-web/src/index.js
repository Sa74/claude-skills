import { luminance } from './vendor/luminance.js';

/** Contrast ratio between two hex colours, from 1 to 21. */
export function ratio(a, b) {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
}

/** WCAG level for a ratio: "AAA", "AA", "AA large" or "fail". */
export function level(r, { large = false } = {}) {
  if (r >= 7 || (large && r >= 4.5)) return 'AAA';
  if (r >= 4.5 || (large && r >= 3)) return 'AA';
  if (r >= 3) return 'AA large';
  return 'fail';
}
