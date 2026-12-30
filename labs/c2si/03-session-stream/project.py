from collections import deque

EXAMPLE = {
    "events": [
        ["open", "a"],
        ["open", "b"],
        ["push", "a", "paused"],
        ["read", "b"],
        ["read", "a"],
    ]
}


def run(data):
    buffers = {}
    results = []
    for action, key, *payload in data["events"]:
        if action == "open":
            if key in buffers or len(buffers) >= data.get("limit", 50):
                raise ValueError("duplicate session or capacity reached")
            buffers[key] = deque()
        elif key not in buffers:
            raise ValueError("unknown session")
        elif action == "close":
            del buffers[key]
        elif action == "push":
            buffers[key].append(payload[0])
        elif action == "read":
            results.append(list(buffers[key]))
            buffers[key].clear()
        else:
            raise ValueError("unknown operation")
    return results


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
