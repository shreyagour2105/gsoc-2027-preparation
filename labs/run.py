"""Run an offline lab with its example or a local JSON input."""

import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def catalog():
    return {
        p.parent.name[:2]: p.parent
        for p in sorted(ROOT.glob("*/*/project.py"), key=lambda p: p.parent.name)
    }


def load(folder):
    spec = importlib.util.spec_from_file_location(
        "lab_" + folder.name, folder / "project.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def main():
    labs = catalog()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lab", choices=[*labs, "list", "test", "examples"])
    parser.add_argument("input", nargs="?", type=Path)
    parser.add_argument(
        "--summary",
        action="store_true",
        help="group unique activities by provider (lab 09)",
    )
    opts = parser.parse_args()
    if opts.summary and opts.lab != "09":
        parser.error("--summary is only available for lab 09")
    if opts.input and opts.lab in {"list", "test", "examples"}:
        parser.error("this command takes no input file")
    if opts.lab == "list":
        for folder in labs.values():
            print(folder.relative_to(ROOT))
    elif opts.lab == "examples":
        # Fail if a runnable entry has lost its catalog metadata, or vice versa.
        rows = json.loads((ROOT / "catalog.json").read_text())
        expected = {
            row["id"]: ROOT / row["folder"]
            for row in rows
            if row["status"] == "Prototype"
        }
        if expected != labs or len(rows) != len({row["id"] for row in rows}):
            parser.error("catalog does not match runnable labs")
        for key, folder in labs.items():
            module = load(folder)
            json.dumps(module.run(module.EXAMPLE), allow_nan=False)
            print(f"{key}: {folder.name} example OK")
        print(f"{len(labs)} examples passed")
    elif opts.lab == "test":
        # Each lab uses local module names such as "project". Isolate imports,
        # including imports performed only when an individual test is running.
        failed = []
        suites = [(key, folder, "test_project.py") for key, folder in labs.items()]
        for study in sorted(ROOT.glob("issue_studies/*/test_study.py")):
            suites.append((study.parent.name, study.parent, study.name))
        for key, folder, test_file in suites:
            result = subprocess.run(
                [sys.executable, "-B", test_file],
                cwd=folder,
                check=False,
                capture_output=True,
                text=True,
            )
            if result.returncode:
                failed.append(key)
                print(result.stderr, file=sys.stderr)
            else:
                print(f"{key}: {folder.name} OK")
        print(f"{len(suites) - len(failed)}/{len(suites)} suites passed")
        return int(bool(failed))
    else:
        module = load(labs[opts.lab])
        try:
            data = (
                json.loads(opts.input.read_text(encoding="utf-8"))
                if opts.input
                else module.EXAMPLE
            )
            operation = module.summarize if opts.summary else module.run
            print(json.dumps(operation(data), indent=2, allow_nan=False))
        except (OSError, KeyError, ValueError, TypeError) as exc:
            parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
