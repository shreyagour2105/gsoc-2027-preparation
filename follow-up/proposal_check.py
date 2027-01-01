"""Offline, dependency-free checks for a GSoC proposal outline.

This is a self-review aid, not an acceptance predictor or an
organisation-specific eligibility checker. It doesn't access the network.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

RULES = (
    ("problem", r"\b(problem|motivation|context)\b", "Explain the current problem, with code and user evidence."),
    ("solution", r"\b(technical approach|proposed solution|architecture|design)\b", "Describe implementation details and tradeoffs."),
    ("scope", r"\b(scope|deliverables|out of scope)\b", "Define measurable deliverables and boundaries."),
    ("timeline", r"\b(timeline|milestones|schedule)\b", "Break work into bounded phases with review points."),
    ("verification", r"\b(tests?|validation|verification|quality assurance)\b", "Explain how each deliverable will be verified."),
    ("risks", r"\b(risks?|fallbacks?|contingenc(?:y|ies))\b", "Name technical risks and realistic fallbacks."),
    ("experience", r"\b(preparation|prior work|contributions|community engagement)\b", "Link only genuine work you can explain."),
    ("communication", r"\b(communication|mentor|feedback|collaboration)\b", "Explain review cadence and response to feedback."),
    ("availability", r"\b(availability|time commitment|exams|hours per week)\b", "State realistic weekly availability and conflicts."),
    ("references", r"\b(references|links|sources)\b", "Link official idea, code, issues and relevant discussions."),
)


def analyze(markdown: str) -> dict:
    """Find rubric headings; return warnings, never an admission verdict."""
    headings = [m.group(1).strip().lower() for m in re.finditer(
        r"^#{1,4}\s+(.+?)\s*$", markdown, re.MULTILINE
    )]
    missing = [(key, tip) for key, pattern, tip in RULES
               if not any(re.search(pattern, heading, re.IGNORECASE) for heading in headings)]
    links = re.findall(r"\[[^\]]+\]\((https?://[^)]+)\)", markdown)
    explicit_placeholders = re.findall(r"\[[A-Z][A-Z0-9_ /-]{2,}\]|\bTODO\b|\bTBD\b", markdown)
    warnings = []
    if not links:
        warnings.append("No evidence links: add official project, relevant code and issues.")
    if not re.search(r"\b(week\s*\d+|weeks?\s*\d+\s*[-–]\s*\d+)\b", markdown, re.I):
        warnings.append("No numbered week milestones detected; include review and testing time.")
    if explicit_placeholders:
        warnings.append("Unresolved placeholders: " + ", ".join(sorted(set(explicit_placeholders))[:8]))
    if len(markdown.strip()) < 350:
        warnings.append("Outline is very short; technical evidence may be missing.")
    return {"covered": [key for key, _, _ in RULES if key not in {k for k, _ in missing}],
            "missing": missing, "warnings": warnings, "links": links}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("markdown_file", type=Path)
    args = parser.parse_args(argv)
    try:
        doc = args.markdown_file.read_text(encoding="utf-8")
    except OSError as exc:
        parser.error(str(exc))
    result = analyze(doc)
    print(f"Heading coverage: {len(result['covered'])}/{len(RULES)}")
    for key, tip in result["missing"]:
        print(f"MISSING {key}: {tip}")
    for warning in result["warnings"]:
        print(f"CHECK: {warning}")
    print(f"Evidence URLs detected: {len(result['links'])}")
    if result["missing"] or result["warnings"]:
        print("Status: draft needs human review (not an acceptance prediction)")
        return 1
    print("Status: headings present; human and mentor review still required")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
