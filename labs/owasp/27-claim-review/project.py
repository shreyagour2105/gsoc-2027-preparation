EXAMPLE = {
    "claims": {"c1": "Published minutes"},
    "reviews": [["c1", "reviewer", "supported", "minutes-1"]],
}


def run(data):
    claims = {k: {"claim": v, "reviews": {}} for k, v in data["claims"].items()}
    for key, reviewer, state, evidence in data["reviews"]:
        if state not in ("supported", "disputed", "unclear") or not evidence.strip():
            raise ValueError("review needs an outcome and source")
        claims[key]["reviews"][reviewer] = {"state": state, "source": evidence}
    return claims


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
