#!/usr/bin/env python3
"""Refresh the contribution counts, timestamp and open pull request table.

Run from the repository root with an authenticated GitHub CLI:

    python scripts/update_contributions.py

The selected-work notes in README.md and CONTRIBUTIONS.md are edited by hand.
"""

import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PR_FIELDS = """
number title url headRefOid additions deletions changedFiles
repository { nameWithOwner }
closingIssuesReferences(first: 1) { nodes { number } }
"""


def gh_graphql(query):
    proc = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={query}"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if proc.returncode != 0:
        sys.exit(proc.stderr.strip() or "gh api graphql failed")
    result = json.loads(proc.stdout)
    if result.get("errors"):
        sys.exit(json.dumps(result["errors"]))
    return result["data"]


def search_open(first=100, after=None):
    cursor = f", after: {json.dumps(after)}" if after else ""
    query = f"""
    query {{
      search(query: "author:Bindles type:pr is:open", type: ISSUE, first: {first}{cursor}) {{
        issueCount
        pageInfo {{ hasNextPage endCursor }}
        nodes {{ ... on PullRequest {{ {PR_FIELDS} }} }}
      }}
    }}
    """
    return gh_graphql(query)["search"]


def main():
    first_page = search_open()
    nodes = [n for n in first_page["nodes"] if n]
    page_info = first_page["pageInfo"]
    while page_info["hasNextPage"]:
        next_page = search_open(after=page_info["endCursor"])
        nodes.extend(n for n in next_page["nodes"] if n)
        page_info = next_page["pageInfo"]

    open_count = first_page["issueCount"]
    if len(nodes) != open_count:
        sys.exit(f"expected {open_count} open pull requests, got {len(nodes)}")

    counts = gh_graphql(
        """
        query {
          merged: search(query: "author:Bindles type:pr is:merged", type: ISSUE, first: 1) { issueCount }
          closed: search(query: "author:Bindles type:pr is:closed is:unmerged", type: ISSUE, first: 1) { issueCount }
        }
        """
    )
    merged_count = counts["merged"]["issueCount"]
    closed_count = counts["closed"]["issueCount"]
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d, %H:%M UTC")

    rows = []
    for item in nodes:
        repo = item["repository"]["nameWithOwner"]
        issues = (item.get("closingIssuesReferences") or {}).get("nodes") or []
        issue = f"#{issues[0]['number']}" if issues else "—"
        title = item["title"].replace("|", r"\|").replace("\r", " ").replace("\n", " ")
        files = item["changedFiles"]
        diff = f"{files} file{'s' if files != 1 else ''}, +{item['additions']}/−{item['deletions']}"
        head = item["headRefOid"][:7]
        rows.append((repo.lower(), item["number"], f"| [{item['number']}]({item['url']}) | {repo} | {issue} | {title} | `{head}` | {diff} |"))
    rows.sort(key=lambda row: (row[0], row[1]))
    table = "\n".join(row[2] for row in rows)

    path = ROOT / "CONTRIBUTIONS.md"
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    text = re.sub(r"Last checked: [^\n]+", f"Last checked: {stamp}", text, count=1)
    text = re.sub(
        r"Profile on \d{4}-\d{2}-\d{2}, \d{2}:\d{2} UTC: \d+ open, \d+ merged, and \d+ closed\nwithout merge\. All \d+ open pull requests are in the table below\.",
        f"Profile on {stamp}: {open_count} open, {merged_count} merged, and {closed_count} closed\nwithout merge. All {open_count} open pull requests are in the table below.",
        text,
        count=1,
    )
    pattern = re.compile(
        r"(## Open pull requests\n\n\| # \| Repository \| Issue \| Change \| Head \| Diff \|\n\|---\|---\|---\|---\|---\|---\|\n)(?P<rows>.*?)(\n\nThe table lists all .*?)(?=\n## Merged and closed since 11 December)",
        re.S,
    )
    replacement_note = (
        f"The table lists all {open_count} open pull requests on the profile on {stamp}.\n"
        "Merged and closed pull requests are listed below, with notes for selected work."
    )
    new_text, count = pattern.subn(
        lambda match: match.group(1) + table + "\n\n" + replacement_note + "\n",
        text,
        count=1,
    )
    if count != 1:
        sys.exit(f"open PR section replacement failed: {count}")
    path.write_text(new_text, encoding="utf-8", newline="\n")

    readme = ROOT / "README.md"
    readme_text = readme.read_text(encoding="utf-8").replace("\r\n", "\n")
    readme_text, count = re.subn(
        r"\*\*\d+ open, \d+ merged pull requests\*\* \(last check: [^)]*\)\.",
        f"**{open_count} open, {merged_count} merged pull requests** (last check: {stamp}).",
        readme_text,
        count=1,
    )
    if count != 1:
        sys.exit("README count line not found")
    readme.write_text(readme_text, encoding="utf-8", newline="\n")
    print(f"updated: {open_count} open, {merged_count} merged, {closed_count} closed; {len(rows)} table rows; {stamp}")


if __name__ == "__main__":
    main()
