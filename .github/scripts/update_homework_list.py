#!/usr/bin/env python3
"""Regenerate the python-homework repository list in README.md.

Searches GitHub for repositories owned by OWNER that carry the TOPIC topic and
replaces everything between the START and END markers in README.md with a
Markdown list of links to those repositories.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

OWNER = (
    os.environ.get("HOMEWORK_OWNER")
    or os.environ.get("GITHUB_REPOSITORY_OWNER")
    or "skillvelocityai"
)
TOPIC = os.environ.get("HOMEWORK_TOPIC", "python-homework")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
README_PATH = Path(__file__).resolve().parents[2] / "README.md"
START_MARKER = "<!-- PYTHON-HOMEWORK-REPOS:START -->"
END_MARKER = "<!-- PYTHON-HOMEWORK-REPOS:END -->"

# Curriculum order for known repositories. Repositories not listed here are
# appended alphabetically after the configured ones. Add new assignment names
# to this list to place them in the sequence.
CURRICULUM_ORDER = [
    "variables_and_literals",
    "print_input",
    "if_booleans",
    "lists",
    "tuples",
    "loops_and_iterations",
    "indexing",
    "dictionaries_basics",
    "dictionaries_intermediate",
    "dictionaries_advanced",
    "functions_and_scope_basics",
    "functions_and_scope_intermediate",
    "functions_and_scope_advanced",
    "classes_and_objects_basics",
    "classes_and_objects_intermediate",
    "classes_and_objects_advanced",
]
ORDER_INDEX = {name: index for index, name in enumerate(CURRICULUM_ORDER)}


def github_get(url: str) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "update-homework-list-script",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def curriculum_sort_key(repo: dict) -> tuple[int, str]:
    name = repo.get("name") or repo["full_name"].split("/")[-1]
    return (ORDER_INDEX.get(name, len(CURRICULUM_ORDER)), name.lower())


def fetch_repos() -> list[dict]:
    repos: dict[str, dict] = {}
    page = 1
    while page <= 10:
        query = urllib.parse.urlencode(
            {
                "q": f"user:{OWNER} topic:{TOPIC}",
                "per_page": 100,
                "page": page,
                "sort": "updated",
                "order": "desc",
            }
        )
        data = github_get(f"https://api.github.com/search/repositories?{query}")
        items = data.get("items", [])
        for item in items:
            repos[item["full_name"]] = item
        total = int(data.get("total_count", 0))
        if not items or len(repos) >= total:
            break
        page += 1
    return sorted(repos.values(), key=curriculum_sort_key)


def render(repos: list[dict]) -> str:
    if not repos:
        return (
            f"_No repositories with the `{TOPIC}` topic were found yet. "
            "Add the topic to a repository and this list will update automatically._"
        )

    lines = []
    for index, repo in enumerate(repos, start=1):
        name = repo.get("name") or repo["full_name"]
        url = repo.get("html_url") or f"https://github.com/{repo['full_name']}"
        description = (repo.get("description") or "").strip()
        line = f"{index}. [{name}]({url})"
        if description:
            line += f" — {description}"
        lines.append(line)
    return "\n".join(lines)


def main() -> int:
    try:
        repos = fetch_repos()
    except urllib.error.HTTPError as error:
        print(f"GitHub API request failed: {error.code} {error.reason}", file=sys.stderr)
        return 1
    except urllib.error.URLError as error:
        print(f"Could not reach GitHub: {error.reason}", file=sys.stderr)
        return 1

    text = README_PATH.read_text(encoding="utf-8")
    if START_MARKER not in text or END_MARKER not in text:
        print(
            f"README.md is missing {START_MARKER!r} / {END_MARKER!r} markers",
            file=sys.stderr,
        )
        return 1

    start = text.index(START_MARKER)
    end = text.index(END_MARKER, start)
    new_section = f"{START_MARKER}\n{render(repos)}\n{END_MARKER}"
    new_text = text[:start] + new_section + text[end + len(END_MARKER) :]

    if new_text == text:
        print(f"No changes: {len(repos)} repository(ies) listed.")
        return 0

    README_PATH.write_text(new_text, encoding="utf-8", newline="\n")
    print(f"Updated {README_PATH} with {len(repos)} repository(ies).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
