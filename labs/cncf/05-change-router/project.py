EXAMPLE = {
    "subscriptions": {"stock": ["alerts", "warehouse"]},
    "changes": [{"query": "stock", "id": "1", "op": "update", "after": {"units": 3}}],
}


def run(data):
    seen = set()
    messages = []
    for change in data["changes"]:
        key = change["query"], change["id"]
        if key in seen:
            continue
        if change["op"] not in ("add", "update", "delete"):
            raise ValueError("invalid change")
        seen.add(key)
        for topic in dict.fromkeys(data["subscriptions"].get(key[0], [])):
            messages.append({"topic": topic, "event": change})
    return messages


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
