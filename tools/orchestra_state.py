#!/usr/bin/env python3
"""Shared project state, dependency DAG, and file-lock coordinator for Development Orchestra."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def init_workspace(root: Path, goal_title: str) -> Path:
    orch = root / ".orchestra"
    orch.mkdir(parents=True, exist_ok=True)
    (orch / "GOAL.md").write_text(
        f"# Project Goal: {goal_title}\n\n"
        f"- **Created:** {_now()}\n"
        f"- **Owner:** @goal\n\n"
        "## Objectives\n\n1. Define measurable outcomes here.\n\n"
        "## Acceptance Criteria\n\n"
        "- [ ] `AC-01`: Core requirements implemented and verified.\n"
        "- [ ] `AC-02`: Automated QA suite passes (`@qa-tester`).\n"
        "- [ ] `AC-03`: Security audit passes with zero Critical/High blockers (`@security-auditor`).\n"
        "- [ ] `AC-04`: Code review approved (`@code-reviewer`) and final `@goal` sign-off recorded.\n\n"
        "## Out of Scope\n\n- Unrequested features not approved in this document.\n",
        encoding="utf-8",
    )
    (orch / "STATE.md").write_text(
        f"# Orchestra Runtime State\n\n"
        f"- **Phase:** initialization\n"
        f"- **Updated:** {_now()}\n"
        f"- **Active Coordinator:** @orchestrator\n\n"
        "## Decisions\n\n- Initialized shared orchestration state.\n",
        encoding="utf-8",
    )
    (orch / "TASKS.json").write_text(
        json.dumps({"project": goal_title, "updated_at": _now(), "tasks": []}, indent=2) + "\n",
        encoding="utf-8",
    )
    (orch / "LOCKS.json").write_text(
        json.dumps({"locks": {}}, indent=2) + "\n",
        encoding="utf-8",
    )
    (orch / "HANDOFFS.md").write_text(
        "# Agent Handoffs Log\n\n",
        encoding="utf-8",
    )
    return orch


def acquire_lock(root: Path, agent: str, paths: list[str]) -> tuple[bool, list[str]]:
    locks_file = root / ".orchestra" / "LOCKS.json"
    data = json.loads(locks_file.read_text(encoding="utf-8"))
    locks: dict[str, str] = data.get("locks", {})
    conflicts = [p for p in paths if p in locks and locks[p] != agent]
    if conflicts:
        return False, conflicts
    for p in paths:
        locks[p] = agent
    data["locks"] = locks
    locks_file.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return True, []


def release_lock(root: Path, agent: str, paths: list[str] | None = None) -> int:
    locks_file = root / ".orchestra" / "LOCKS.json"
    data = json.loads(locks_file.read_text(encoding="utf-8"))
    locks: dict[str, str] = data.get("locks", {})
    removed = 0
    for key in list(locks.keys()):
        if locks[key] == agent and (paths is None or key in paths):
            del locks[key]
            removed += 1
    data["locks"] = locks
    locks_file.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return removed


def ready_tasks(root: Path) -> list[dict]:
    tasks_file = root / ".orchestra" / "TASKS.json"
    tasks = json.loads(tasks_file.read_text(encoding="utf-8")).get("tasks", [])
    done_ids = {t["id"] for t in tasks if t.get("status") == "done"}
    return [
        t
        for t in tasks
        if t.get("status") == "pending"
        and all(dep in done_ids for dep in t.get("depends_on", []))
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage .orchestra/ shared state")
    parser.add_argument("--root", default=".", help="Target project directory")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Initialize .orchestra/ state")
    p_init.add_argument("--goal", required=True, help="Project goal title")

    p_lock = sub.add_parser("lock", help="Acquire file write locks for an agent")
    p_lock.add_argument("--agent", required=True)
    p_lock.add_argument("paths", nargs="+")

    p_unlock = sub.add_parser("unlock", help="Release file write locks for an agent")
    p_unlock.add_argument("--agent", required=True)
    p_unlock.add_argument("paths", nargs="*")

    sub.add_parser("ready", help="List ready tasks whose dependencies are done")

    args = parser.parse_args()
    root = Path(args.root).resolve()

    if args.cmd == "init":
        orch = init_workspace(root, args.goal)
        print(f"Initialized {orch}")
        return 0
    if args.cmd == "lock":
        ok, conflicts = acquire_lock(root, args.agent, args.paths)
        if not ok:
            print(f"LOCK_CONFLICT: {conflicts}")
            return 1
        print(f"Locked {len(args.paths)} path(s) for @{args.agent}")
        return 0
    if args.cmd == "unlock":
        removed = release_lock(root, args.agent, args.paths or None)
        print(f"Released {removed} lock(s) for @{args.agent}")
        return 0
    if args.cmd == "ready":
        print(json.dumps(ready_tasks(root), indent=2))
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
