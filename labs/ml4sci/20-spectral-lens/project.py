import cmath
from math import tau

EXAMPLE = {"density": [1, 0, -1, 0]}


def run(data):
    values = data["density"]
    n = len(values)
    if not 2 <= n <= 128:
        raise ValueError("use a small periodic grid")
    coeffs = [
        sum(x * cmath.exp(-1j * tau * k * j / n) for j, x in enumerate(values)) / n
        for k in range(n)
    ]
    potential = [0j] + [-coeffs[k] / min(k, n - k) ** 2 for k in range(1, n)]
    return [
        sum(x * cmath.exp(1j * tau * k * j / n) for k, x in enumerate(potential)).real
        for j in range(n)
    ]


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
