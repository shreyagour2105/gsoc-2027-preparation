from collections import deque

EXAMPLE = {"messages": [[1, "a"], [2, "a"], [4, "b"]], "window": 5, "limit": 3}


def run(data):
    if data["window"] <= 0 or data["limit"] <= 0:
        raise ValueError("positive limits required")
    recent = deque()
    flags = []
    for t, channel in data["messages"]:
        if recent and t < recent[-1][0]:
            raise ValueError("timestamps must be ordered")
        while recent and t - recent[0][0] >= data["window"]:
            recent.popleft()
        recent.append((t, channel))
        if len(recent) >= data["limit"]:
            flags.append(
                {
                    "time": t,
                    "count": len(recent),
                    "channels": len({c for _, c in recent}),
                }
            )
    return flags


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
