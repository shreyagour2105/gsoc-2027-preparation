from collections import Counter

EXAMPLE = {
    "rows": [
        {"draft": "2020-12", "expected": ["title"], "actual": ["title"]},
        {"draft": "2020-12", "expected": ["description"], "actual": []},
    ]
}


def run(data):
    counts = {}
    for row in data["rows"]:
        group = counts.setdefault(row["draft"], Counter())
        if row.get("error"):
            group["errors"] += 1
        elif row.get("skip"):
            group["skips"] += 1
        else:
            group["pass" if row["expected"] == row["actual"] else "fail"] += 1
    return {
        "drafts": counts,
        "exit_status": int(any(c["errors"] for c in counts.values())),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
