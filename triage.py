"""Sample public GitHub issues for manual review. No authentication or writes."""
import argparse
import json
import sys
from urllib.error import URLError
from urllib.request import Request, urlopen

REPOS = (
    "sugarlabs/musicblocks",
    "fossasia/eventyay",
    "precogly/precogly",
    "openwisp/openwisp-controller",
    "learningequality/kolibri",
)


def fetch(repo):
    url = (f"https://api.github.com/repos/{repo}/issues"
           "?state=open&sort=updated&direction=desc&per_page=25")
    request = Request(url, headers={"Accept": "application/vnd.github+json",
                                    "User-Agent": "gsoc-preparation-study"})
    with urlopen(request, timeout=15) as response:
        return json.load(response)


def review_links(repo, items):
    """Exclude PRs and assigned issues; never infer permission to contribute."""
    if not isinstance(items, list):
        raise ValueError("Expected a list of issues")
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Expected an issue object")
        if "pull_request" in item or item.get("state") != "open":
            continue
        if item.get("assignees") != [] or item.get("assignee"):
            continue
        number = item.get("number")
        if type(number) is int and number > 0:
            yield f"https://github.com/{repo}/issues/{number}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", choices=REPOS, nargs="?", help="Default: all five")
    args = parser.parse_args(argv)
    failed = False
    for repo in (args.repo,) if args.repo else REPOS:
        try:
            links = list(review_links(repo, fetch(repo)))
        except (URLError, TimeoutError, ValueError) as error:
            print(f"{repo}: unable to read issues ({error})", file=sys.stderr)
            failed = True
            continue
        print(f"{repo}: {len(links)} links for manual review")
        for link in links:
            print(f"  {link}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
