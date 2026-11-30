"""Tests for the curriculum blueprint and its generator.

Run with:
    python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent


class BlueprintFixture(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name)
        shutil.copytree(REPO / "curriculum", self.home / "curriculum")
        (self.home / "scripts").mkdir()
        shutil.copy(REPO / "scripts" / "build_curriculum.py", self.home / "scripts" / "build_curriculum.py")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_script(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(self.home / "scripts" / "build_curriculum.py"), *args],
            capture_output=True,
            text=True,
            cwd=self.home,
        )

    def competencies(self) -> dict:
        return yaml.safe_load((self.home / "curriculum" / "competencies.yaml").read_text(encoding="utf-8"))

    def write_competencies(self, data: dict) -> None:
        (self.home / "curriculum" / "competencies.yaml").write_text(
            yaml.safe_dump(data, sort_keys=False), encoding="utf-8"
        )


class ValidationTests(BlueprintFixture):
    def test_blueprint_validates(self) -> None:
        result = self.run_script("--check")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("3 profiles", result.stdout)
        self.assertIn("core", result.stdout)

    def test_generated_page_is_current(self) -> None:
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        generated = (self.home / "CURRICULUM.md").read_text(encoding="utf-8")
        committed = (REPO / "CURRICULUM.md").read_text(encoding="utf-8")
        self.assertEqual(generated, committed, "CURRICULUM.md is stale; rerun scripts/build_curriculum.py")

    def test_unlisted_exclusion_fails(self) -> None:
        data = self.competencies()
        data["out_of_scope"] = []
        self.write_competencies(data)
        result = self.run_script("--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("recsys", result.stderr)
        self.assertIn("not in out_of_scope", result.stderr)

    def test_out_of_scope_cannot_be_targeted(self) -> None:
        data = self.competencies()
        researcher = next(p for p in data["profiles"] if p["id"] == "researcher")
        researcher["overrides"]["recsys"] = 2
        self.write_competencies(data)
        result = self.run_script("--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("is out of scope", result.stderr)

    def test_ladder_target_needs_a_gap_decision(self) -> None:
        data = self.competencies()
        data["gap_decisions"] = {}
        self.write_competencies(data)
        result = self.run_script("--check")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("no gap decision", result.stderr)


class PageContentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.text = (REPO / "CURRICULUM.md").read_text(encoding="utf-8")

    def test_page_names_the_dual_target(self) -> None:
        self.assertIn("AI Engineer + Researcher", self.text)
        self.assertIn("Top-tier AI Engineer and Researcher", self.text)

    def test_page_has_every_concept_row(self) -> None:
        concepts = yaml.safe_load((REPO / "curriculum" / "concepts.yaml").read_text(encoding="utf-8"))
        for c in concepts:
            self.assertIn(c["name"], self.text, f"{c['id']} missing from CURRICULUM.md")

    def test_page_reports_the_rings(self) -> None:
        self.assertRegex(self.text, r"\| Core \(every profile at L2\+\) \| \d+ \|")
        self.assertRegex(self.text, r"\| Path \(at least one profile at L2\+\) \| \d+ \|")


if __name__ == "__main__":
    unittest.main()
