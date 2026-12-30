from collections import Counter
from math import log2

EXAMPLE = {"reference": [0, 0, 1, 1], "moving": [1, 1, 0, 0]}


def run(data):
    a, b = data["reference"], data["moving"]
    if not a or len(a) != len(b):
        raise ValueError("require aligned non-empty samples")
    x, y = Counter(a), Counter(b)
    n = len(a)
    return sum(
        count / n * log2(count * n / (x[i] * y[j]))
        for (i, j), count in Counter(zip(a, b)).items()
    )


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
