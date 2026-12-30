EXAMPLE = {"terms": [[1, 2], [2, -1]]}


def run(data):
    # Add coherent terms before taking the squared magnitude.
    amplitude = sum(complex(*pair) for pair in data["terms"])
    return {
        "real": amplitude.real,
        "imag": amplitude.imag,
        "squared": amplitude.real**2 + amplitude.imag**2,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
