import re

EXAMPLE = {
    "sources": {"A": "Workshop doors open at noon"},
    "claims": [["A", "doors open at noon"], ["X", "unknown"]],
}


def words(text):
    return set(re.findall(r"\w+", text.casefold()))


def run(data):
    kept, rejected = [], []
    for key, claim in data["claims"]:
        words_in_claim = words(claim)
        if (
            key not in data["sources"]
            or not words_in_claim
            or not words_in_claim <= words(data["sources"][key])
        ):
            rejected.append(key)
        else:
            kept.append({"source": key, "text": claim})
    return {"accepted": kept, "review": rejected}


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
