"""Run an offline lab with its example or a local JSON input."""

import argparse
import importlib.util
import json
import sys
import unittest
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
    parser.add_argument("lab", choices=[*labs, "list", "test"])
    parser.add_argument("input", nargs="?", type=Path)
    opts = parser.parse_args()
    if opts.lab == "list":
        for folder in labs.values():
            print(folder.relative_to(ROOT))
    elif opts.lab == "test":
        suite = unittest.TestSuite()
        for folder in labs.values():
            module = load(folder)
            sys.modules["project"] = module
            sys.path.insert(0, str(folder))
            spec = importlib.util.spec_from_file_location(
                "test_" + folder.name, folder / "test_project.py"
            )
            tests = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(tests)
            suite.addTests(unittest.defaultTestLoader.loadTestsFromModule(tests))
            sys.path.pop(0)
        return not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()
    else:
        module = load(labs[opts.lab])
        data = json.loads(opts.input.read_text()) if opts.input else module.EXAMPLE
        try:
            print(json.dumps(module.run(data), indent=2, allow_nan=False))
        except (KeyError, ValueError, TypeError) as exc:
            parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
