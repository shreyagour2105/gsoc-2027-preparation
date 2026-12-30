import re
from collections import Counter

EXAMPLE = {
    "notes": ["Python pytest setup", "Python pytest fixtures", "History lecture notes"]
}


def run(data):
    tokens = [set(re.findall(r"\w+", s.casefold())) for s in data["notes"]]
    unseen = set(range(len(tokens)))
    clusters = []
    while unseen:
        group = [min(unseen)]
        unseen.remove(group[0])
        for i in group:
            for j in sorted(unseen):
                if len(tokens[i] & tokens[j]) >= 2:
                    group.append(j)
                    unseen.remove(j)
        freq = Counter(w for i in group for w in tokens[i])
        clusters.append({"ids": group, "tags": sorted(w for w in freq if freq[w] > 1)})
    return clusters


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
