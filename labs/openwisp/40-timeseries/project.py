"""Offline adapter contract. The input rows are synthetic and no database is contacted."""

import re
from statistics import mean

EXAMPLE = {
    "backend": "influx2",
    "device": "router-1",
    "from": 2,
    "to": 4,
    "records": [["router-1", 1, 10], ["router-1", 2, 20], ["router-1", 3, 30]],
}


def query(backend, device, start, stop):
    if not isinstance(device, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", device):
        raise ValueError("invalid device identifier")
    if any(type(v) is not int for v in (start, stop)) or not 0 <= start < stop:
        raise ValueError("use an increasing Unix-second range")
    if backend == "influx1":
        return f"""SELECT "value" FROM "metrics" WHERE "device" = '{device}' AND time >= {start}s AND time < {stop}s ORDER BY time ASC"""
    if backend == "influx2":
        return (
            f'from(bucket: "metrics") |> range(start: time(v: {start}000000000), stop: time(v: {stop}000000000)) '
            f'|> filter(fn: (r) => r.device == "{device}" and r._field == "value") |> sort(columns: ["_time"])'
        )
    if backend == "elastic":
        return {
            "query": {
                "bool": {
                    "filter": [
                        {"term": {"device": device}},
                        {"range": {"timestamp": {"gte": start, "lt": stop}}},
                    ]
                }
            },
            "sort": [{"timestamp": "asc"}],
        }
    raise ValueError("unsupported backend")


def decode(backend, response):
    if backend == "influx1":
        return [(t, v) for t, v in response["values"]]
    if backend == "influx2":
        return [(r["_time"], r["_value"]) for r in response]
    if backend == "elastic":
        return [
            (r["_source"]["timestamp"], r["_source"]["value"])
            for r in response["hits"]["hits"]
        ]
    raise ValueError("unsupported backend")


def run(data):
    backend = data["backend"]
    device, start, stop = data["device"], data["from"], data["to"]
    plan = query(backend, device, start, stop)
    if "response" in data:
        samples = sorted(decode(backend, data["response"]))
    else:
        samples = sorted(
            (time, value)
            for name, time, value in data["records"]
            if name == device and start <= time < stop
        )
    if len({t for t, _ in samples}) != len(samples):
        raise ValueError("duplicate timestamp for the same device")
    return {
        "query": plan,
        "samples": samples,
        "mean": mean(v for t, v in samples) if samples else None,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
