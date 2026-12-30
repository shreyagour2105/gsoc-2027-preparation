EXAMPLE = {
    "versions": [
        ["doppler", "sample", "v1"],
        ["doppler", "sample", "v2"],
        ["doppler", "sample", "v2"],
    ]
}


def run(data):
    known = {}
    changes = []
    for provider, name, version in data["versions"]:
        if provider not in ("doppler", "infisical", "1password") or not version:
            raise ValueError("unknown provider or missing version")
        key = provider, name
        if key in known and known[key] != version:
            changes.append({"provider": provider, "name": name, "reconcile": True})
        known[key] = version
    return changes


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
