EXAMPLE = {
    "places": [
        {
            "id": 1,
            "tags": {"amenity": "restaurant", "cuisine": "italian", "tourism": "hotel"},
        }
    ],
    "require": ["osm.amenity.restaurant", "cuisine.italian"],
}


def categories(tags):
    result = set()
    for key in ("amenity", "tourism", "shop"):
        if key in tags:
            result.add(f"osm.{key}.{tags[key]}")
    for cuisine in tags.get("cuisine", "").split(";"):
        if cuisine.strip():
            result.add("cuisine." + cuisine.strip())
    return result


def run(data):
    places = {}
    for row in data["places"]:
        places.setdefault(row["id"], set()).update(categories(row["tags"]))
    return [
        {"id": key, "categories": sorted(values)}
        for key, values in places.items()
        if set(data["require"]) <= values
    ]


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
