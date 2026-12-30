from collections import Counter

EXAMPLE = {"checks": [["docs", 200], ["docs", 503], ["api", 200]]}


def run(data):
    checks = Counter()
    healthy = Counter()
    latest = {}
    for service, status in data["checks"]:
        if not 100 <= status <= 599:
            raise ValueError("bad status")
        checks[service] += 1
        healthy[service] += int(200 <= status < 400)
        latest[service] = status
    return {
        key: {"uptime": healthy[key] / n, "latest": latest[key], "samples": n}
        for key, n in checks.items()
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
