import re

EXAMPLE = {"surface": "#112233", "text": "#ffffff"}


def luminance(color):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
        raise ValueError("expected hex RGB")

    def linear(x):
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4

    return sum(
        w * linear(int(color[i : i + 2], 16) / 255)
        for i, w in zip((1, 3, 5), (0.2126, 0.7152, 0.0722))
    )


def run(data):
    bg, fg = data["surface"], data["text"]
    low, high = sorted(map(luminance, (bg, fg)))
    ratio = (high + 0.05) / (low + 0.05)
    return {
        "preview": f"body {{ background: {bg}; color: {fg}; }}",
        "contrast": ratio,
        "normal_text": ratio >= 4.5,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
