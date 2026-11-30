#!/usr/bin/env python3
"""Validate competency targets and regenerate CURRICULUM.md.

Usage:
    python3 scripts/build_curriculum.py          # validate, then write the page
    python3 scripts/build_curriculum.py --check  # validate only; exit 1 on error

The blueprint has four layers:
    1. aim          who this is for and what they can do at the end
    2. competencies what ability, at what level, for which exit profile
    3. domains      the subject matter and its sequence (concepts.yaml)
    4. assessments  how we know it worked (proof gates, bosses, capstones)

This script owns layers 1 and 2, joins them to layers 3 and 4, and prints the
coverage heatmap and gap report so the claims are checkable rather than asserted.
"""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONCEPTS = ROOT / "curriculum" / "concepts.yaml"
PROJECTS = ROOT / "curriculum" / "projects.yaml"
COMPETENCIES = ROOT / "curriculum" / "competencies.yaml"
OUTPUT = ROOT / "CURRICULUM.md"

LEVEL_IDS = ["L0", "L1", "L2", "L3", "L4"]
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
RING_RULE = {
    "core": "L2 or better in every profile",
    "path": "L2 or better in at least one profile",
    "breadth": "no profile targets above L1",
}


def load() -> tuple[list[dict], list[dict], dict]:
    concepts = yaml.safe_load(CONCEPTS.read_text(encoding="utf-8"))
    projects = yaml.safe_load(PROJECTS.read_text(encoding="utf-8"))
    competencies = yaml.safe_load(COMPETENCIES.read_text(encoding="utf-8"))
    return concepts, projects, competencies


def lv(value: int) -> str:
    return "—" if value == 0 else f"L{value}"


def expand(profile: dict, concepts: list[dict], ids: set[str], errors: list[str]) -> dict[str, int]:
    """Turn group defaults plus overrides into a full concept -> level map."""
    out: dict[str, int] = {}
    defaults = profile.get("defaults") or {}
    for c in concepts:
        if c["group"] not in defaults:
            errors.append(f"{profile['id']}: no default for group {c['group']!r}")
            base = 0
        else:
            base = defaults[c["group"]]
            if not isinstance(base, int) or not 0 <= base <= 4:
                errors.append(f"{profile['id']}: default for {c['group']} is not 0..4")
                base = 0
        out[c["id"]] = base
    for cid, value in (profile.get("overrides") or {}).items():
        if cid not in ids:
            errors.append(f"{profile['id']}: override for unknown concept {cid!r}")
            continue
        if not isinstance(value, int) or not 0 <= value <= 4:
            errors.append(f"{profile['id']}: override {cid} is not 0..4")
            continue
        out[cid] = value
    return out


def ring_of(values: list[int]) -> str:
    if min(values) >= 2:
        return "core"
    if max(values) >= 2:
        return "path"
    return "breadth"


