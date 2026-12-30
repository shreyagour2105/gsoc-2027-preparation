EXAMPLE = {
    "items": [
        {"provider": "gitlab", "repo": "app", "kind": "merge_request", "iid": 42},
        {"provider": "bitbucket", "repo": "app", "kind": "pullrequest", "id": 3},
    ]
}
FORMATS = {
    "gitlab": ("iid", "merge_request"),
    "bitbucket": ("id", "pullrequest"),
    "gitea": ("number", "pull_request"),
}


def run(data):
    output = {}
    for item in data["items"]:
        provider = item["provider"]
        if provider not in FORMATS:
            raise ValueError("unsupported provider")
        repo = item["repo"]
        if "repos" in data and repo not in data["repos"]:
            continue
        field, pr = FORMATS[provider]
        kind = item["kind"]
        if kind not in (pr, "issue", "commit"):
            raise ValueError("invalid activity type")
        ident = item["hash" if kind == "commit" else field]
        kind = "review" if kind == pr else kind
        key = (provider, repo, kind, str(ident))
        output[key] = dict(zip(["provider", "repo", "kind", "id"], key))
    return list(output.values())


def summarize(data):
    """Count distinct activities after applying the same filters as the report."""
    summary = {}
    for row in run(data):
        counts = summary.setdefault(row["provider"], {})
        kind = row["kind"]
        counts[kind] = counts.get(kind, 0) + 1
    return summary


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
