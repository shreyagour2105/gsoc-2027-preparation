from statistics import mean

EXAMPLE = {"groups": [[1, 2, 3], [4, 5, 6]]}


class OneWay:
    def __init__(self, groups):
        if len(groups) < 2 or not all(groups) or sum(map(len, groups)) <= len(groups):
            raise ValueError("need multiple groups and residual degrees of freedom")
        self.groups = groups
        self.means = [mean(group) for group in groups]

    def table(self):
        n = sum(map(len, self.groups))
        k = len(self.groups)
        grand = mean(x for group in self.groups for x in group)
        between = sum(
            len(g) * (m - grand) ** 2 for g, m in zip(self.groups, self.means)
        )
        within = sum((x - m) ** 2 for g, m in zip(self.groups, self.means) for x in g)
        return {
            "means": self.means,
            "df": [k - 1, n - k],
            "ss": [between, within],
            "F": (between / (k - 1)) / (within / (n - k)) if within else None,
        }


def run(data):
    return OneWay(data["groups"]).table()


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
