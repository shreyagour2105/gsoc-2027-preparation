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


def read_json(path):
    url = f"https://api.github.com/repos/{path}"
    request = Request(url, headers={"Accept": "application/vnd.github+json",
                                    "User-Agent": "gsoc-preparation-study"})
    with urlopen(request, timeout=15) as response:
        return json.load(response)


def fetch(repo):
    return read_json(f"{repo}/issues?state=open&sort=updated&direction=desc&per_page=25")


def inspect_issue(repo, number):
    """Report signals, not availability. Never echo comment text or usernames."""
    path = f"{repo}/issues/{number}"
    issue = read_json(path)
    if (not isinstance(issue, dict) or "pull_request" in issue
            or type(issue.get("number")) is not int or issue["number"] != number
            or issue.get("state") not in ("open", "closed")
            or not isinstance(issue.get("assignees"), list)
            or type(issue.get("comments")) is not int or issue["comments"] < 0):
        raise ValueError("Expected issue metadata, not a pull request")
    events = read_json(f"{path}/timeline?per_page=100")
    if not isinstance(events, list):
        raise TypeError("Expected a timeline list")
    references = set()
    for event in events:
        if not isinstance(event, dict):
            raise TypeError("Expected a timeline event")
        if event.get("event") != "cross-referenced":
            continue
        source = event.get("source")
        other = source.get("issue") if isinstance(source, dict) else None
        if not isinstance(other, dict) or "pull_request" not in other:
            continue
        pr = other.get("number")
        if (type(pr) is int and pr > 0
                and other.get("repository_url") == f"https://api.github.com/repos/{repo}"):
            references.add(pr)
    assigned = bool(issue["assignees"] or issue.get("assignee"))
    print(f"https://github.com/{path} ({issue['state']})")
    print(f"Assigned: {'yes' if assigned else 'no'}; comments: {issue['comments']}")
    print("Same-repo PR references on the first timeline page:")
    for pr in sorted(references):
        print(f"  https://github.com/{repo}/pull/{pr}")
    if not references:
        print("  None detected on this page.")
    if len(events) >= 100:
        print("  More events may exist.")
    print("Manual review required: read comments, search PRs and check project rules.")


def review_links(repo, items):
    """Exclude PRs and assigned issues; never infer permission to contribute."""
    if not isinstance(items, list):
        raise TypeError("Expected a list of issues")
    for item in items:
        if not isinstance(item, dict):
            raise TypeError("Expected an issue object")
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
    parser.add_argument("--inspect", type=int, metavar="ISSUE",
                        help="Check one issue and its first timeline page; requires a repo")
    args = parser.parse_args(argv)
    if args.inspect is not None:
        if not args.repo or args.inspect <= 0:
            parser.error("--inspect requires a repository and a positive issue number")
        try:
            inspect_issue(args.repo, args.inspect)
        except (URLError, TimeoutError, ValueError, TypeError) as error:
            print(f"{args.repo}: unable to inspect issue ({error})", file=sys.stderr)
            return 1
        return 0
    failed = False
    for repo in (args.repo,) if args.repo else REPOS:
        try:
            links = list(review_links(repo, fetch(repo)))
        except (URLError, TimeoutError, ValueError, TypeError) as error:
            print(f"{repo}: unable to read issues ({error})", file=sys.stderr)
            failed = True
            continue
        print(f"{repo}: {len(links)} links for manual review")
        for link in links:
            print(f"  {link}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
