#!/usr/bin/env python3
"""Export Development Orchestra for Claude Code, OpenCode, Codex CLI, Cursor, Gemini CLI, and GitHub Copilot."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SHARED_RULES = """# Development Orchestra — Multi-Agent Engineering Rules

1. **Goal Gate Mandatory:** Start every new project with `@goal` defining measurable acceptance criteria (`AC-*`) in `.orchestra/GOAL.md`, and verify every criterion with observed command/test output before completion.
2. **Coordinated Execution:** `@orchestrator` coordinates `.orchestra/TASKS.json` dependencies and `.orchestra/LOCKS.json` file ownership so parallel specialists never overwrite each other.
3. **Authorized Scope Only:** Reverse engineering (`@website-reverse-engineer`, `@reverse-engineer`) and security testing (`@security-auditor`, `@penetration-tester`) apply strictly to owned, local, staging, or explicitly authorized targets. Never bypass CAPTCHAs or access controls.
4. **Secrets Hygiene:** Never commit `.env`, API keys, tokens, or private keys. Redact secrets from all reports and API reconstructions.
"""

HARNESS_TOOL_MAPS = {
    "claude-code": {
        "read_file": "Read",
        "write_file": "Write",
        "edit_file": "Edit",
        "run_command": "Bash",
        "search_web": "WebSearch",
        "invoke_subagent": "Agent",
        "send_message": "SendMessage",
    },
    "opencode": {
        "read_file": "read",
        "write_file": "write",
        "edit_file": "edit",
        "run_command": "bash",
        "search_web": "webfetch",
        "invoke_subagent": "task",
        "send_message": "task",
    },
    "cursor": {
        "read_file": "read",
        "write_file": "write",
        "edit_file": "edit",
        "run_command": "run",
        "search_web": "web",
        "invoke_subagent": "subagent",
        "send_message": "subagent",
    },
    "copilot": {
        "read_file": "read",
        "write_file": "edit",
        "edit_file": "edit",
        "run_command": "execute",
        "search_web": "web",
        "invoke_subagent": "agent",
        "send_message": "agent",
    },
}


def _parse_frontmatter(txt: str) -> tuple[dict[str, str], str]:
    if not txt.startswith("---"):
        return {}, txt
    parts = txt.split("---", 2)
    if len(parts) != 3:
        return {}, txt
    fm_raw, body = parts[1], parts[2].strip()
    meta: dict[str, str] = {}
    for line in fm_raw.splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, body


def _copy_skills(dest_skills: Path) -> int:
    dest_skills.mkdir(parents=True, exist_ok=True)
    n = 0
    for skill_md in sorted((ROOT / "skills").glob("*/*/SKILL.md")):
        src_dir = skill_md.parent
        dst = dest_skills / src_dir.name
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src_dir, dst)
        n += 1
    return n


def _copy_workflows_as_md(dest_dir: Path, add_user_invocable: bool = False) -> int:
    dest_dir.mkdir(parents=True, exist_ok=True)
    n = 0
    for wf in sorted((ROOT / "workflows").glob("*.md")):
        txt = wf.read_text(encoding="utf-8")
        if add_user_invocable and txt.startswith("---"):
            meta, body = _parse_frontmatter(txt)
            desc = meta.get("description", f'"Run /{wf.stem}"')
            out = f"---\nname: {wf.stem}\ndescription: {desc}\nuser-invocable: true\n---\n\n{body}\n"
            (dest_dir / f"{wf.stem}" / "SKILL.md").parent.mkdir(parents=True, exist_ok=True)
            (dest_dir / f"{wf.stem}" / "SKILL.md").write_text(out, encoding="utf-8")
        else:
            shutil.copy2(wf, dest_dir / wf.name)
        n += 1
    return n


def _emit_agents(dest_agents: Path, platform: str, suffix: str = ".md") -> int:
    dest_agents.mkdir(parents=True, exist_ok=True)
    tool_map = HARNESS_TOOL_MAPS.get(platform, {})
    n = 0
    for agent_file in sorted((ROOT / "agents").glob("*/*.md")):
        txt = agent_file.read_text(encoding="utf-8")
        meta, body = _parse_frontmatter(txt)
        name = agent_file.stem
        desc = meta.get("description", f'"{name} specialist"')
        raw_tools = meta.get("tools", "[]").strip("[]")
        tools = [t.strip() for t in raw_tools.split(",") if t.strip()]
        mapped_tools = []
        for t in tools:
            mt = tool_map.get(t, t)
            if mt not in mapped_tools:
                mapped_tools.append(mt)

        if platform == "claude-code":
            model = "opus" if meta.get("model") == "pro" else "sonnet"
            fm = f"---\nname: {name}\ndescription: {desc}\ntools: {', '.join(mapped_tools)}\nmodel: {model}\n---\n\n"
        elif platform == "opencode":
            fm = f"---\ndescription: {desc}\nmode: subagent\n---\n\n"
        elif platform == "copilot":
            fm = f"---\nname: {name}\ndescription: {desc}\ntools: [{', '.join(mapped_tools)}]\n---\n\n"
        else:
            fm = f"---\nname: {name}\ndescription: {desc}\ntools: [{', '.join(mapped_tools)}]\n---\n\n"

        (dest_agents / f"{name}{suffix}").write_text(fm + body + "\n", encoding="utf-8")
        n += 1
    return n


def _version() -> str:
    return (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def export_claude_code(target: Path) -> dict:
    manifest = {
        "name": "development-orchestra",
        "version": _version(),
        "description": "Multi-agent AI engineering orchestra with 94 specialists, 13 custom skills, and 20 workflows.",
        "license": "MIT",
    }
    (target / ".claude-plugin").mkdir(parents=True, exist_ok=True)
    (target / ".claude-plugin" / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    agents = _emit_agents(target / ".claude" / "agents", "claude-code")
    skills = _copy_skills(target / ".claude" / "skills")
    cmds = _copy_workflows_as_md(target / ".claude" / "commands")
    (target / "CLAUDE.md").write_text(SHARED_RULES, encoding="utf-8")
    return {"platform": "claude-code", "agents": agents, "skills": skills, "commands": cmds}


def export_opencode(target: Path) -> dict:
    agents = _emit_agents(target / ".opencode" / "agents", "opencode")
    skills = _copy_skills(target / ".opencode" / "skills")
    cmds = _copy_workflows_as_md(target / ".opencode" / "commands")
    (target / "AGENTS.md").write_text(SHARED_RULES, encoding="utf-8")
    return {"platform": "opencode", "agents": agents, "skills": skills, "commands": cmds}


def export_codex(target: Path) -> dict:
    agents = _emit_agents(target / ".codex" / "agents", "codex")
    skills = _copy_skills(target / ".agents" / "skills")
    cmds = _copy_workflows_as_md(target / ".agents" / "skills", add_user_invocable=True)
    (target / "AGENTS.md").write_text(SHARED_RULES, encoding="utf-8")
    return {"platform": "codex", "agents": agents, "skills": skills + cmds}


def export_cursor(target: Path) -> dict:
    agents = _emit_agents(target / ".cursor" / "agents", "cursor")
    skills = _copy_skills(target / ".cursor" / "skills")
    cmds = _copy_workflows_as_md(target / ".cursor" / "commands")
    (target / ".cursor" / "rules").mkdir(parents=True, exist_ok=True)
    (target / ".cursor" / "rules" / "development-orchestra.mdc").write_text(
        "---\ndescription: Development Orchestra multi-agent coordination rules\nalwaysApply: true\n---\n\n"
        + SHARED_RULES,
        encoding="utf-8",
    )
    return {"platform": "cursor", "agents": agents, "skills": skills, "commands": cmds}


def export_gemini_cli(target: Path) -> dict:
    ext = {
        "name": "development-orchestra",
        "version": _version(),
        "description": "Multi-agent AI engineering orchestra for Gemini CLI.",
        "contextFileName": "GEMINI.md",
    }
    (target / "gemini-extension.json").write_text(json.dumps(ext, indent=2) + "\n", encoding="utf-8")
    (target / "GEMINI.md").write_text(SHARED_RULES, encoding="utf-8")
    skills = _copy_skills(target / ".gemini" / "skills")
    agents = _emit_agents(target / ".gemini" / "agents", "gemini-cli")
    cmds_dir = target / ".gemini" / "commands"
    cmds_dir.mkdir(parents=True, exist_ok=True)
    cmds = 0
    for wf in sorted((ROOT / "workflows").glob("*.md")):
        meta, body = _parse_frontmatter(wf.read_text(encoding="utf-8"))
        desc = meta.get("description", f'"Run /{wf.stem}"').strip('"\'')
        safe_body = body.replace('"""', '\\"\\"\\"').replace("{{input}}", "{{args}}")
        toml = f'description = "{desc}"\nprompt = """\n{safe_body}\n"""\n'
        (cmds_dir / f"{wf.stem}.toml").write_text(toml, encoding="utf-8")
        cmds += 1
    return {"platform": "gemini-cli", "agents": agents, "skills": skills, "commands": cmds}


