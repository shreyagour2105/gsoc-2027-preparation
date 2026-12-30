import re

EXAMPLE = {
    "sections": {"title": "Hello", "details": "Date: {SEXPR_0}"},
    "translations": {
        "title": ["Hello", "Hola"],
        "details": ["Date: {SEXPR_0}", "Fecha: {SEXPR_0}"],
    },
}


def run(data):
    output = {}
    for key, source in data["sections"].items():
        original, translated = data["translations"].get(key, ["", ""])
        placeholders = r"\{SEXPR_\d+\}"
        ok = (
            bool(translated)
            and source == original
            and sorted(re.findall(placeholders, source))
            == sorted(re.findall(placeholders, translated))
        )
        output[key] = {
            "original": source,
            "rendered": translated if ok else source,
            "translated": ok,
        }
    return output


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
