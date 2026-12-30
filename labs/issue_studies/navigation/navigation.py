"""Select a destination from a minimal fictional route table, not an authorization check."""

import re


def destination(key, editor, known):
    if not isinstance(key, str) or not re.fullmatch("[A-Za-z0-9_-]+", key):
        raise ValueError("invalid program identifier")
    if key not in known:
        return "/programs"
    return None if editor else f"/programs/{key}"
