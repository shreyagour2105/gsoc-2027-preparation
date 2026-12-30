"""One local schema for a browsable filter form and query validation."""

import re
from datetime import datetime
from html import escape

FIELDS = {
    "organization_slug": "Organization slug",
    "location_id": "Location ID",
    "floorplan_id": "Floor plan ID",
    "time": "Last N days (e.g. 3d)",
    "start": "Start (YYYY-MM-DD HH:MM:SS)",
    "end": "End (YYYY-MM-DD HH:MM:SS)",
}


def form(values):
    fields = []
    for key, label in FIELDS.items():
        value = escape(str(values.get(key, "")), quote=True)
        fields.append(f'<label>{label}<input name="{key}" value="{value}"></label>')
    return "<form>" + "".join(fields) + "</form>"


def validate(values):
    if values.keys() - FIELDS.keys():
        raise ValueError("unknown filter")
    if "time" in values and (
        not re.fullmatch(r"[1-9][0-9]*d", values["time"])
        or {"start", "end"} & values.keys()
    ):
        raise ValueError("use a relative or absolute window, not both")
    if "start" in values or "end" in values:
        if not {"start", "end"} <= values.keys():
            raise ValueError("need a complete range")
        start, end = (
            datetime.strptime(values[k], "%Y-%m-%d %H:%M:%S") for k in ("start", "end")
        )
        if start >= end:
            raise ValueError("empty range")
    return dict(values)
