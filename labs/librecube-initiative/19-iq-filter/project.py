import cmath
import itertools

EXAMPLE = {"samples": [[1, 0], [0, 1], [-1, 0], [0, -1]], "taps": 2}


def run(data):
    window = data["taps"]
    if not isinstance(window, int) or window < 1:
        raise ValueError("invalid window")
    iq = [complex(*pair) for pair in data["samples"]]
    filtered = [sum(iq[i - window : i]) / window for i in range(window, len(iq) + 1)]
    return {
        "power": [abs(z) ** 2 for z in filtered],
        "phase_steps": [
            cmath.phase(b * a.conjugate()) for a, b in itertools.pairwise(filtered)
        ],
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
