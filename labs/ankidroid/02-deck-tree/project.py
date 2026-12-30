EXAMPLE = {
    "decks": ["Science::Physics", "Science::Chemistry", "Language"],
    "collapsed": ["Science"],
}


def run(data):
    tree = {}
    for path in data["decks"]:
        node = tree
        for name in path.split("::"):
            if not name.strip():
                raise ValueError("empty deck name")
            node = node.setdefault(name, {})
    rows = []

    def visit(children, prefix, lines):
        for index, (label, sub) in enumerate(sorted(children.items())):
            path = "::".join(prefix + [label])
            last = index == len(children) - 1
            rows.append(
                {
                    "deck": path,
                    "depth": len(prefix),
                    "guide": lines + ("└" if last else "├"),
                    "expandable": bool(sub),
                    "menu": ["rename", "options", "export"],
                }
            )
            if path not in data.get("collapsed", []):
                visit(sub, prefix + [label], lines + (" " if last else "│"))

    visit(tree, [], "")
    return rows


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
