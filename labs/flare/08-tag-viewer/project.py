EXAMPLE = {
    "entries": [
        {"text": "welcome", "tags": ["ui"]},
        {"text": "debug", "tags": ["internal"]},
    ],
    "hidden": ["internal"],
    "highlight": ["ui"],
}


def run(data):
    results = []
    for entry in data["entries"]:
        tags = set(entry["tags"])
        if tags.intersection(data.get("hidden", [])):
            continue
        results.append(
            {
                "text": entry["text"],
                "highlighted": bool(tags.intersection(data.get("highlight", []))),
                "muted": bool(tags.intersection(data.get("muted", []))),
            }
        )
    return results


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
