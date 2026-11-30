#!/usr/bin/env python3
"""Validate the campaign data and generate ML-CAMPAIGN.md.

Usage:
    python3 scripts/build_campaign.py          # validate, then write the page
    python3 scripts/build_campaign.py --check  # validate only

The campaign is intentionally narrow: it covers the Machine Learning
Engineering path only (S01-S09, M01-M12, C1). Narrative lives in
game/quests.yaml. Concept, shortcut ban, and proof gate are pulled from
curriculum/projects.yaml so the game cannot drift from the curriculum.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
QUESTS = ROOT / "game" / "quests.yaml"
PROJECTS = ROOT / "curriculum" / "projects.yaml"
CONCEPTS = ROOT / "curriculum" / "concepts.yaml"

PATH_IDS = [f"S{i:02d}" for i in range(1, 10)]
PATH_IDS += [f"M{i:02d}" for i in range(1, 13)]
PATH_IDS += ["C1"]

CONDITION_TYPES = {"quest-count", "quest-ids", "boss", "streak", "hours", "xp"}


def load() -> tuple[dict, list[dict], list[dict]]:
    campaign = yaml.safe_load(QUESTS.read_text(encoding="utf-8"))
    projects = yaml.safe_load(PROJECTS.read_text(encoding="utf-8"))
    concepts = yaml.safe_load(CONCEPTS.read_text(encoding="utf-8"))
    return campaign, projects, concepts


def validate(campaign: dict, projects: list[dict], concepts: list[dict]) -> list[str]:
    errors: list[str] = []
    by_project = {p["id"]: p for p in projects}
    concept_ids = {c["id"] for c in concepts}

    quests = campaign.get("quests", [])
    quest_ids = [q["id"] for q in quests]
    if len(quest_ids) != len(set(quest_ids)):
        errors.append("duplicate quest id")
    if set(quest_ids) != set(PATH_IDS):
        errors.append(
            "quest set must be exactly the ML path; "
            f"missing {sorted(set(PATH_IDS) - set(quest_ids))}, extra {sorted(set(quest_ids) - set(PATH_IDS))}"
        )
    if campaign.get("campaign", {}).get("total_quests") != len(quests):
        errors.append("campaign.total_quests does not match the quest list")

    acts = {a["id"]: a for a in campaign.get("acts", [])}
    bosses = {b["id"]: b for b in campaign.get("bosses", [])}
    badges = {b["id"]: b for b in campaign.get("badges", [])}

    for act in acts.values():
        if not any(q["act"] == act["id"] for q in quests):
            errors.append(f"act {act['id']}: no quests")
        if act["boss"] not in bosses:
            errors.append(f"act {act['id']}: unknown boss {act['boss']!r}")

    seen: set[str] = set()
    for q in quests:
        pid = q["id"]
        if pid not in by_project:
            errors.append(f"{pid}: no such project")
            continue
        project = by_project[pid]
        if q["act"] not in acts:
            errors.append(f"{pid}: unknown act {q['act']!r}")
        if not isinstance(q.get("xp"), int) or q["xp"] <= 0:
            errors.append(f"{pid}: xp must be a positive integer")
        if not q.get("mission"):
            errors.append(f"{pid}: no mission")
        for req in q.get("requires", []):
            if req not in quest_ids:
                errors.append(f"{pid}: unknown prerequisite {req!r}")
            if req not in seen:
                errors.append(f"{pid}: prerequisite {req} is not earlier in the list")
        for concept in project["concepts"]:
            if concept not in concept_ids:
                errors.append(f"{pid}: project uses unknown concept {concept!r}")
        seen.add(pid)

    for b in bosses.values():
        if b["act"] not in acts:
            errors.append(f"{b['id']}: unknown act {b['act']!r}")
        if b["badge"] not in badges:
            errors.append(f"{b['id']}: unknown badge {b['badge']!r}")
        if not isinstance(b.get("xp"), int) or b["xp"] <= 0:
            errors.append(f"{b['id']}: xp must be a positive integer")

    for badge in badges.values():
        cond = badge.get("condition", {})
        kind = cond.get("type")
        if kind not in CONDITION_TYPES:
            errors.append(f"badge {badge['id']}: unknown condition type {kind!r}")
        elif kind == "boss" and cond.get("value") not in bosses:
            errors.append(f"badge {badge['id']}: unknown boss {cond.get('value')!r}")
        elif kind == "quest-ids":
            for pid in cond.get("value", []):
                if pid not in quest_ids:
                    errors.append(f"badge {badge['id']}: unknown quest {pid!r}")

    ranks = campaign.get("ranks", [])
    if not ranks or ranks[0].get("xp") != 0:
        errors.append("ranks must start at xp 0")
    xs = [r.get("xp") for r in ranks]
    if xs != sorted(xs) or len(xs) != len(set(xs)):
        errors.append("ranks must be unique and ascending")

    return errors


def xp_summary(campaign: dict) -> tuple[int, int]:
    quest_xp = sum(q["xp"] for q in campaign["quests"])
    boss_xp = sum(b["xp"] for b in campaign["bosses"])
    return quest_xp, boss_xp


def project_link(project: dict) -> str:
    return f"[{project['title']}]({project['file']}#{project['anchor']})"


def render(campaign: dict, projects: list[dict], concepts: list[dict]) -> str:
    by_project = {p["id"]: p for p in projects}
    names = {c["id"]: c["name"] for c in concepts}
    meta = campaign["campaign"]
    quests = campaign["quests"]
    acts = campaign["acts"]
    bosses = {b["id"]: b for b in campaign["bosses"]}
    quest_xp, boss_xp = xp_summary(campaign)
    total_xp = quest_xp + boss_xp

    out: list[str] = []
    add = out.append
    add(f"# {meta['title']}")
    add("")
    add(f"**{meta['subtitle']}**")
    add("")
    add("> **Generated file.** Built from [`game/quests.yaml`](game/quests.yaml) and")
    add("> [`curriculum/projects.yaml`](curriculum/projects.yaml) by `scripts/build_campaign.py`.")
    add("> Edit the YAML, then rerun `python3 scripts/build_campaign.py`. Do not edit this page by hand.")
    add("")
    add(meta["premise"])
    add("")
    add("This is the **Machine Learning Engineering** path only: 22 projects, 8 acts, 8 boss"
        " fights. It assumes no ML course and no GPU. Every quest runs on a laptop CPU or a free"
        " notebook tier.")
    add("")
    add(f"**Total XP available:** {total_xp} ({quest_xp} from quests, {boss_xp} from bosses).")
    add("**Ranks:** Intern to Principal. **Badges:** 14.")
    add("")
    add("The concept lookup is [CONCEPTS.md](CONCEPTS.md). The week-by-week plan is")
    add("[CURATED-PATH.md](CURATED-PATH.md). The method is [HOW-TO-LEARN.md](HOW-TO-LEARN.md).")
    add("Progress is tracked in the save file by the CLI, and mirrored in [PROGRESS.md](PROGRESS.md).")
    add("")
    add("## How to play")
    add("")
    add("```bash")
    add("python3 scripts/game.py status          # rank, XP, streak, next quest")
    add("python3 scripts/game.py next            # the only quest you should start now")
    add("python3 scripts/game.py quest M01       # full quest card and proof gate")
    add("python3 scripts/game.py complete M01 --proof \"repo URL + the number it produced\"")
    add("python3 scripts/game.py boss B0 --proof \"clone-and-run transcript\"")
    add("python3 scripts/game.py log --hours 1.5 --note \"finished the parser test\"")
    add("python3 scripts/game.py badges")
    add("```")
    add("")
    add("The CLI writes [`game/save.yaml`](game/save.yaml). It refuses a quest before its"
        " prerequisites, and it refuses a proof shorter than a real sentence. That is the"
        " point: the game cannot be won by clicking.")
    add("")
    add("## Rules of the run")
    add("")
    add("1. **One quest at a time.** The next quest is the one the campaign unlocks. Side"
        " projects are allowed, but they do not award campaign XP.")
    add("2. **The curse is the lesson.** Each quest names a shortcut ban. If the ban says"
        " \"no scikit-learn\", an import wins the artifact and loses the concept.")
    add("3. **No proof, no XP.** The proof gate is a transcript, a table, or a test that"
        " cannot exist if the work was skipped. \"Done\" is not a proof.")
    add("4. **A boss is a review, not a quiz.** You pass by showing the artifact and"
        " answering one changed-number question, not by reciting definitions.")
    add("5. **Streaks reward consistency, not suffering.** One logged session of 45 minutes"
        " or more keeps the streak. Missing a day resets it; nothing else is penalised.")
    add("6. **Re-test on a new dataset.** A quest is only mastered when you can repeat the"
        " mechanism on a different table (see [PROGRESS.md](PROGRESS.md)).")
    add("")
    add("## Ranks")
    add("")
    add("| XP | Rank | What changes |")
    add("| ---: | --- | --- |")
    changes = {
        "Intern": "You can run a repo and read a traceback.",
        "Apprentice": "You can clean a table and beat a mean baseline.",
        "Junior Engineer": "You can defend a split, a metric, and a model card.",
        "ML Engineer": "You can build a leak-proof pipeline and report by slice.",
        "Senior ML Engineer": "You can choose a threshold from costs and reproduce a run.",
        "Lead ML Engineer": "You can serve, log, and respond to drift.",
        "Staff ML Engineer": "You have shipped one evaluated system end to end.",
        "Principal": "You cleared every act and every boss.",
    }
    for rank in campaign["ranks"]:
        add(f"| {rank['xp']} | **{rank['title']}** | {changes.get(rank['title'], '')} |")
    add("")

    add("## The map")
    add("")
    add("```mermaid")
    add("flowchart LR")
    for i, act in enumerate(acts):
        count = sum(1 for q in quests if q["act"] == act["id"])
        node = f"A{act['id']}"
        unit = "quest" if count == 1 else "quests"
        add(f"  {node}[\"{act['id']}. {act['name']}<br/>{count} {unit} + boss\"]")
    for i in range(len(acts) - 1):
        add(f"  A{acts[i]['id']} --> A{acts[i + 1]['id']}")
    add("```")
    add("")

    for act in acts:
        add(f"## Act {act['id']} — {act['name']}")
        add("")
        add(f"*{act['subtitle']}*")
        add("")
        add(act["intro"])
        add("")
        add("| Quest | Mission | XP | Est. |")
        add("| --- | --- | ---: | --- |")
        act_quests = [q for q in quests if q["act"] == act["id"]]
        for q in act_quests:
            project = by_project[q["id"]]
            add(f"| **{q['id']}** | {q['mission']} | {q['xp']} | {q['est']} |")
        add("")
        for q in act_quests:
            project = by_project[q["id"]]
            concepts = ", ".join(names[c] for c in project["concepts"])
            add("<details>")
            add(f"<summary><strong>{q['id']} — {project['title']}</strong> ({q['xp']} XP, {q['est']})</summary>")
            add("")
            add(f"**Mission.** {q['mission']}")
            add("")
            add(f"**Definition.** {project_link(project)}")
            add("")
            add(f"**Concepts forced.** {concepts}")
            add("")
            add(f"**Curse (shortcut ban).** {project['shortcut']}")
            add("")
            add(f"**Proof gate.** {project['proof']}")
            add("")
            add(f"**Loot.** {q['reward']}")
            add("")
            add("</details>")
            add("")
        boss = bosses[act["boss"]]
        add(f"### Boss {boss['id']} — {boss['name']} ({boss['xp']} XP)")
        add("")
        add(f"> {boss['brief']}")
        add("")
        add(f"**Gate.** All {len(act_quests)} quests in this act are proven.")
        add("")
        add(f"**Pass proof.** {boss['proof']}")
        add("")
        add(f"**Badge.** {boss['badge']}")
        add("")

    add("## Badges")
    add("")
    add("| Badge | Unlock |")
    add("| --- | --- |")
    conditions = {
        "quest-count": lambda v: f"Prove {v} quest(s)",
        "quest-ids": lambda v: "Prove " + ", ".join(v),
        "boss": lambda v: f"Clear boss {v}",
        "streak": lambda v: f"Log a {v}-day streak",
        "hours": lambda v: f"Log {v} hours",
    }
    for badge in campaign["badges"]:
        cond = badge["condition"]
        add(f"| **{badge['name']}** | {conditions[cond['type']](cond['value'])} |")
    add("")

    add("## The Vault")
    add("")
    add("Each act should leave one artifact a stranger can open:")
    add("")
    add("| Act | Artifact |")
    add("| --- | --- |")
    artifacts = {
        0: "A repo that installs and runs in one command.",
        1: "A notebook and a script that agree on a cleaned table.",
        2: "A model card and two numbers: baseline and held-out.",
        3: "A leak-proof pipeline and a slice table.",
        4: "A cost table, a calibration plot, and a time-aware split.",
        5: "A config, a hash, and a reproduced metric.",
        6: "A tested API, a JSONL log, and a drift response.",
        7: "The capstone: a system, a card, and a two-page defence.",
    }
    for act in acts:
        add(f"| {act['id']} | {artifacts.get(act['id'], '')} |")
    add("")
    add("## After this path")
    add("")
    add("The MLOps path is the natural sequel; the Data Science path is the natural sibling."
        " Do not start either until the capstone is shareable. Then pick up")
    add("[pathways/04-mlops-and-deployment.md](pathways/04-mlops-and-deployment.md) or")
    add("[pathways/02-data-science-and-analytics.md](pathways/02-data-science-and-analytics.md)")
    add("with the same proof-gate habit.")
    return "\n".join(out).rstrip() + "\n"


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    campaign, projects, concepts = load()
    errors = validate(campaign, projects, concepts)
    if errors:
        print(f"{len(errors)} error(s):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    quest_xp, boss_xp = xp_summary(campaign)
    print(
        f"ok: {len(campaign['quests'])} quests, {len(campaign['acts'])} acts, "
        f"{len(campaign['bosses'])} bosses, {len(campaign['badges'])} badges"
    )
    print(f"xp: {quest_xp} quest + {boss_xp} boss = {quest_xp + boss_xp} total")

    if check_only:
        return 0

    (ROOT / "ML-CAMPAIGN.md").write_text(render(campaign, projects, concepts), encoding="utf-8")
    print("wrote ML-CAMPAIGN.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
