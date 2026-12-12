#!/usr/bin/env node
import { ratio, level } from './index.js';

const [fg, bg] = process.argv.slice(2);
if (!fg || !bg) {
  console.error('usage: contrastkit <foreground> <background>');
  process.exit(1);
}
const r = ratio(fg, bg);
console.log(`${r.toFixed(2)}:1  ${level(r)}`);
process.exit(level(r) === 'fail' ? 2 : 0);
