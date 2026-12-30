"""A small round-trip exercise for single policy strings, not a browser CSP engine."""


def parse(header):
    policy = {}
    for segment in header.split(";"):
        tokens = segment.split()
        if tokens:
            policy.setdefault(tokens[0].lower(), tokens[1:])
    return policy


def render(policy):
    return "; ".join(" ".join([name, *values]) for name, values in policy.items())
