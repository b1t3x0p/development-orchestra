#!/usr/bin/env python3
"""Assemble a strict-validated Antigravity plugin bundle from Development Orchestra sources."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
  <rect width="64" height="64" rx="14" fill="#0F172A"/>
  <circle cx="32" cy="18" r="6" fill="#38BDF8"/>
  <circle cx="18" cy="44" r="6" fill="#A78BFA"/>
  <circle cx="46" cy="44" r="6" fill="#34D399"/>
  <path d="M32 24L18 38M32 24L46 38M24 44H40" stroke="#E2E8F0" stroke-width="2.5" stroke-linecap="round"/>
</svg>
"""

AGENTS_RULES = """# Development Orchestra — Global Rules

1. **Goal Gate Mandatory:** Every new project begins with `@goal` defining measurable acceptance criteria in `.orchestra/GOAL.md` and concludes with `@goal` verifying observed evidence.
2. **Coordinated Execution:** `@orchestrator` manages task dependencies in `.orchestra/TASKS.json` and file ownership in `.orchestra/LOCKS.json` so specialist agents never overwrite each other.
3. **Authorized Scope Only:** Security testing and reverse engineering (`@website-reverse-engineer`, `@reverse-engineer`, `@penetration-tester`) operate strictly on owned, local, staging, or explicitly authorized targets. Never bypass CAPTCHAs or access controls.
4. **Empirical Verification:** Never report tests, builds, or security scans as passing without executing them after the final edit and inspecting actual output.
5. **Secrets Hygiene:** Never commit API keys, tokens, credentials, or `.env` files. Redact secrets from all reports and HAR/API reconstructions.
"""


def build_plugin(out_dir: Path) -> None:
    if out_dir.exists():
        shutil.rmtree(out_dir)
    (out_dir / "assets").mkdir(parents=True, exist_ok=True)
    (out_dir / "rules").mkdir(parents=True, exist_ok=True)
    (out_dir / "agents").mkdir(parents=True, exist_ok=True)
    (out_dir / "skills").mkdir(parents=True, exist_ok=True)

    ver = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    manifest = {
        "name": "development-orchestra",
        "displayName": "Development Orchestra",
        "version": ver,
        "description": "Multi-agent AI software engineering organization with 94 specialist agents, 13 custom skills, and 20 workflows.",
        "logo": "assets/logo.svg",
        "author": {"name": "Development Orchestra Contributors"},
        "license": "MIT",
        "keywords": ["orchestration", "multi-agent", "full-stack", "reverse-engineering", "security", "seo", "devops"],
    }
    (out_dir / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    (out_dir / "assets" / "logo.svg").write_text(LOGO_SVG, encoding="utf-8")
    (out_dir / "rules" / "AGENTS.md").write_text(AGENTS_RULES, encoding="utf-8")

    # Copy all 94 specialist agents
    agent_count = 0
    for agent_file in sorted((ROOT / "agents").glob("*/*.md")):
        shutil.copy2(agent_file, out_dir / "agents" / agent_file.name)
        agent_count += 1

    # Copy all custom skills
    skill_count = 0
    for skill_md in sorted((ROOT / "skills").glob("*/*/SKILL.md")):
        skill_dir = skill_md.parent
        dest_dir = out_dir / "skills" / skill_dir.name
        shutil.copytree(skill_dir, dest_dir)
        skill_count += 1

    # Convert all 20 workflows into Antigravity workflow skills (`orchestra-<slug>/SKILL.md`)
    wf_count = 0
    for wf_file in sorted((ROOT / "workflows").glob("*.md")):
        txt = wf_file.read_text(encoding="utf-8")
        desc = f"Run the /{wf_file.stem} Development Orchestra workflow."
        body = txt
        if txt.startswith("---"):
            parts = txt.split("---", 2)
            if len(parts) == 3:
                fm, body = parts[1], parts[2].strip()
                m = re.search(r'^description:\s*["\']?(.+?)["\']?\s*$', fm, re.M)
                if m:
                    desc = m.group(1).strip()
        skill_name = f"orchestra-{wf_file.stem}"
        dest = out_dir / "skills" / skill_name
        dest.mkdir(parents=True, exist_ok=True)
        safe_desc = desc.replace('"', '\\"')
        skill_content = (
            f"---\n"
            f"name: {skill_name}\n"
            f'description: "{safe_desc}"\n'
            f"---\n\n"
            f"{body}\n"
        )
        (dest / "SKILL.md").write_text(skill_content, encoding="utf-8")
        wf_count += 1

    print(f"Built Antigravity plugin at {out_dir}: {agent_count} agents, {skill_count} custom skills, {wf_count} workflow skills.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Antigravity plugin bundle")
    parser.add_argument("--out", default=str(ROOT / "dist" / "antigravity-plugin"))
    args = parser.parse_args()
    build_plugin(Path(args.out).resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