def validate(
    concepts: list[dict],
    projects: list[dict],
    competencies: dict,
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    ids = {c["id"] for c in concepts}

    if competencies.get("version") != 1:
        errors.append("competencies.yaml: version must be 1")

    levels = competencies.get("levels") or []
    if [item.get("id") for item in levels] != LEVEL_IDS:
        errors.append("competencies.yaml: levels must be exactly L0..L4 in order")
    for item in levels:
        for field in ("name", "evidence"):
            if not item.get(field):
                errors.append(f"level {item.get('id')}: missing {field}")

    profiles = competencies.get("profiles") or []
    if len(profiles) < 2:
        errors.append("competencies.yaml: at least two profiles are required")
    profile_ids = [p.get("id") for p in profiles]
    for pid in profile_ids:
        if profile_ids.count(pid) > 1:
            errors.append(f"duplicate profile id: {pid}")
    for p in profiles:
        for field in ("id", "name", "who", "exit", "evidence", "defaults"):
            if not p.get(field):
                errors.append(f"profile {p.get('id', '?')}: missing {field}")

    learned = {p["id"]: expand(p, concepts, ids, errors) for p in profiles if p.get("id")}

    groups = {c["group"] for c in concepts}
    unknown_groups = groups - set(GROUP_ORDER)
    if unknown_groups:
        errors.append(f"concepts.yaml: unknown groups {sorted(unknown_groups)}")
    empty = set(GROUP_ORDER) - groups
    if empty:
        warnings.append(f"no concepts in groups: {sorted(empty)}")

    learner = competencies.get("learner") or {}
    targets = learner.get("targets") or []
    if not targets:
        errors.append("learner.targets is empty")
    for t in targets:
        if t not in profile_ids:
            errors.append(f"learner target {t!r} is not a profile")
    if not learner.get("statement"):
        errors.append("learner.statement is missing")

    # Every concept is either targeted above L1 somewhere, or explicitly excluded.
    out_of_scope = competencies.get("out_of_scope") or []
    excluded: dict[str, str] = {}
    for item in out_of_scope:
        cid = item.get("id")
        if cid not in ids:
            errors.append(f"out_of_scope: unknown concept {cid!r}")
            continue
        if cid in excluded:
            errors.append(f"out_of_scope: duplicate {cid}")
        if not item.get("reason"):
            errors.append(f"out_of_scope: {cid} has no reason")
        excluded[cid] = item.get("reason", "")

    forced = {cid: [] for cid in ids}
    for p in projects:
        for cid in p.get("concepts", []):
            forced[cid].append(p["id"])

    decisions = competencies.get("gap_decisions") or {}
    for cid, item in decisions.items():
        if cid not in ids:
            errors.append(f"gap_decisions: unknown concept {cid!r}")
        if item.get("decision") not in {"add-project", "accept"}:
            errors.append(f"gap_decisions: {cid} must be add-project or accept")
        if not item.get("note"):
            warnings.append(f"gap_decisions: {cid} has no note")

    for c in concepts:
        values = [learned[pid][c["id"]] for pid in learned]
        top = max(values) if values else 0
        if top <= 1 and c["id"] not in excluded:
            errors.append(f"{c['id']}: reaches at most L{top} everywhere and is not in out_of_scope")
        if c["id"] in excluded and top > 1:
            errors.append(f"{c['id']}: is out of scope but {max(learned[p][c['id']] for p in learned)} > L1")
        if top >= 2 and not forced[c["id"]] and not c.get("ladder"):
            errors.append(f"{c['id']}: targeted at L{top} with no project and no ladder build")
        if top >= 2 and not forced[c["id"]] and c.get("ladder") and c["id"] not in decisions:
            warnings.append(f"{c['id']}: L{top} target rests on a ladder build with no gap decision")

    return errors, warnings


def build_matrix(concepts: list[dict], profiles: list[dict], learner: dict) -> dict:
    profile_ids = [p["id"] for p in profiles]
    learned = {
        p["id"]: expand(p, concepts, {c["id"] for c in concepts}, []) for p in profiles
    }
    targets = [t for t in learner.get("targets", []) if t in learned]
    matrix: dict[str, dict] = {}
    for c in concepts:
        values = [learned[pid][c["id"]] for pid in profile_ids]
        picked = [learned[t][c["id"]] for t in targets] or values
        matrix[c["id"]] = {
            "levels": dict(zip(profile_ids, values)),
            "target": max(picked),
            "ring": ring_of(values),
        }
    return {"learned": learned, "matrix": matrix}


def render(
    concepts: list[dict],
    projects: list[dict],
    competencies: dict,
    built: dict,
) -> str:
    profiles = competencies["profiles"]
    learner = competencies["learner"]
    out: list[str] = []
    add = out.append

    by_id = {c["id"]: c for c in concepts}
    matrix = built["matrix"]
    learned = built["learned"]
    targets = [t for t in learner["targets"] if t in learned]
    target_names = [next(p["name"] for p in profiles if p["id"] == t) for t in targets]

    forced: dict[str, list[str]] = {c["id"]: [] for c in concepts}
    for p in projects:
        for cid in p.get("concepts", []):
            forced[cid].append(p["id"])

    ring_counts = {"core": 0, "path": 0, "breadth": 0}
    for row in matrix.values():
        ring_counts[row["ring"]] += 1

    add("# Curriculum blueprint")
    add("")
    add("> **Generated file.** Built from [`curriculum/competencies.yaml`](curriculum/competencies.yaml),")
    add("> [`curriculum/concepts.yaml`](curriculum/concepts.yaml), and")
    add("> [`curriculum/projects.yaml`](curriculum/projects.yaml) by `scripts/build_curriculum.py`.")
    add("> Edit the YAML, then rerun `python3 scripts/build_curriculum.py`. Do not edit this page by hand.")
    add("")
    add("The project catalog answers *what do I build?* This page answers the two questions above it:")
    add("**who is this for, and how good does each concept have to be?** The catalog is layer 3. The")
    add("proof gates, bosses, and capstones are layer 4. Layers 1 and 2 live here, so the sequence")
    add("below is derived from an aim instead of being a pile of projects with good intentions.")
    add("")
    add("[PROJECTS.md](PROJECTS.md) is the catalog, [CONCEPTS.md](CONCEPTS.md) is the lookup,")
    add("[ML-CAMPAIGN.md](ML-CAMPAIGN.md) is the playable ML path, and [PROGRESS.md](PROGRESS.md)")
    add("is the mastery tracker.")
    add("")

    add("## The aim")
    add("")
    add("Build people who can **ship an evaluated ML system** and **defend why it works**, not people who")
    add("have watched a curriculum. Three exit profiles share one floor; the learner below takes two of")
    add("them at once, which is deliberate and expensive.")
    add("")
    add("| Profile | Who it is for | Exit state | Evidence |")
    add("| --- | --- | --- | --- |")
    for p in profiles:
        one_line = " ".join(p["exit"].split())
        add(f"| **{p['name']}** | {p['who']} | {one_line} | {p['evidence']} |")
    add("")
    add("The profiles are not ranks. A senior engineer borrows the analyst's uncertainty discipline and")
    add("the researcher's reproduction habit; the profile names the *centre of gravity* of the work, not")
    add("the only work allowed.")
    add("")

    add("## The five levels")
    add("")
    add("Difficulty is not mastery. A concept can be hard to learn and only need recognition, or easy to")
    add("learn and need to be defensible under challenge. Targets use mastery levels.")
    add("")
    add("| Level | Name | Evidence that counts in this repo |")
    add("| --- | --- | --- |")
    for item in competencies["levels"]:
        add(f"| **{item['id']}** | {item['name']} | {item['evidence']} |")
    add("")

    add("## Your target")
    add("")
    add("**" + learner["name"] + "** · " + " + ".join(target_names))
    add("")
    for line in " ".join(learner["statement"].split()).split(". "):
        if line.strip():
            add("> " + line.strip().rstrip(".") + ".")
    add("")
    if learner.get("warning"):
        add("> **The cost.** " + " ".join(learner["warning"].split()))
    add("")

    add("| Measure | Value |")
    add("| --- | ---: |")
    add(f"| Concepts in the registry | {len(concepts)} |")
    add(f"| Core (every profile at L2+) | {ring_counts['core']} |")
    add(f"| Path (at least one profile at L2+) | {ring_counts['path']} |")
    add(f"| Breadth (no profile above L1) | {ring_counts['breadth']} |")
    for pid in targets:
        name = next(p["name"] for p in profiles if p["id"] == pid)
        vals = list(learned[pid].values())
        add(f"| {name} targets at L3+ | {sum(1 for v in vals if v >= 3)} |")
        add(f"| {name} targets at L4 | {sum(1 for v in vals if v == 4)} |")
    add("")

    add("## The three rings")
    add("")
    add("Rings are **derived**, not assigned by hand: change a target and the ring moves. That is the")
    add("point. A concept cannot be quietly promoted to \"core\" by editing a heading.")
    add("")
    add("| Ring | Rule | Concepts | What to do with it |")
    add("| --- | --- | ---: | --- |")
    add(f"| **Core** | {RING_RULE['core']} | {ring_counts['core']} | Required before any pathway. This is the shared floor. |")
    add(f"| **Path** | {RING_RULE['path']} | {ring_counts['path']} | Required by the profile(s) that name it, elective for the rest. |")
    add(f"| **Breadth** | {RING_RULE['breadth']} | {ring_counts['breadth']} | Explicitly out of scope for now; listed with a reason. |")
    add("")

    add("## Shared floor")
    add("")
    add("Every profile reaches **L2** on these. If the floor is not solid, no pathway above it is real.")
    add("")
    core = [c for c in concepts if matrix[c["id"]]["ring"] == "core"]
    for g in GROUP_ORDER:
        group = [c for c in core if c["group"] == g]
        if group:
            add(f"- **{g}:** " + ", ".join(c["name"] for c in group))
    add("")

    add("## Coverage by domain")
    add("")
    add("`L3+` counts concepts the profile must be able to design and defend, not just apply.")
    add("")
    add("| Domain | Concepts | " + " | ".join(f"{p['name']} L3+" for p in profiles) + " | Core | Path | Breadth |")
    add("| --- | ---: | " + " | ".join("---:" for _ in profiles) + " | ---: | ---: | ---: |")
    for g in GROUP_ORDER:
        group = [c for c in concepts if c["group"] == g]
        if not group:
            continue
        core_n = sum(1 for c in group if matrix[c["id"]]["ring"] == "core")
        path_n = sum(1 for c in group if matrix[c["id"]]["ring"] == "path")
        breadth_n = sum(1 for c in group if matrix[c["id"]]["ring"] == "breadth")
        depth = " | ".join(
            str(sum(1 for c in group if learned[p["id"]][c["id"]] >= 3)) for p in profiles
        )
        add(f"| {g} | {len(group)} | {depth} | {core_n} | {path_n} | {breadth_n} |")
    totals = " | ".join(
        f"**{sum(1 for c in concepts if learned[p['id']][c['id']] >= 3)}**" for p in profiles
    )
    add(f"| **Total** | **{len(concepts)}** | {totals} | **{ring_counts['core']}** | **{ring_counts['path']}** | **{ring_counts['breadth']}** |")
    add("")

    add("## The full matrix")
    add("")
    add("Empty cell (`—`) means L0: recognize only, not a target. Read a row as: *how deep does each")
    add("profile need this, and what forces it?*")
    add("")
    for g in GROUP_ORDER:
        group = [c for c in concepts if c["group"] == g]
        if not group:
            continue
        add(f"### {g}")
        add("")
        header = "| Concept | " + " | ".join(p["name"] for p in profiles) + " | Your target | Ring | Forced by |"
        add(header)
        add("| --- | " + " | ".join("---:" for _ in profiles) + " | ---: | --- | --- |")
        for c in group:
            row = matrix[c["id"]]
            cells = " | ".join(lv(row["levels"][p["id"]]) for p in profiles)
            refs = forced[c["id"]]
            if refs:
                shown = ", ".join(refs[:3]) + (f" +{len(refs) - 3}" if len(refs) > 3 else "")
            elif c.get("ladder"):
                shown = "ladder"
            else:
                shown = "—"
            add(f"| **{c['name']}** | {cells} | **{lv(row['target'])}** | {row['ring']} | {shown} |")
        add("")

    add("## Assessment map")
    add("")
    add("A target level is meaningless unless something can test it. Each level already has a home in")
    add("this repo; the matrix above says which concepts must reach it.")
    add("")
    add("| Level | Assessment | Where it lives |")
    add("| --- | --- | --- |")
    add("| **L1** | Reproduce a worked example | The quest's starter deliverable |")
    add("| **L2** | Project proof gate on held-out data | [CONCEPTS.md project gates](CONCEPTS.md#project-gates) |")
    add("| **L3** | Boss review: choose, justify, answer \"why not X?\" | [ML-CAMPAIGN.md](ML-CAMPAIGN.md) bosses, or a peer review |")
    add("| **L4** | Reproduction with error bars, one ablation, a write-up | [PROJECTS.md](PROJECTS.md) capstone, plus a public write-up |")
    add("")

    add("## Gap report")
    add("")
    add("Generated from the same data. A gap is either filled or named; it is never left implicit.")
    add("")

    add("### Concepts with no catalog project")
    add("")
    ladder_only = [
        c for c in concepts
        if matrix[c["id"]]["target"] >= 2 and not forced[c["id"]] and c.get("ladder")
    ]
    if ladder_only:
        decisions = competencies.get("gap_decisions") or {}
        add("These are targeted above L2 but only a ladder build forces them. Each one carries a")
        add("decision: **add-project** is backlog for the catalog, **accept** means the ladder build is")
        add("genuinely enough for this profile. Silence would be a warning.")
        add("")
        add("| Concept | Your target | Ladder build | Decision | Note |")
        add("| --- | ---: | --- | --- | --- |")
        for c in ladder_only:
            entry = decisions.get(c["id"], {})
            decision = entry.get("decision", "undecided")
            note = " ".join(entry.get("note", "").split()) or "—"
            add(f"| {c['name']} | {lv(matrix[c['id']]['target'])} | [{c['ladder']['file']}#{c['ladder']['anchor']}]({c['ladder']['file']}#{c['ladder']['anchor']}) | {decision} | {note} |")
        add("")
    else:
        add("None. Every target above L2 has a catalog project behind it.")
        add("")

    add("### Explicitly out of scope")
    add("")
    excluded = competencies.get("out_of_scope") or []
    if excluded:
        add("| Concept | Highest target | Reason |")
        add("| --- | ---: | --- |")
        for item in excluded:
            cid = item["id"]
            add(f"| {by_id[cid]['name']} | {lv(matrix[cid]['target'])} | {' '.join(item['reason'].split())} |")
        add("")
    else:
        add("None. Every concept is targeted by at least one profile at L2 or above.")
        add("")

    add("### Dual-track divergence")
    add("")
    add("The concepts where the selected profiles disagree by two levels or more. These are the ones")
    add("that make a dual track expensive, and the ones most likely to be faked by reading.")
    add("")
    divergences = []
    for a, b in itertools.combinations(targets, 2):
        for c in concepts:
            gap = abs(learned[a][c["id"]] - learned[b][c["id"]])
            if gap >= 2:
                divergences.append((gap, c, a, b))
    divergences.sort(key=lambda row: (-row[0], row[1]["id"]))
    if divergences:
        name = {p["id"]: p["name"] for p in profiles}
        add("| Concept | " + " | ".join(name[p] for p in targets) + " | Gap | Where the depth sits |")
        add("| --- | " + " | ".join("---:" for _ in targets) + " | ---: | --- |")
        for gap, c, a, b in divergences:
            va, vb = learned[a][c["id"]], learned[b][c["id"]]
            deeper = name[a] if va > vb else name[b]
            cells = " | ".join(lv(learned[p][c["id"]]) for p in targets)
            add(f"| {c['name']} | {cells} | {gap} | {deeper} |")
        add("")
    else:
        add("None. The selected profiles agree within one level everywhere.")
        add("")

    add("### L4 targets")
    add("")
    add("L4 is the only level a capstone cannot fake, because it requires improving on a reference, not")
    add("reproducing one. Each needs a public artefact with an honest limits section.")
    add("")
    for pid in targets:
        l4 = [c for c in concepts if learned[pid][c["id"]] == 4]
        if l4:
            add(f"- **{next(p['name'] for p in profiles if p['id'] == pid)}:** " + ", ".join(c["name"] for c in l4))
    add("")

    add("## How this drives the catalog")
    add("")
    add("1. **Core first.** The shared floor comes before any pathway; it is the part every profile needs.")
    add("2. **Path by profile.** A pathway is the set of concepts where that profile is the ceiling. You are")
    add("   not expected to finish another profile's path.")
    add("3. **Breadth last, and labelled.** Electives appear after the capstone. An out-of-scope concept is")
    add("   a decision, not an omission.")
    add("4. **Assess at the target level.** An L3 target needs a boss or review, not another project. If the")
    add("   assessment does not exist, lower the target or add the assessment.")
    add("")
    add("## Editing rules")
    add("")
    add("- Change a group default only when the whole domain moves; otherwise use an override.")
    add("- Raising a target above L2 is a promise that an assessment exists. The checker cannot verify")
    add("  that, so the boss and capstone pages must.")
    add("- Removing a concept from every profile means adding it to `out_of_scope` with a reason, or the")
    add("  build fails.")
    add("- Never edit this page. Edit `competencies.yaml` and rerun the script.")
    add("")
    add("## Links")
    add("")
    add("- [README](README.md) · [PROJECTS.md](PROJECTS.md) · [CONCEPTS.md](CONCEPTS.md)")
    add("- [ML-CAMPAIGN.md](ML-CAMPAIGN.md) · [CURATED-PATH.md](CURATED-PATH.md) · [HOW-TO-LEARN.md](HOW-TO-LEARN.md)")
    add("- [PROGRESS.md](PROGRESS.md) · [LEARNING-LEVELS.md](LEARNING-LEVELS.md)")
    return "\n".join(out).rstrip() + "\n"


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    concepts, projects, competencies = load()
    errors, warnings = validate(concepts, projects, competencies)
    for w in warnings:
        print(f"warning: {w}", file=sys.stderr)
    if errors:
        print(f"{len(errors)} error(s):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    built = build_matrix(concepts, competencies["profiles"], competencies["learner"])
    rings = {"core": 0, "path": 0, "breadth": 0}
    for row in built["matrix"].values():
        rings[row["ring"]] += 1
    targets = competencies["learner"]["targets"]
    print(
        f"ok: {len(competencies['profiles'])} profiles, {len(concepts)} concepts, "
        f"core {rings['core']} / path {rings['path']} / breadth {rings['breadth']}"
    )
    print(f"learner targets: {', '.join(targets)}")

    if check_only:
        return 0

    OUTPUT.write_text(render(concepts, projects, competencies, built), encoding="utf-8")
    print("wrote CURRICULUM.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
