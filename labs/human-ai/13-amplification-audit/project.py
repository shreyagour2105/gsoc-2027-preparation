from collections import Counter

EXAMPLE = {"events": [["forum", "a"], ["forum", "a"], ["forum", "b"], ["blog", "c"]]}


def run(data):
    counts = Counter(row[0] for row in data["events"])
    unique = Counter(row[0] for row in set(map(tuple, data["events"])))
    return {
        channel: {
            "events": n,
            "distinct": unique[channel],
            "repeat_fraction": (n - unique[channel]) / n,
        }
        for channel, n in counts.items()
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
