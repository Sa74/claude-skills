import test from 'node:test';
import assert from 'node:assert/strict';
import { ratio, level } from '../src/index.js';

test('black on white is 21:1', () => assert.equal(ratio('#000', '#fff').toFixed(1), '21.0'));
test('same colour is 1:1', () => assert.equal(ratio('#777777', '#777777'), 1));
test('levels', () => {
  assert.equal(level(7.1), 'AAA');
  assert.equal(level(4.6), 'AA');
  assert.equal(level(3.2), 'AA large');
  assert.equal(level(2.9), 'fail');
  assert.equal(level(4.6, { large: true }), 'AAA');
});
