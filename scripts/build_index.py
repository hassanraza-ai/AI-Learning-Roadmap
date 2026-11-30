#!/usr/bin/env python3
"""Validate the curriculum data and regenerate CONCEPTS.md and PROGRESS.md.

Usage:
    python3 scripts/build_index.py          # validate, then write the two docs
    python3 scripts/build_index.py --check  # validate only; exit 1 on any error

The YAML files are the source of truth:
    curriculum/concepts.yaml   one row per concept a learner can be asked for
    curriculum/projects.yaml   one row per catalog project, with the concept it
                               forces, a shortcut ban, and a proof gate

Editing rules:
    - A new concept must be forced by a project, or carry a `ladder` pointer.
    - A new project must use concepts that exist and must keep a proof gate.
    - Generated Markdown is overwritten; never edit CONCEPTS.md by hand.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONCEPTS = ROOT / "curriculum" / "concepts.yaml"
PROJECTS = ROOT / "curriculum" / "projects.yaml"
CATALOG = ROOT / "PROJECTS.md"

LEVELS = {"beginner", "intermediate", "advanced"}
GROUP_ORDER = [
    "Foundations",
    "Classical ML",
    "Deep Learning",
    "LLM Applications",
    "Production",
    "Statistics & Decisions",
    "Research",
    "Ladder builds",
]


def slug(heading: str) -> str:
    """Approximate GitHub's heading anchor algorithm."""
    text = heading.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return text.replace(" ", "-")


