#!/usr/bin/env python3
"""The Gradient Descent: a save-file CLI for the ML Engineering campaign.

Commands:
    status                 rank, XP, act progress, streak, next quest
    next                   the one quest to start now
    quest ID               full quest card, curse, and proof gate
    complete ID --proof S  prove a quest and bank its XP
    boss ID --proof S      clear an act review
    log --hours H          log a work session and keep the streak alive
    badges                 all badges, earned or locked
    ranks                  the rank ladder
    journal                write game/JOURNAL.md from the save
    reset --confirm        wipe the save and start over

Options:
    --home PATH            operate on a copy of the repo (used by tests)

The save file is game/save.yaml. XP is always recomputed from the quests and
bosses in the save, so it cannot be edited upward by hand without a proof.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
BAD_WORDS = {"done", "ok", "okay", "yes", "no", "n/a", "na", "todo", "test", "asdf", "x"}


# ---------------------------------------------------------------- data loading


def load_campaign(home: Path) -> tuple[dict, dict, list[dict]]:
    campaign = yaml.safe_load((home / "game" / "quests.yaml").read_text(encoding="utf-8"))
    projects = yaml.safe_load((home / "curriculum" / "projects.yaml").read_text(encoding="utf-8"))
    concepts = yaml.safe_load((home / "curriculum" / "concepts.yaml").read_text(encoding="utf-8"))
    return campaign, {p["id"]: p for p in projects}, {c["id"]: c for c in concepts}


def default_save(campaign: dict) -> dict:
    return {
        "version": 1,
        "player": {
            "name": "Hassan",
            "path": campaign["campaign"]["path"],
            "started": date.today().isoformat(),
        },
        "quests": {},
        "bosses": {},
        "badges": [],
        "streak": {"current": 0, "best": 0, "last_day": None},
        "hours": 0.0,
        "xp": 0,
        "log": [],
    }


def save_path(home: Path) -> Path:
    return home / "game" / "save.yaml"


def load_save(home: Path, campaign: dict) -> dict:
    path = save_path(home)
    if not path.exists():
        state = default_save(campaign)
        write_save(home, state)
        return state
    state = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    base = default_save(campaign)
    for key, value in base.items():
        state.setdefault(key, value)
    for key, value in base["player"].items():
        state["player"].setdefault(key, value)
    for key, value in base["streak"].items():
        state["streak"].setdefault(key, value)
    return state


def write_save(home: Path, state: dict) -> None:
    path = save_path(home)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".yaml.tmp")
    tmp.write_text(yaml.safe_dump(state, sort_keys=False, allow_unicode=True), encoding="utf-8")
    os.replace(tmp, path)


# ------------------------------------------------------------------- game math


def total_xp(state: dict, campaign: dict) -> int:
    quests = {q["id"]: q["xp"] for q in campaign["quests"]}
    bosses = {b["id"]: b["xp"] for b in campaign["bosses"]}
    xp = sum(quests.get(q, 0) for q in state["quests"])
    xp += sum(bosses.get(b, 0) for b in state["bosses"])
    return xp


def rank_for(xp: int, campaign: dict) -> tuple[dict, dict | None]:
    current = campaign["ranks"][0]
    nxt = None
    for rank in campaign["ranks"]:
        if xp >= rank["xp"]:
            current = rank
        elif nxt is None:
            nxt = rank
    return current, nxt


def quest_done(state: dict, qid: str) -> bool:
    return qid in state["quests"]


def quest_available(state: dict, quest: dict) -> bool:
    return all(quest_done(state, req) for req in quest.get("requires", []))


def next_quest(state: dict, campaign: dict) -> dict | None:
    for quest in campaign["quests"]:
        if not quest_done(state, quest["id"]) and quest_available(state, quest):
            return quest
    return None


def pending_boss(state: dict, campaign: dict) -> dict | None:
    for act in campaign["acts"]:
        boss = next(b for b in campaign["bosses"] if b["id"] == act["boss"])
        if boss["id"] in state["bosses"]:
            continue
        act_quests = [q for q in campaign["quests"] if q["act"] == act["id"]]
        if act_quests and all(quest_done(state, q["id"]) for q in act_quests):
            return boss
    return None


def validate_proof(proof: str | None) -> str | None:
    text = (proof or "").strip()
    if len(text) < 12:
        return "proof must be at least 12 characters, not a placeholder"
    if text.lower() in BAD_WORDS:
        return f"{text!r} is a placeholder, not a proof"
    if len(text.split()) < 3:
        return "proof needs at least three words: what you ran and what it produced"
    return None


def touch_streak(state: dict, day: str) -> None:
    last = state["streak"]["last_day"]
    if last == day:
        return
    if last is None:
        current = 1
    else:
        delta = (date.fromisoformat(day) - date.fromisoformat(last)).days
        if delta <= 0:
            return
        current = state["streak"]["current"] + 1 if delta == 1 else 1
    state["streak"]["current"] = current
    state["streak"]["best"] = max(state["streak"]["best"], current)
    state["streak"]["last_day"] = day


def earned_badges(state: dict, campaign: dict) -> list[str]:
    done = set(state["quests"])
    bosses = set(state["bosses"])
    xp = total_xp(state, campaign)
    earned: list[str] = []
    for badge in campaign["badges"]:
        cond = badge["condition"]
        kind, value = cond["type"], cond["value"]
        ok = False
        if kind == "quest-count":
            ok = len(done) >= value
        elif kind == "quest-ids":
            ok = all(q in done for q in value)
        elif kind == "boss":
            ok = value in bosses
        elif kind == "streak":
            ok = state["streak"]["best"] >= value
        elif kind == "hours":
            ok = state["hours"] >= value
        elif kind == "xp":
            ok = xp >= value
        if ok:
            earned.append(badge["id"])
    return earned


def sync_badges(state: dict, campaign: dict) -> list[str]:
    have = set(state["badges"])
    new = [b for b in earned_badges(state, campaign) if b not in have]
    if new:
        state["badges"].extend(new)
    return new


def badge_name(campaign: dict, bid: str) -> str:
    return next(b["name"] for b in campaign["badges"] if b["id"] == bid)


def meter(value: int, ceiling: int, width: int = 24) -> str:
    if ceiling <= 0:
        return "[" + "-" * width + "]"
    filled = min(width, max(0, round(width * value / ceiling)))
    return "[" + "#" * filled + "." * (width - filled) + "]"


# ------------------------------------------------------------------- rendering


def quest_card(quest: dict, project: dict, concepts: dict) -> str:
    names = ", ".join(concepts[c]["name"] for c in project["concepts"])
    return "\n".join(
        [
            f"{quest['id']} — {project['title']}  ({quest['xp']} XP, {quest['est']})",
            f"  mission : {quest['mission']}",
            f"  concepts: {names}",
            f"  curse   : {project['shortcut']}",
            f"  proof   : {project['proof']}",
            f"  loot    : {quest['reward']}",
            f"  source  : {project['file']}#{project['anchor']}",
        ]
    )


def cmd_status(state: dict, campaign: dict, projects: dict, concepts: dict) -> str:
    xp = total_xp(state, campaign)
    rank, nxt = rank_for(xp, campaign)
    lines = [
        f"{campaign['campaign']['title']} — {state['player']['path']}",
        f"Player  : {state['player']['name']}   started {state['player']['started']}",
        f"Rank    : {rank['title']}   {xp} XP",
    ]
    if nxt:
        lines.append(f"Next    : {nxt['title']} at {nxt['xp']} XP")
        lines.append(f"          {meter(xp - rank['xp'], nxt['xp'] - rank['xp'])} {xp - rank['xp']}/{nxt['xp'] - rank['xp']}")
    else:
        lines.append("Next    : none. The ladder is complete.")
    lines.append(f"Streak  : {state['streak']['current']} day(s) (best {state['streak']['best']})")
    lines.append(f"Hours   : {state['hours']:.1f}")
    lines.append(f"Badges  : {len(state['badges'])}/{len(campaign['badges'])}")
    lines.append("")

    upcoming = next_quest(state, campaign)
    boss = pending_boss(state, campaign)
    focus_act = boss["act"] if boss else (upcoming["act"] if upcoming else None)

    for act in campaign["acts"]:
        act_quests = [q for q in campaign["quests"] if q["act"] == act["id"]]
        done = sum(1 for q in act_quests if quest_done(state, q["id"]))
        boss_entry = next(b for b in campaign["bosses"] if b["id"] == act["boss"])
        boss_mark = "cleared" if boss_entry["id"] in state["bosses"] else "pending"
        marker = ">" if act["id"] == focus_act else " "
        lines.append(f" {marker} Act {act['id']} {act['name']:<16} {done}/{len(act_quests)} quests  boss {boss_mark}")
    lines.append("")

    if boss:
        lines.append(f"Ready   : boss {boss['id']} — {boss['name']} ({boss['xp']} XP)")
        lines.append(f"          python3 scripts/game.py boss {boss['id']} --proof \"...\"")
    elif upcoming:
        lines.append(f"Next up : {upcoming['id']} — {projects[upcoming['id']]['title']} ({upcoming['xp']} XP)")
        lines.append(f"          python3 scripts/game.py quest {upcoming['id']}")
    else:
        lines.append("Campaign complete. Write the retrospective and ship the Vault.")
    return "\n".join(lines)


def cmd_next(state: dict, campaign: dict, projects: dict) -> str:
    boss = pending_boss(state, campaign)
    if boss:
        return (
            f"Boss {boss['id']} — {boss['name']} ({boss['xp']} XP) is unlocked.\n"
            f"{boss['brief']}\n\n"
            f"Pass proof: {boss['proof']}\n"
            f"Run: python3 scripts/game.py boss {boss['id']} --proof \"...\""
        )
    quest = next_quest(state, campaign)
    if not quest:
        return "Nothing left. The campaign is complete; write the retrospective."
    project = projects[quest["id"]]
    return "\n".join(
        [
            f"Next: {quest['id']} — {project['title']} ({quest['xp']} XP, {quest['est']})",
            f"Mission: {quest['mission']}",
            f"Curse  : {project['shortcut']}",
            f"Proof  : {project['proof']}",
            f"Run    : python3 scripts/game.py quest {quest['id']}",
        ]
    )


def cmd_quest(qid: str, campaign: dict, projects: dict, concepts: dict) -> str:
    if qid not in projects:
        raise SystemExit(f"unknown quest {qid}; see ML-CAMPAIGN.md")
    quest = next(q for q in campaign["quests"] if q["id"] == qid)
    return quest_card(quest, projects[qid], concepts)


def cmd_complete(args: argparse.Namespace, state: dict, campaign: dict, projects: dict, concepts: dict) -> str:
    qid = args.id.upper()
    quest = next((q for q in campaign["quests"] if q["id"] == qid), None)
    if quest is None:
        raise SystemExit(f"{qid} is not a quest on the ML path")
    if quest_done(state, qid):
        raise SystemExit(f"{qid} is already proven")
    missing = [r for r in quest["requires"] if not quest_done(state, r)]
    if missing:
        raise SystemExit(f"{qid} is locked. Prove {', '.join(missing)} first.")
    error = validate_proof(args.proof)
    if error:
        raise SystemExit(error)

    before = rank_for(total_xp(state, campaign), campaign)[0]["title"]
    today = date.today().isoformat()
    state["quests"][qid] = {"completed": today, "proof": args.proof.strip()}
    touch_streak(state, today)
    new_badges = sync_badges(state, campaign)
    xp = total_xp(state, campaign)
    state["xp"] = xp
    after, nxt = rank_for(xp, campaign)

    lines = [f"+{quest['xp']} XP  {qid} — {projects[qid]['title']}  (total {xp})"]
    if after["title"] != before:
        lines.append(f"RANK UP: {after['title']}")
    for bid in new_badges:
        lines.append(f"BADGE: {badge_name(campaign, bid)}")
    write_save(ROOT_HOME[0], state)
    lines.append("")
    lines.append(cmd_status(state, campaign, projects, concepts))
    return "\n".join(lines)


def cmd_boss(args: argparse.Namespace, state: dict, campaign: dict, projects: dict) -> str:
    bid = args.id.upper()
    boss = next((b for b in campaign["bosses"] if b["id"] == bid), None)
    if boss is None:
        raise SystemExit(f"{bid} is not a boss")
    if bid in state["bosses"]:
        raise SystemExit(f"{bid} is already cleared")
    act_quests = [q for q in campaign["quests"] if q["act"] == boss["act"]]
    missing = [q["id"] for q in act_quests if not quest_done(state, q["id"])]
    if missing:
        raise SystemExit(f"{bid} is locked. Prove {', '.join(missing)} first.")
    error = validate_proof(args.proof)
    if error:
        raise SystemExit(error)

    before = rank_for(total_xp(state, campaign), campaign)[0]["title"]
    today = date.today().isoformat()
    state["bosses"][bid] = {"cleared": today, "proof": args.proof.strip()}
    touch_streak(state, today)
    new_badges = sync_badges(state, campaign)
    xp = total_xp(state, campaign)
    state["xp"] = xp
    after, _ = rank_for(xp, campaign)

    lines = [f"+{boss['xp']} XP  BOSS {bid} — {boss['name']} cleared  (total {xp})"]
    if after["title"] != before:
        lines.append(f"RANK UP: {after['title']}")
    for new in new_badges:
        lines.append(f"BADGE: {badge_name(campaign, new)}")
    write_save(ROOT_HOME[0], state)
    lines.append("")
    lines.append(cmd_status(state, campaign, projects, {}))
    return "\n".join(lines)


def cmd_log(args: argparse.Namespace, state: dict) -> str:
    if not (0 < args.hours <= 16):
        raise SystemExit("hours must be between 0 and 16 for one session")
    day = args.date or date.today().isoformat()
    try:
        date.fromisoformat(day)
    except ValueError:
        raise SystemExit(f"bad date {day!r}; use YYYY-MM-DD")
    state["hours"] = round(state["hours"] + args.hours, 2)
    state["log"].append({"date": day, "hours": args.hours, "note": (args.note or "").strip()})
    if day == date.today().isoformat():
        touch_streak(state, day)
    new_badges = sync_badges(state, campaign=STATE_CAMPAIGN[0])
    state["xp"] = total_xp(state, STATE_CAMPAIGN[0])
    write_save(ROOT_HOME[0], state)
    lines = [f"+{args.hours:g} h logged on {day} (total {state['hours']:g} h)"]
    lines.append(f"Streak: {state['streak']['current']} days")
    for bid in new_badges:
        lines.append(f"BADGE: {badge_name(STATE_CAMPAIGN[0], bid)}")
    return "\n".join(lines)


def cmd_badges(state: dict, campaign: dict) -> str:
    have = set(state["badges"])
    lines = [f"Badges {len(have)}/{len(campaign['badges'])}", ""]
    for badge in campaign["badges"]:
        mark = "[x]" if badge["id"] in have else "[ ]"
        lines.append(f"{mark} {badge['name']}")
    return "\n".join(lines)


def cmd_ranks(xp: int, campaign: dict) -> str:
    rank, _ = rank_for(xp, campaign)
    lines = ["Rank ladder", ""]
    for r in campaign["ranks"]:
        mark = "->" if r["title"] == rank["title"] else "  "
        lines.append(f"{mark} {r['xp']:>4}  {r['title']}")
    return "\n".join(lines)


def cmd_journal(home: Path, state: dict, campaign: dict, projects: dict) -> str:
    xp = total_xp(state, campaign)
    rank, _ = rank_for(xp, campaign)
    lines = [
        "# Campaign journal",
        "",
        f"**{state['player']['name']}** · {state['player']['path']}",
        f"Rank **{rank['title']}** · {xp} XP · {state['hours']:g} h logged",
        "",
        "## Proven quests",
        "",
        "| Quest | Project | Date | Proof |",
        "| --- | --- | --- | --- |",
    ]
    for q in campaign["quests"]:
        if q["id"] in state["quests"]:
            entry = state["quests"][q["id"]]
            proof = entry["proof"].replace("|", "\\|")
            lines.append(f"| {q['id']} | {projects[q['id']]['title']} | {entry['completed']} | {proof} |")
    lines += ["", "## Bosses", "", "| Boss | Name | Date | Proof |", "| --- | --- | --- | --- |"]
    for b in campaign["bosses"]:
        if b["id"] in state["bosses"]:
            entry = state["bosses"][b["id"]]
            lines.append(f"| {b['id']} | {b['name']} | {entry['cleared']} | {entry['proof'].replace('|', chr(92) + '|')} |")
    lines += ["", "## Sessions", "", "| Date | Hours | Note |", "| --- | ---: | --- |"]
    for entry in state["log"]:
        lines.append(f"| {entry['date']} | {entry['hours']:g} | {entry.get('note', '')} |")
    lines += ["", f"## Badges ({len(state['badges'])})", ""]
    for bid in state["badges"]:
        lines.append(f"- {badge_name(campaign, bid)}")
    path = home / "game" / "JOURNAL.md"
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return f"wrote {path.relative_to(home)}"


# ------------------------------------------------------------------------ main


ROOT_HOME: list[Path] = [ROOT]
STATE_CAMPAIGN: list[dict] = [{}]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="game.py", description="The Gradient Descent: ML Engineering campaign CLI")
    parser.add_argument("--home", default=str(ROOT), help="repo root to operate on (tests use a temp copy)")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("status", help="rank, XP, progress, next quest")
    p.add_argument("--json", action="store_true")

    sub.add_parser("next", help="the one quest to start now")
    p = sub.add_parser("quest", help="full quest card")
    p.add_argument("id")
    p = sub.add_parser("complete", help="prove a quest and bank its XP")
    p.add_argument("id")
    p.add_argument("--proof", required=True)
    p = sub.add_parser("boss", help="clear an act review")
    p.add_argument("id")
    p.add_argument("--proof", required=True)
    p = sub.add_parser("log", help="log a work session")
    p.add_argument("--hours", type=float, required=True)
    p.add_argument("--note", default="")
    p.add_argument("--date", default=None)
    sub.add_parser("badges", help="list badges")
    sub.add_parser("ranks", help="list ranks")
    sub.add_parser("journal", help="write game/JOURNAL.md")
    p = sub.add_parser("reset", help="wipe the save")
    p.add_argument("--confirm", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    home = Path(args.home).resolve()
    ROOT_HOME[0] = home
    campaign, projects, concepts = load_campaign(home)
    STATE_CAMPAIGN[0] = campaign
    state = load_save(home, campaign)
    if sync_badges(state, campaign):
        state["xp"] = total_xp(state, campaign)
        write_save(home, state)

    if args.command is None:
        parser.print_help()
        return 0
    if args.command == "status":
        if args.json:
            xp = total_xp(state, campaign)
            rank, nxt = rank_for(xp, campaign)
            print(json.dumps({
                "player": state["player"],
                "rank": rank["title"],
                "xp": xp,
                "next_rank": nxt["title"] if nxt else None,
                "quests_done": len(state["quests"]),
                "bosses_done": len(state["bosses"]),
                "streak": state["streak"],
                "hours": state["hours"],
                "badges": state["badges"],
            }, indent=2))
        else:
            print(cmd_status(state, campaign, projects, concepts))
    elif args.command == "next":
        print(cmd_next(state, campaign, projects))
    elif args.command == "quest":
        print(cmd_quest(args.id.upper(), campaign, projects, concepts))
    elif args.command == "complete":
        print(cmd_complete(args, state, campaign, projects, concepts))
    elif args.command == "boss":
        print(cmd_boss(args, state, campaign, projects))
    elif args.command == "log":
        print(cmd_log(args, state))
    elif args.command == "badges":
        print(cmd_badges(state, campaign))
    elif args.command == "ranks":
        print(cmd_ranks(total_xp(state, campaign), campaign))
    elif args.command == "journal":
        print(cmd_journal(home, state, campaign, projects))
    elif args.command == "reset":
        if not args.confirm:
            raise SystemExit("refusing to wipe progress without --confirm")
        write_save(home, default_save(campaign))
        print("save reset. The lab is clean.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
