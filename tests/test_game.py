"""Tests for the campaign CLI and the curriculum generators.

Run with:
    python3 -m unittest discover -s tests -v

No third-party test runner is needed.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent


class CampaignFixture(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name)
        shutil.copytree(REPO / "curriculum", self.home / "curriculum")
        (self.home / "game").mkdir()
        shutil.copy(REPO / "game" / "quests.yaml", self.home / "game" / "quests.yaml")
        (self.home / "scripts").mkdir()
        shutil.copy(REPO / "scripts" / "game.py", self.home / "scripts" / "game.py")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_game(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(self.home / "scripts" / "game.py"), "--home", str(self.home), *args],
            capture_output=True,
            text=True,
        )

    def save(self) -> dict:
        return yaml.safe_load((self.home / "game" / "save.yaml").read_text(encoding="utf-8"))

    def write_save(self, state: dict) -> None:
        (self.home / "game" / "save.yaml").write_text(
            yaml.safe_dump(state, sort_keys=False), encoding="utf-8"
        )

    def complete_act_zero(self) -> None:
        for qid in ("S01", "S02", "S03"):
            result = self.run_game("complete", qid, "--proof", f"Ran {qid} and recorded the produced number")
            self.assertEqual(result.returncode, 0, result.stderr)


class FreshSaveTests(CampaignFixture):
    def test_first_status_creates_save_at_intern(self):
        result = self.run_game("status", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["xp"], 0)
        self.assertEqual(data["rank"], "Intern")
        self.assertEqual(data["next_rank"], "Apprentice")
        self.assertEqual(data["quests_done"], 0)
        self.assertTrue((self.home / "game" / "save.yaml").exists())

    def test_next_quest_is_s01(self):
        result = self.run_game("next")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("S01", result.stdout)

    def test_unknown_quest_is_rejected(self):
        result = self.run_game("quest", "Z99")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unknown quest", result.stderr)


class LockingTests(CampaignFixture):
    def test_locked_quest_is_refused(self):
        result = self.run_game("complete", "M01", "--proof", "a real proof sentence")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("locked", result.stderr)
        self.assertEqual(self.save()["quests"], {})

    def test_placeholder_proof_is_refused(self):
        result = self.run_game("complete", "S01", "--proof", "done")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("placeholder", result.stderr)

    def test_short_proof_is_refused(self):
        result = self.run_game("complete", "S01", "--proof", "ok")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("at least 12", result.stderr)

    def test_boss_locked_until_act_done(self):
        self.run_game("complete", "S01", "--proof", "Cloned the repo and the hello script printed 3.13")
        result = self.run_game("boss", "B0", "--proof", "clean room transcript with output")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("locked", result.stderr)


class ProgressionTests(CampaignFixture):
    def test_complete_awards_xp_and_badge(self):
        result = self.run_game("complete", "S01", "--proof", "Cloned into /tmp/clean and hello printed 3.13.7")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = self.save()
        self.assertIn("S01", data["quests"])
        self.assertEqual(data["xp"], 40)
        self.assertIn("first-commit", data["badges"])

    def test_duplicate_complete_is_refused(self):
        self.run_game("complete", "S01", "--proof", "Cloned into /tmp/clean and hello printed 3.13.7")
        result = self.run_game("complete", "S01", "--proof", "Cloned into /tmp/clean and hello printed 3.13.7")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("already proven", result.stderr)

    def test_act_boss_awards_xp_and_rank_up(self):
        self.complete_act_zero()
        result = self.run_game("boss", "B0", "--proof", "Cloned into empty dir, ran the README, output printed")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = self.save()
        self.assertEqual(data["xp"], 160)
        self.assertIn("B0", data["bosses"])
        self.assertIn("clean-room", data["badges"])
        self.assertIn("Apprentice", result.stdout)

    def test_status_json_after_progress(self):
        self.complete_act_zero()
        data = json.loads(self.run_game("status", "--json").stdout)
        self.assertEqual(data["quests_done"], 3)
        self.assertEqual(data["next_rank"], "Junior Engineer")

    def test_all_quests_and_bosses_reach_principal(self):
        state = self.save() if (self.home / "game" / "save.yaml").exists() else None
        self.run_game("status")
        state = self.save()
        campaign = yaml.safe_load((self.home / "game" / "quests.yaml").read_text(encoding="utf-8"))
        for quest in campaign["quests"]:
            state["quests"][quest["id"]] = {"completed": "2026-11-30", "proof": "full proof sentence here"}
        for boss in campaign["bosses"]:
            state["bosses"][boss["id"]] = {"cleared": "2026-11-30", "proof": "full boss proof sentence"}
        state["hours"] = 40
        state["streak"]["best"] = 30
        self.write_save(state)
        data = json.loads(self.run_game("status", "--json").stdout)
        self.assertEqual(data["xp"], 1770)
        self.assertEqual(data["rank"], "Principal")
        self.assertEqual(len(data["badges"]), 14)


class StreakTests(CampaignFixture):
    def test_log_keeps_streak_and_adds_hours(self):
        result = self.run_game("log", "--hours", "1.5", "--note", "parser work")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = self.save()
        self.assertEqual(data["hours"], 1.5)
        self.assertEqual(data["streak"]["current"], 1)
        self.assertEqual(data["streak"]["last_day"], date.today().isoformat())

    def test_same_day_log_does_not_double_count_streak(self):
        self.run_game("log", "--hours", "1")
        self.run_game("log", "--hours", "1")
        data = self.save()
        self.assertEqual(data["streak"]["current"], 1)
        self.assertEqual(data["hours"], 2)

    def test_consecutive_day_increments_streak(self):
        self.run_game("log", "--hours", "1")
        data = self.save()
        yesterday = (date.today() - timedelta(days=1)).isoformat()
        data["streak"]["last_day"] = yesterday
        data["streak"]["current"] = 1
        self.write_save(data)
        self.run_game("log", "--hours", "1")
        self.assertEqual(self.save()["streak"]["current"], 2)

    def test_gap_resets_streak(self):
        self.run_game("log", "--hours", "1")
        data = self.save()
        data["streak"]["last_day"] = (date.today() - timedelta(days=4)).isoformat()
        data["streak"]["current"] = 9
        data["streak"]["best"] = 9
        self.write_save(data)
        self.run_game("log", "--hours", "1")
        data = self.save()
        self.assertEqual(data["streak"]["current"], 1)
        self.assertEqual(data["streak"]["best"], 9)


class JournalTests(CampaignFixture):
    def test_journal_is_written(self):
        self.run_game("complete", "S01", "--proof", "Cloned into /tmp/clean and hello printed 3.13.7")
        result = self.run_game("journal")
        self.assertEqual(result.returncode, 0, result.stderr)
        text = (self.home / "game" / "JOURNAL.md").read_text(encoding="utf-8")
        self.assertIn("Campaign journal", text)
        self.assertIn("S01", text)
        self.assertIn("First Commit", text)


class CurriculumTests(unittest.TestCase):
    def test_concepts_and_projects_validate(self):
        result = subprocess.run(
            [sys.executable, str(REPO / "scripts" / "build_index.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_campaign_validates(self):
        result = subprocess.run(
            [sys.executable, str(REPO / "scripts" / "build_campaign.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
