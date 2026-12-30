import { test } from 'node:test';
import assert from 'node:assert/strict';
import { fit } from './kmeans.mjs';

test('strided data and an empty cluster', () => {
  const out = fit([0, 17, 1, 17, 9, 17, 10], [0, 10, 40], 2);
  assert.deepEqual(out, { centers: [0.5, 9.5, 40], labels: [0, 0, 1, 1] });
});
test('bad stride', () => assert.throws(() => fit([1], [2], 0), RangeError));
