EXAMPLE = {"values": [0, 42, -4, 2**63, True, "8"]}


def run(data):
    return [
        {"accepted": type(v) is int and -(2**63) <= v < 2**63} for v in data["values"]
    ]


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
