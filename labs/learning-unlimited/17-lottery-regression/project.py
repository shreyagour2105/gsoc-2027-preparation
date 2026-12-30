from random import Random

EXAMPLE = {"capacity": 2, "students": ["A", "B", "C"], "seed": 3}


def run(data):
    students = list(dict.fromkeys(data["students"]))
    capacity = data["capacity"]
    if not isinstance(capacity, int) or capacity < 0:
        raise ValueError("bad capacity")
    Random(data["seed"]).shuffle(students)
    return {"assigned": students[:capacity], "waiting": students[capacity:]}


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
