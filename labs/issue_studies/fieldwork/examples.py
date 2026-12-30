"""Local models of reported behavior, not upstream source or integrations."""

from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def octaves(n):
    if type(n) is not int or abs(n) > 128:
        raise ValueError("expected an integer with magnitude at most 128")
    return max(1, abs(n))


def sync_time(value, zone):
    instant = datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
    local = instant.replace(tzinfo=timezone.utc).astimezone(ZoneInfo(zone))
    return local.strftime("%Y-%m-%d %H:%M:%S %z") + f" [{zone}]"


def dashboard(result):
    view = {"allowed": "dashboard", "missing": "not-found"}.get(result, "access-denied")
    return {"view": view, "return_to": None if view == "dashboard" else "/projects"}


def driver_log(options):
    value = options.get("CHROMEDRIVER_LOG", "").strip().lower()
    if value in ("", "0", "no", "false"):
        return None
    if value in ("1", "yes", "true"):
        return "chromedriver.log"
    raise ValueError("choose an explicit on/off flag")


def lesson_feedback(errors):
    for error in errors:
        if not isinstance(error, dict) or not isinstance(error.get("metadata"), dict):
            continue
        if error["metadata"].get("field") != "title":
            continue
        if error.get("id") == "BLANK":
            return "title", "required"
        if error.get("id") == "UNIQUE":
            return "title", "duplicate"
    return None, "save-error"


def octave_preview(n):
    """Count boundaries without playing audio or generating a score."""
    return list(range(octaves(n) + 1))


def time_pair(value, zone):
    """Show the same instant twice so the reader can compare offsets."""
    return {"utc": sync_time(value, "UTC"), "local": sync_time(value, zone)}


def dashboard_notice(result):
    """Provide a display string without exposing private resource details."""
    view = dashboard(result)["view"]
    return {
        "dashboard": "Projects",
        "access-denied": "Access denied",
        "not-found": "Page not found",
    }[view]


def log_preview(options):
    """Preview settings without spawning a driver or writing a file."""
    target = driver_log(options)
    return {"enabled": target is not None, "file": target}


def lesson_notice(errors):
    """Separate the focus hint from the message the form should display."""
    field, reason = lesson_feedback(errors)
    message = {
        "required": "Enter a lesson title.",
        "duplicate": "Choose a unique title.",
        "save-error": "Could not save the lesson.",
    }[reason]
    return {"focus": field, "message": message}
