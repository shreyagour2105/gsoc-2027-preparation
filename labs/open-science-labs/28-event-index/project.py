import re
from datetime import date

EXAMPLE = {
    "events": [
        {"title": "Python meetup", "date": "2027-01-22"},
        {"title": "Python  Meetup", "date": "2027-01-22"},
    ],
    "query": "python",
}


def run(data):
    found = {}
    for event in data["events"]:
        title = " ".join(event["title"].split())
        if not title:
            raise ValueError("empty title")
        day = date.fromisoformat(event["date"]).isoformat()
        key = day, re.sub(r"\W+", " ", title.casefold()).strip()
        if data.get("query", "").casefold() in title.casefold() and day >= data.get(
            "from", ""
        ):
            found.setdefault(key, {"title": title, "date": day})
    return [found[k] for k in sorted(found)]


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
