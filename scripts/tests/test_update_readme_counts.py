"""Tests for scripts/update_readme_counts.py (standard library only)."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
from update_readme_counts import ReadmeError, update_readme  # noqa: E402

MANIFEST = {
    "summary": {"specifications": 2, "operations": 30, "models": 12},
    "specifications": [
        {"section": "asset", "operations": 20, "models": 8},
        {"section": "core", "operations": 10, "models": 4},
    ],
}

README = """# Example

- **A documentation site**: **1 operations** and **2 models**, with search.

| API | Operations | Models | Description |
|---|---:|---:|---|
| [Asset API](reference/asset/README.md) | 1 | 1 | Emails, forms and other assets |
| [Core API](reference/core/README.md) | 1 | 1 | Leads, activities and lists |
| **Total** | **1** | **2** | |

- **Operation finder:** a filterable list of all 1 operations, by name.
- **Models list:** all 2, filtered by name.
"""

EXPECTED = """# Example

- **A documentation site**: **30 operations** and **12 models**, with search.

| API | Operations | Models | Description |
|---|---:|---:|---|
| [Asset API](reference/asset/README.md) | 20 | 8 | Emails, forms and other assets |
| [Core API](reference/core/README.md) | 10 | 4 | Leads, activities and lists |
| **Total** | **30** | **12** | |

- **Operation finder:** a filterable list of all 30 operations, by name.
- **Models list:** all 12, filtered by name.
"""


class UpdateReadmeTest(unittest.TestCase):
    def test_updates_every_count_and_keeps_other_text(self) -> None:
        self.assertEqual(update_readme(README, MANIFEST), EXPECTED)

    def test_is_idempotent(self) -> None:
        self.assertEqual(update_readme(EXPECTED, MANIFEST), EXPECTED)

    def test_reports_a_specification_without_a_row(self) -> None:
        manifest = copy.deepcopy(MANIFEST)
        manifest["specifications"].append({"section": "identity", "operations": 2, "models": 2})
        with self.assertRaisesRegex(ReadmeError, "no row for: identity"):
            update_readme(README, manifest)

    def test_reports_a_row_without_a_specification(self) -> None:
        manifest = copy.deepcopy(MANIFEST)
        manifest["specifications"].pop()
        with self.assertRaisesRegex(ReadmeError, "row for 'core', which isn't in"):
            update_readme(README, manifest)

    def test_reports_a_duplicate_row(self) -> None:
        row = "| [Core API](reference/core/README.md) | 1 | 1 | Leads, activities and lists |"
        with self.assertRaisesRegex(ReadmeError, "more than one row for 'core'"):
            update_readme(README.replace(row, f"{row}\n{row}"), MANIFEST)

    def test_reports_an_unexpected_table_row(self) -> None:
        readme = README.replace("| **Total** |", "| Total |")
        with self.assertRaisesRegex(ReadmeError, "Unexpected row"):
            update_readme(readme, MANIFEST)

    def test_reports_a_missing_table(self) -> None:
        readme = README.replace("| API | Operations | Models | Description |", "| API | Ops | Models | Description |")
        with self.assertRaisesRegex(ReadmeError, "no API coverage table"):
            update_readme(readme, MANIFEST)

    def test_reports_a_reworded_count(self) -> None:
        readme = README.replace("a filterable list of all 1 operations", "a list of every operation")
        with self.assertRaisesRegex(ReadmeError, "operation finder's count once in README.md, found it 0 times"):
            update_readme(readme, MANIFEST)

    def test_reports_a_count_that_appears_twice(self) -> None:
        readme = README + "\nAgain: **1 operations** and **2 models**.\n"
        with self.assertRaisesRegex(ReadmeError, "found it 2 times"):
            update_readme(readme, MANIFEST)


class CommandLineTest(unittest.TestCase):
    def run_script(self, readme: str, *args: str) -> tuple[subprocess.CompletedProcess[str], str]:
        with tempfile.TemporaryDirectory() as directory:
            readme_path = Path(directory) / "README.md"
            manifest_path = Path(directory) / "manifest.json"
            readme_path.write_text(readme, encoding="utf-8")
            manifest_path.write_text(json.dumps(MANIFEST), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPTS / "update_readme_counts.py"), "--readme", str(readme_path),
                 "--manifest", str(manifest_path), *args],
                capture_output=True,
                text=True,
            )
            return result, readme_path.read_text(encoding="utf-8")

    def test_check_fails_on_stale_counts_and_changes_nothing(self) -> None:
        result, after = self.run_script(README, "--check")
        self.assertEqual(result.returncode, 1)
        self.assertIn("out of date", result.stderr)
        self.assertEqual(after, README)

    def test_check_passes_on_current_counts(self) -> None:
        result, _ = self.run_script(EXPECTED, "--check")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_writes_the_updated_counts(self) -> None:
        result, after = self.run_script(README)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(after, EXPECTED)


if __name__ == "__main__":
    unittest.main()
