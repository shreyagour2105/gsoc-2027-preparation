from fractions import Fraction

EXAMPLE = {"buy": [100, 2, 8], "sell": [70, 3, 5], "duration": 10}


def run(data):
    bid, decay, demand = data["buy"]
    ask, rise, supply = data["sell"]
    if min(bid, ask, decay, rise, data["duration"]) < 0 or min(demand, supply) <= 0:
        raise ValueError("invalid curve or quantity")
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
