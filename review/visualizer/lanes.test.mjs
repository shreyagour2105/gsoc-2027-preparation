import assert from "node:assert/strict";
import test from "node:test";
import { activeVoices } from "./lanes.mjs";

const events = [
    { voice: "one", block: 1, start: 0, end: 8, kind: "note" },
    { voice: "two", block: 2, start: 4, end: 12, kind: "rest" },
    { voice: "one", block: 3, start: 4, end: 6, kind: "graphic" },
    { voice: "one", block: 4, start: 8, end: 12, kind: "note" }
].map(Object.freeze);

test("overlaps keep both voices and the graphic link", () => {
    const lanes = activeVoices(events, 4);
    assert.deepEqual(lanes.get("one"), [
        { block: 1, kind: "note" },
        { block: 3, kind: "graphic" }
    ]);
    assert.deepEqual(lanes.get("two"), [{ block: 2, kind: "rest" }]);
});

test("half-open intervals do not double-highlight adjacent events", () => {
    assert.deepEqual(activeVoices(events, 8).get("one"), [{ block: 4, kind: "note" }]);
    assert.equal(activeVoices(events, 12).size, 0);
});

test("seeking backwards does not retain stale highlights", () => {
    activeVoices(events, 9);
    assert.deepEqual([...activeVoices(events, 0)], [["one", [{ block: 1, kind: "note" }]]]);
});

test("a stopped or empty stream has no highlights", () => {
    assert.equal(activeVoices([], 0).size, 0);
});

test("rejects invalid timing, kinds, and source references", () => {
    assert.throws(() => activeVoices(events, -1), RangeError);
    for (const change of [{ end: 0 }, { start: NaN }, { block: null }, { kind: "other" }]) {
        assert.throws(() => activeVoices([{ ...events[0], ...change }], 0), TypeError);
    }
});
