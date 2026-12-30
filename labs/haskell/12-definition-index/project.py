EXAMPLE = {
    "symbols": [["base", "List", "map", "List.hs", 19]],
    "query": ["base", "List", "map"],
}


def run(data):
    index = {}
    for package, module, name, file, line in data["symbols"]:
        key = package, module, name
        if line < 1 or key in index:
            raise ValueError("invalid or ambiguous definition")
        index[key] = {"file": file, "line": line, "read_only": True}
    return index.get(tuple(data["query"]))


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
