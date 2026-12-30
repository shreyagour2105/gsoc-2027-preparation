from fractions import Fraction

EXAMPLE = {"buy": [100, 2, 8], "sell": [70, 3, 5], "duration": 10}


def _orders(data):
    bid, decay, demand = data["buy"]
    ask, rise, supply = data["sell"]
    if any(
        type(n) is not int
        for n in (bid, decay, demand, ask, rise, supply, data["duration"])
    ):
        raise ValueError("use integer prices, slopes, quantities and duration")
    if min(bid, ask, decay, rise, data["duration"]) < 0 or min(demand, supply) <= 0:
        raise ValueError("invalid curve or quantity")
    return bid, decay, demand, ask, rise, supply


def trace(data, times):
    """Sample the unexecuted curves at integer times within the window."""
    bid, decay, _, ask, rise, _ = _orders(data)
    result = []
    for t in times:
        if type(t) is not int or not 0 <= t <= data["duration"]:
            raise ValueError("sample outside the time window")
        buy, sell = bid - decay * t, ask + rise * t
        result.append({"time": t, "bid": buy, "ask": sell, "gap": buy - sell})
    return result


def run(data):
    bid, decay, demand, ask, rise, supply = _orders(data)
    slope = decay + rise
    if bid < ask or (not slope and bid != ask):
        return None
    time = Fraction(bid - ask, slope) if slope else Fraction(0)
    if time > data["duration"]:
        return None
    amount = min(demand, supply)
    return {
        "time": str(time),
        "price": str(bid - decay * time),
        "filled": amount,
        "remaining": [demand - amount, supply - amount],
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
