import csv
import io
import math
import operator

EXAMPLE = {"series": {"a": [1, 2], "b": [2, 4]}, "equation": ["a", "/", "b"]}


def run(data):
    key, op, other = data["equation"]
    ops = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": operator.truediv,
    }
    a, b = data["series"][key], data["series"][other]
    if op not in ops or len(a) != len(b) or not all(math.isfinite(x) for x in a + b):
        raise ValueError("invalid equation or series")
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["sample", "left", "right", "derived"])
    for i, (x, y) in enumerate(zip(a, b)):
        value = None if op == "/" and y == 0 else ops[op](x, y)
        writer.writerow([i, x, y, value])
    return out.getvalue()


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
