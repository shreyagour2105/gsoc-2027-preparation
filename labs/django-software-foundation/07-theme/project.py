EXAMPLE = {"mode": "system", "dark": True}
PALETTES = {"light": ["#ffffff", "#1b293f"], "dark": ["#141d27", "#f3f7ff"]}


def run(data):
    mode = data["mode"]
    if mode == "system":
        mode = "dark" if data["dark"] else "light"
    if mode not in PALETTES:
        raise ValueError("unknown mode")
    background, foreground = PALETTES[mode]
    return {
        "mode": mode,
        "css": f":root {{ color-scheme: {mode}; --surface: {background}; --ink: {foreground}; }}",
        "preference": data["mode"],
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
