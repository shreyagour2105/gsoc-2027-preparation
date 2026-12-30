EXAMPLE = {
    "steps": ["theory", "practice"],
    "attempts": [[0, False], [0, True], [1, True]],
}


def run(data):
    steps = data["steps"]
    done = 0
    retries = 0
    for index, success in data["attempts"]:
        if (
            type(index) is not int
            or type(success) is not bool
            or index != done
            or done >= len(steps)
        ):
            raise ValueError("complete steps in sequence")
        if success:
            done += 1
        else:
            retries += 1
    return {
        "completed": done,
        "retries": retries,
        "next": steps[done] if done < len(steps) else None,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
