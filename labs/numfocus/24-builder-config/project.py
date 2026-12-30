from dataclasses import asdict, dataclass

EXAMPLE = {
    "builder": {"hidden": 32, "layers": 2},
    "normalization": {"theta": "independent", "x": "structured"},
}


@dataclass(frozen=True)
class Builder:
    hidden: int
    layers: int

    def __post_init__(self):
        if any(type(v) is not int or v <= 0 for v in (self.hidden, self.layers)):
            raise ValueError("positive integer dimensions required")


@dataclass(frozen=True)
class Scaling:
    theta: str
    x: str

    def __post_init__(self):
        if not {self.theta, self.x} <= {"independent", "structured", "none"}:
            raise ValueError("unsupported scaling mode")


def run(data):
    builder = Builder(**data["builder"])
    scaling = Scaling(**data["normalization"])
    return {"architecture": asdict(builder), "preprocessing": asdict(scaling)}


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
