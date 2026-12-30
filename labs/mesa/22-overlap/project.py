from collections import defaultdict

EXAMPLE = {
    "members": {"a": 2, "b": 3},
    "links": [["red", "a", "member"], ["blue", "a", "member"], ["red", "b", "lead"]],
}


def run(data):
    groups = defaultdict(dict)
    for group, agent, role in data["links"]:
        if agent in groups[group] and groups[group][agent] != role:
            raise ValueError("conflicting roles")
        groups[group][agent] = role
    for group in groups.values():
        for agent in data.get("removed", []):
            group.pop(agent, None)
    return {
        name: {"roles": links, "total": sum(data["members"][key] for key in links)}
        for name, links in groups.items()
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
