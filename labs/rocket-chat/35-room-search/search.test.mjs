import { test } from 'node:test';
import assert from 'node:assert/strict';
import { Search } from './search.mjs';

test('clear on host change and ignore a stale response', async () => {
  const search = new Search();
  search.switchTo('alpha', 'one');
  await search.search('cat', async () => ['first']);
  const old = Promise.withResolvers();
  const request = search.search('cat', () => old.promise);
  search.switchTo('beta', 'one');
  assert.deepEqual(search.results, []);
  await search.search('cat', async () => ['new']);
  old.resolve(['old']);
  assert.equal(await request, false);
  assert.deepEqual(search.results, ['new']);
});

test('newer search wins even inside one room', async () => {
  const search = new Search();
  search.switchTo('alpha', 'one');
  const early = search.search('one', async () => ['stale']);
  const latest = search.search('two', async () => ['latest']);
  assert.deepEqual(await Promise.all([early, latest]), [false, true]);
  assert.deepEqual(search.results, ['latest']);
});
