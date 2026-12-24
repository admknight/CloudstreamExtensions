"""Complete GitHub issue inventory shared by the integrity-incident tools.

A truncated listing hides existing incidents, so the sync jobs file duplicates
and the resolver works from partial evidence. Listing therefore fails closed
when the result reaches the requested limit.
"""
import json

ISSUE_LIMIT = 10000


def list_issues(runner, repo, state):
    issues = json.loads(runner([
        "gh", "issue", "list", "--repo", repo, "--state", state,
        "--limit", str(ISSUE_LIMIT), "--json", "number,title,body,state"
    ]))
    if not isinstance(issues, list) or len(issues) >= ISSUE_LIMIT:
        raise ValueError("Issue inventory is not a complete list")
    return issues


def index_managed(issues, marker):
    """Map title to its canonical issue: an open one first, then the oldest."""
    managed = [
        row for row in issues
        if isinstance(row, dict) and marker in str(row.get("body") or "")
    ]
    managed.sort(key=lambda row: (row.get("state") != "OPEN", row.get("number") or 0))
    index = {}
    for row in managed:
        index.setdefault(str(row.get("title") or ""), row)
    return index
