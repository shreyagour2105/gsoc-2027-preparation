EXAMPLE = {
    "actions": [
        ["switch", "A"],
        ["search", "alpha"],
        ["reply", 1, ["a"]],
        ["switch", "B"],
        ["search", "alpha"],
        ["reply", 1, ["old"]],
        ["reply", 2, ["b"]],
    ]
}


def run(data):
    room = None
    pending = None
    sequence = 0
    results = []
    states = []
    for action, *args in data["actions"]:
        if action == "switch":
            (room,) = args
            results, pending = [], None
        elif action == "search" and room is not None:
            sequence += 1
            pending = sequence
        elif action == "reply":
            request, rows = args
            if pending is not None and request == pending:
                results, pending = rows, None
        else:
            raise ValueError("invalid search event")
        states.append({"room": room, "pending": pending, "results": results})
    return states


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
