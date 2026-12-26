#!/usr/bin/env python3
"""
Keep the operation and model counts in README.md in step with
reference/manifest.json.

Updates the counts in the README's opening section, its API coverage table and
its Finding things section, and leaves all other text as written. Fails if the
README no longer contains a count it expects, or if the table's APIs don't
match the manifest's specifications, so a reworded sentence or a new API is
reported instead of skipped.

Usage:
    python3 scripts/update_readme_counts.py [--check] [--readme PATH] [--manifest PATH]

--check changes nothing and exits 1 if the README is out of date.
Requires only the Python standard library.
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]

TABLE_HEADER = "| API | Operations | Models | Description |"
TABLE_ROW = re.compile(
    r"^\| \[(?P<title>[^\]]+)\]\(reference/(?P<section>[^/)]+)/README\.md\) \| \d+ \| \d+ \| (?P<description>.*) \|$"
)
TABLE_TOTAL = re.compile(r"^\| \*\*Total\*\* \| \*\*\d+\*\* \| \*\*\d+\*\* \| \|$")

# Counts in the README's prose: where each is, a pattern that must match
# exactly once, and its replacement from the manifest summary.
Replacement = Callable[[re.Match[str], dict[str, Any]], str]
PROSE: list[tuple[str, re.Pattern[str], Replacement]] = [
    (
        "the opening section's operation and model counts",
        re.compile(r"\*\*\d+ operations\*\* and \*\*\d+ models\*\*"),
        lambda match, summary: f"**{summary['operations']} operations** and **{summary['models']} models**",
    ),
    (
        "the operation finder's count",
        re.compile(r"(a filterable list of all )\d+( operations)"),
        lambda match, summary: f"{match[1]}{summary['operations']}{match[2]}",
    ),
    (
        "the models list's count",
        re.compile(r"(\*\*Models list:\*\* all )\d+(,)"),
        lambda match, summary: f"{match[1]}{summary['models']}{match[2]}",
    ),
]


class ReadmeError(Exception):
    """The README doesn't have the shape this script expects."""


def update_table(lines: list[str], manifest: dict[str, Any]) -> None:
    sections = {spec["section"]: spec for spec in manifest["specifications"]}
    summary = manifest["summary"]
    try:
        index = lines.index(TABLE_HEADER) + 2  # skip the header and its separator
    except ValueError:
        raise ReadmeError(f"README.md has no API coverage table with the header: {TABLE_HEADER}") from None

    seen: list[str] = []
    total = False
    while index < len(lines) and lines[index].startswith("|"):
        line = lines[index]
        if row := TABLE_ROW.match(line):
            section = row["section"]
            if section not in sections:
                raise ReadmeError(
                    f"The API coverage table in README.md has a row for '{section}', which isn't in "
                    "reference/manifest.json. Remove the row."
                )
            if section in seen:
                raise ReadmeError(f"The API coverage table in README.md has more than one row for '{section}'.")
            spec = sections[section]
            lines[index] = (
                f"| [{row['title']}](reference/{section}/README.md) | {spec['operations']} | {spec['models']} "
                f"| {row['description']} |"
            )
            seen.append(section)
        elif TABLE_TOTAL.match(line):
            lines[index] = f"| **Total** | **{summary['operations']}** | **{summary['models']}** | |"
            total = True
        else:
            raise ReadmeError(f"Unexpected row in the API coverage table in README.md: {line}")
        index += 1

    missing = [section for section in sections if section not in seen]
    if missing:
        raise ReadmeError(
            "The API coverage table in README.md has no row for: "
            + ", ".join(missing)
            + ". Add one, with a description, for each."
        )
    if not total:
        raise ReadmeError("The API coverage table in README.md has no **Total** row.")


def update_prose(text: str, summary: dict[str, Any]) -> str:
    for where, pattern, replacement in PROSE:
        found = len(pattern.findall(text))
        if found != 1:
            raise ReadmeError(
                f"Expected {where} once in README.md, found it {found} times. If the sentence was reworded, "
                "update PROSE in scripts/update_readme_counts.py to match."
            )
        text = pattern.sub(lambda match: replacement(match, summary), text)
    return text


def update_readme(text: str, manifest: dict[str, Any]) -> str:
    lines = text.split("\n")
    update_table(lines, manifest)
    return update_prose("\n".join(lines), manifest["summary"])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[1])
    parser.add_argument("--check", action="store_true", help="Change nothing; exit 1 if README.md is out of date")
    parser.add_argument("--readme", type=Path, default=REPO_ROOT / "README.md")
    parser.add_argument("--manifest", type=Path, default=REPO_ROOT / "reference" / "manifest.json")
    args = parser.parse_args()

    current = args.readme.read_text(encoding="utf-8")
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    try:
        updated = update_readme(current, manifest)
    except ReadmeError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    if updated == current:
        print("README.md counts match reference/manifest.json.")
        return 0
    if args.check:
        sys.stderr.writelines(
            difflib.unified_diff(
                current.splitlines(keepends=True), updated.splitlines(keepends=True), "README.md", "README.md (expected)"
            )
        )
        print("README.md counts are out of date: run make reference.", file=sys.stderr)
        return 1
    args.readme.write_text(updated, encoding="utf-8")
    print("Updated the counts in README.md from reference/manifest.json.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
