// Independent experiment. Input is a synthetic, normalized playback event stream,
// not Music Blocks project data. Times are integer ticks on a shared clock.
export function activeVoices(events, tick) {
    if (!Number.isSafeInteger(tick) || tick < 0) throw new RangeError("Invalid playback tick");
    const lanes = new Map();
    for (const event of events) {
        const { voice, start, end, block, kind } = event;
        if (
            !Number.isSafeInteger(start) ||
            !Number.isSafeInteger(end) ||
            start < 0 ||
            end <= start ||
            !Number.isSafeInteger(block) ||
            block < 0 ||
            typeof voice !== "string" ||
            voice.length === 0 ||
            !["note", "rest", "graphic"].includes(kind)
        ) {
            throw new TypeError("Invalid event");
        }
        if (start > tick || tick >= end) continue;
        if (!lanes.has(voice)) lanes.set(voice, []);
        lanes.get(voice).push({ block, kind });
    }
    return lanes;
}
