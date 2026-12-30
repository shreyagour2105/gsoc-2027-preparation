"""Calculate a safe rectangle for an original view, in integer pixels."""


def content_bounds(width, height, insets):
    if len(insets) != 4 or any(
        type(v) is not int or v < 0 for v in [width, height, *insets]
    ):
        raise ValueError("expected integer dimensions and four nonnegative insets")
    left, top, right, bottom = insets
    if left + right >= width or top + bottom >= height:
        raise ValueError("no drawable area")
    return [left, top, width - right, height - bottom]
