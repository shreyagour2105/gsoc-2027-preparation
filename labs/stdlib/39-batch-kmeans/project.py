from statistics import mean

EXAMPLE = {"points": [0, 1, 9, 10], "centers": [0, 10]}


def run(data):
    points, centers = data["points"], list(data["centers"])
    if not points or not centers:
        raise ValueError("need samples and seeds")
    for _ in range(100):
        labels = [
            min(range(len(centers)), key=lambda j: abs(p - centers[j])) for p in points
        ]
        clusters = [
            [p for p, l in zip(points, labels) if l == j] for j in range(len(centers))
        ]
        new = [mean(c) if c else old for c, old in zip(clusters, centers)]
        if new == centers:
            return {"centers": new, "labels": labels}
        centers = new
    raise ValueError("iteration limit")


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
