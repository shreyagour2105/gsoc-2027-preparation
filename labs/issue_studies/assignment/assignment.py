"""Evaluate a synthetic ticket locally. Never assign, comment or change labels."""


def eligibility(record):
    if "pull_request" in record:
        return "not an issue"
    if record["state"] != "open":
        return "closed"
    if any(label.casefold() == "reserved" for label in record["labels"]):
        return "reserved"
    if record["assignees"]:
        return "assigned"
    return "eligible"