def anchors_in(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    headings = re.findall(r"^#{1,6}\s+(.*)$", text, re.M)
    return {slug(h) for h in headings}


def load() -> tuple[list[dict], list[dict]]:
    concepts = yaml.safe_load(CONCEPTS.read_text(encoding="utf-8"))
    projects = yaml.safe_load(PROJECTS.read_text(encoding="utf-8"))
    return concepts, projects


def catalog_ids() -> list[str]:
    text = CATALOG.read_text(encoding="utf-8")
    return re.findall(r"^\|\s*\d+\s*\|\s*([SDMAOR]\d{2}|C\d)\s*\|", text, re.M)


def validate(concepts: list[dict], projects: list[dict]) -> list[str]:
    errors: list[str] = []
    concept_ids = [c["id"] for c in concepts]
    project_ids = [p["id"] for p in projects]

    for label, ids in (("concept", concept_ids), ("project", project_ids)):
        seen: set[str] = set()
        for i in ids:
            if i in seen:
                errors.append(f"duplicate {label} id: {i}")
            seen.add(i)

    for c in concepts:
        if c.get("group") not in GROUP_ORDER:
            errors.append(f"{c['id']}: unknown group {c.get('group')!r}")
        if c.get("level") not in LEVELS:
            errors.append(f"{c['id']}: unknown level {c.get('level')!r}")

    known = set(concept_ids)
    used: dict[str, list[str]] = {cid: [] for cid in concept_ids}
    for p in projects:
        if not p.get("concepts"):
            errors.append(f"{p['id']}: no concepts listed")
        if not p.get("proof"):
            errors.append(f"{p['id']}: no proof gate")
        if not p.get("shortcut"):
            errors.append(f"{p['id']}: no shortcut ban")
        for cid in p.get("concepts", []):
            if cid not in known:
                errors.append(f"{p['id']}: unknown concept {cid!r}")
            else:
                used[cid].append(p["id"])

    for c in concepts:
        ladder = c.get("ladder")
        if ladder:
            target = ROOT / ladder["file"]
            if not target.exists():
                errors.append(f"{c['id']}: ladder file missing {ladder['file']}")
            elif ladder["anchor"] not in anchors_in(target):
                errors.append(f"{c['id']}: ladder anchor missing {ladder['anchor']}")
        if not used[c["id"]] and not ladder:
            errors.append(f"{c['id']}: not forced by any project and has no ladder build")

    listed = catalog_ids()
    missing = set(listed) - set(project_ids)
    extra = set(project_ids) - set(listed)
    if missing:
        errors.append(f"PROJECTS.md ids not in projects.yaml: {sorted(missing)}")
    if extra:
        errors.append(f"projects.yaml ids not in PROJECTS.md: {sorted(extra)}")
    if listed != project_ids:
        if not missing and not extra:
            errors.append("project order in projects.yaml differs from PROJECTS.md")

    anchor_cache: dict[Path, set[str]] = {}
    for p in projects:
        path = ROOT / p["file"]
        if not path.exists():
            errors.append(f"{p['id']}: file missing {p['file']}")
            continue
        cache = anchor_cache.setdefault(path, anchors_in(path))
        if p["anchor"] not in cache:
            errors.append(f"{p['id']}: anchor missing {p['file']}#{p['anchor']}")

    return errors


def link(p: dict) -> str:
    return f"[{p['id']}]({p['file']}#{p['anchor']})"


def render_concepts(concepts: list[dict], projects: list[dict]) -> str:
    by_concept: dict[str, list[dict]] = {}
    for p in projects:
        for cid in p["concepts"]:
            by_concept.setdefault(cid, []).append(p)

    out: list[str] = []
    add = out.append
    add("# Concept to project index")
    add("")
    add("> **Generated file.** Built from [`curriculum/concepts.yaml`](curriculum/concepts.yaml) and")
    add("> [`curriculum/projects.yaml`](curriculum/projects.yaml) by `scripts/build_index.py`.")
    add("> Edit the YAML, then rerun `python3 scripts/build_index.py`. Do not edit this page by hand.")
    add("")
    add("This page answers one question: **a topic is required of me, which project forces me to use it?**")
    add("")
    add("Every row names the concept, the project that cannot be finished without it, and the")
    add("shortcut ban that stops a library call from standing in for understanding. The proof gate is")
    add("pass/fail, so you can tell the difference between \"I read about it\" and \"I used it\".")
    add("")
    add("Back to the [README](README.md). The game is [ML-CAMPAIGN.md](ML-CAMPAIGN.md);")
    add("the calendar is [CURATED-PATH.md](CURATED-PATH.md); the method is")
    add("[HOW-TO-LEARN.md](HOW-TO-LEARN.md); the full catalog is [PROJECTS.md](PROJECTS.md).")
    add("")
    add("## How to use it")
    add("")
    add("1. Find the concept you were asked for, or the one your last project exposed.")
    add("2. Open the linked project section and read its starter and core deliverables.")
    add("3. Obey the shortcut ban. That constraint is the lesson; the project is the vehicle.")
    add("4. Produce the proof gate before you tick the concept in [PROGRESS.md](PROGRESS.md).")
    add("5. Come back to the concept on a different dataset at day 3, day 10, and day 30.")
    add("")
    add("## Coverage")
    add("")
    groups: dict[str, list[dict]] = {g: [] for g in GROUP_ORDER}
    for c in concepts:
        groups[c["group"]].append(c)

    add("| Group | Concepts | Catalog projects |")
    add("| --- | ---: | ---: |")
    for g in GROUP_ORDER:
        cs = groups[g]
        if not cs:
            continue
        touched = {p["id"] for c in cs for p in by_concept.get(c["id"], [])}
        add(f"| {g} | {len(cs)} | {len(touched) or '—'} |")
    add(f"| **Total** | **{len(concepts)}** | **{len(projects)}** |")
    add("")

    for g in GROUP_ORDER:
        cs = groups[g]
        if not cs:
            continue
        add(f"## {g}")
        add("")
        add("| Concept | Level | Forced by |")
        add("| --- | --- | --- |")
        for c in cs:
            refs = ", ".join(link(p) for p in by_concept.get(c["id"], []))
            if c.get("ladder") and not refs:
                ladder = c["ladder"]
                refs = f"[ladder build]({ladder['file']}#{ladder['anchor']})"
            add(f"| **{c['name']}** — {c['why']} | {c['level']} | {refs} |")
        add("")

    add("## Project gates")
    add("")
    add("Each gate is the minimum evidence that the project was done, not browsed. If you cannot")
    add("produce it, the project is not finished.")
    add("")
    blocks = [
        ("Shared fundamentals", "S"),
        ("Machine Learning Engineering", "M"),
        ("Data Science and Analytics", "D"),
        ("Deep Learning / AI Engineering", "A"),
        ("MLOps and Deployment", "O"),
        ("AI Research", "R"),
        ("Capstones", "C"),
    ]
    for title, prefix in blocks:
        group = [p for p in projects if re.match(rf"^{prefix}\d", p["id"])]
        if not group:
            continue
        add(f"### {title}")
        add("")
        for p in group:
            names = {c["id"]: c["name"] for c in concepts}
            add(f"**{p['id']} — {p['title']}** · [definition]({p['file']}#{p['anchor']})")
            add("")
            add(f"- **Concepts:** {', '.join(names[c] for c in p['concepts'])}")
            add(f"- **Shortcut ban:** {p['shortcut']}")
            add(f"- **Proof gate:** {p['proof']}")
            add("")
    return "\n".join(out).rstrip() + "\n"


def render_progress(concepts: list[dict], projects: list[dict]) -> str:
    by_concept: dict[str, list[dict]] = {}
    for p in projects:
        for cid in p["concepts"]:
            by_concept.setdefault(cid, []).append(p)

    out: list[str] = []
    add = out.append
    add("# Progress")
    add("")
    add("> **Generated file.** Rerun `python3 scripts/build_index.py` after editing the YAML.")
    add("> Tick a box only when you can produce the project's proof gate from")
    add("> [CONCEPTS.md](CONCEPTS.md#project-gates) without notes.")
    add(">")
    add("> Playing [the ML campaign](ML-CAMPAIGN.md)? The campaign save file is the")
    add("> authoritative XP record; this page is the mastery record.")
    add("")
    add("A tick means **you can do it again on a different dataset**, not that you finished a")
    add("notebook once. The review column is for the day 3 / 10 / 30 re-test.")
    add("")
    add("## Concept checklist")
    add("")
    groups: dict[str, list[dict]] = {g: [] for g in GROUP_ORDER}
    for c in concepts:
        groups[c["group"]].append(c)
    for g in GROUP_ORDER:
        cs = groups[g]
        if not cs:
            continue
        add(f"### {g}")
        add("")
        for c in cs:
            refs = ", ".join(p["id"] for p in by_concept.get(c["id"], []))
            if c.get("ladder") and not refs:
                refs = "ladder build"
            add(f"- [ ] **{c['name']}** (`{c['id']}`) — {refs}")
            add("  - [ ] day 3 re-test · [ ] day 10 · [ ] day 30 on a new dataset")
        add("")
    add("## Habits")
    add("")
    add("- [ ] Every shipped project has a README, a free run path, and a limits/ethics note")
    add("- [ ] I keep a baseline number for every model I report")
    add("- [ ] I write one \"what would falsify this\" paragraph before reporting a score")
    add("- [ ] I can explain my last project's metric, baseline, and failure modes without notes")
    return "\n".join(out).rstrip() + "\n"


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    concepts, projects = load()
    errors = validate(concepts, projects)
    if errors:
        print(f"{len(errors)} error(s):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    covered = sum(1 for c in concepts if any(c["id"] in p["concepts"] for p in projects))
    print(f"ok: {len(concepts)} concepts, {len(projects)} projects, {covered} master-keyed to a project")
    ladder = [c["id"] for c in concepts if c.get("ladder") and not any(c["id"] in p["concepts"] for p in projects)]
    if ladder:
        print(f"ladder-only concepts: {', '.join(ladder)}")

    if check_only:
        return 0

    (ROOT / "CONCEPTS.md").write_text(render_concepts(concepts, projects), encoding="utf-8")
    (ROOT / "PROGRESS.md").write_text(render_progress(concepts, projects), encoding="utf-8")
    print("wrote CONCEPTS.md and PROGRESS.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
