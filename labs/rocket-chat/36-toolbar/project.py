EXAMPLE = {
    "version": 1,
    "actions": ["search", "call", "pin", "info"],
    "pinned": ["pin"],
    "order": ["info", "search"],
    "limit": 2,
}


def run(data):
    if data["version"] != 1 or type(data["limit"]) is not int or data["limit"] < 0:
        raise ValueError("unsupported settings")
    available = set(data["actions"])
    pinned = [key for key in dict.fromkeys(data["pinned"]) if key in available]
    normal = [
        key
        for key in dict.fromkeys(data["order"] + data["actions"])
        if key in available and key not in pinned
    ]
    return {
        "visible": pinned + normal[: data["limit"]],
        "overflow": normal[data["limit"] :],
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
