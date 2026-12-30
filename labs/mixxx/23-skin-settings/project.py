EXAMPLE = {
    "width": 640,
    "show_meters": True,
    "panels": ["levels", "controls", "library"],
}


def run(data):
    width = data["width"]
    if width <= 0:
        raise ValueError("invalid viewport")
    active = [p for p in data["panels"] if p != "levels" or data["show_meters"]]
    columns = min(max(1, width // 260), max(1, len(active)))
    return {
        "columns": columns,
        "items": [
            {"panel": p, "row": i // columns, "column": i % columns}
            for i, p in enumerate(active)
        ],
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