def export_copilot(target: Path) -> dict:
    agents = _emit_agents(target / ".github" / "agents", "copilot", suffix=".agent.md")
    skills = _copy_skills(target / ".github" / "skills")
    cmds = _copy_workflows_as_md(target / ".github" / "skills", add_user_invocable=True)
    (target / ".github").mkdir(parents=True, exist_ok=True)
    (target / ".github" / "copilot-instructions.md").write_text(SHARED_RULES, encoding="utf-8")
    return {"platform": "copilot", "agents": agents, "skills": skills + cmds}


EXPORTERS = {
    "claude-code": export_claude_code,
    "opencode": export_opencode,
    "codex": export_codex,
    "cursor": export_cursor,
    "gemini-cli": export_gemini_cli,
    "copilot": export_copilot,
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Development Orchestra packages for multiple AI coding platforms")
    parser.add_argument("--platform", choices=list(EXPORTERS.keys()) + ["all"], default="all")
    parser.add_argument("--target", required=True, help="Target project or output directory")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    target.mkdir(parents=True, exist_ok=True)
    results = []
    if args.platform == "all":
        for name, fn in EXPORTERS.items():
            sub = target / name
            sub.mkdir(parents=True, exist_ok=True)
            results.append(fn(sub))
    else:
        results.append(EXPORTERS[args.platform](target))

    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
