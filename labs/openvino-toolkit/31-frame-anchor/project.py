EXAMPLE = {"anchor": [1, 0], "noise": [[0, 1], [0, 0]], "steps": 2}


def run(data):
    anchor = data["anchor"]
    frames = data["noise"]
    steps = data["steps"]
    if (
        not anchor
        or any(len(frame) != len(anchor) for frame in frames)
        or type(steps) is not int
        or not 0 <= steps <= 100
    ):
        raise ValueError("incompatible shape or steps")
    for _ in range(steps):
        frames = [[0.5 * (a + b) for a, b in zip(anchor, frame)] for frame in frames]
    return [anchor, *frames]


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
