# Search state on context change

[Issue #1589](https://github.com/RocketChat/EmbeddedChat/issues/1589) already has [PR #1593](https://github.com/RocketChat/EmbeddedChat/pull/1593). Do not claim it from this exercise.

The fetched `packages/react/src/views/MessageAggregators/SearchMessages.js` was tested privately with React 19.3.1, jsdom, a mock context provider and a stub aggregator that recorded `searchFiltered`. The component was kept mounted, with an unchanged query. No upstream code is bundled here.

| Action | Expected | Observed |
|---|---|---|
| Resolve A | a | a |
| Replace provider with B, leave its request pending | empty | a |
| Resolve B | b | b |

The request counter protects against stale responses. It does not itself clear rendered results. The exercise models these as two separate invariants. Try `node --test labs/rocket-chat/35-room-search/search.test.mjs`. The test is for the independent model, not a patch or a passing upstream test.
