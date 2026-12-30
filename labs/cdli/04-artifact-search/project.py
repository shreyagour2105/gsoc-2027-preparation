from difflib import SequenceMatcher

EXAMPLE = {
    "records": [
        {"id": 1, "genre": "letter", "site": "Ur"},
        {"id": 2, "genre": "receipt", "site": "Ur"},
    ],
    "filters": {"genre": "leter", "site": "ur"},
}


def run(data):
    records = data["records"]
    grounded = {}
    for field, query in data["filters"].items():
        choices = sorted({r[field] for r in records if field in r})
        scores = sorted(
            (SequenceMatcher(None, query.casefold(), c.casefold()).ratio(), c)
            for c in choices
        )
        if (
            not scores
            or scores[-1][0] < 0.75
            or len(scores) > 1
            and scores[-1][0] == scores[-2][0]
        ):
            return {"unresolved": field, "matches": []}
        grounded[field] = scores[-1][1]
    return {
        "grounded": grounded,
        "matches": [
            r for r in records if all(r.get(k) == v for k, v in grounded.items())
        ],
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
