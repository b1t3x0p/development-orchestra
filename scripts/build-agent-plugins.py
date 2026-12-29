#!/usr/bin/env python3
"""Generate standalone Antigravity plugins for each of the 94 specialist agents.

This allows every specialist agent (`goal`, `website-reverse-engineer`,
`frontend-developer`, etc.) to appear individually under `@ -> Plugins` in the
Antigravity UI as well as in `agy plugin list`.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
  <rect width="64" height="64" rx="14" fill="#0F172A"/>
  <circle cx="32" cy="32" r="14" stroke="#38BDF8" stroke-width="3"/>
  <circle cx="32" cy="32" r="5" fill="#34D399"/>
</svg>
"""


def build_agent_plugins(out_root: Path) -> int:
    out_root.mkdir(parents=True, exist_ok=True)
    count = 0
    for agent_file in sorted((ROOT / "agents").glob("*/*.md")):
        txt = agent_file.read_text(encoding="utf-8")
        parts = txt.split("---", 2)
        fm = parts[1] if len(parts) == 3 else ""
        body = parts[2].strip() if len(parts) == 3 else txt.strip()
        name = agent_file.stem
        dept = agent_file.parent.name

        desc_m = re.search(r'^description:\s*"(.+)"', fm, re.M)
        desc = desc_m.group(1).replace('\\"', '"') if desc_m else f"@{name} ({dept}) specialist agent"

        plugin_dir = out_root / name
        if plugin_dir.exists():
            shutil.rmtree(plugin_dir)
        (plugin_dir / "assets").mkdir(parents=True, exist_ok=True)
        (plugin_dir / "agents").mkdir(parents=True, exist_ok=True)
        (plugin_dir / "skills" / f"role-{name}").mkdir(parents=True, exist_ok=True)

        ver = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        manifest = {
            "name": name,
            "displayName": f"@{name} ({dept})",
            "version": ver,
            "description": desc,
            "logo": "assets/logo.svg",
            "author": {"name": "Development Orchestra Contributors"},
            "license": "MIT",
            "keywords": ["development-orchestra", dept, name],
        }
        (plugin_dir / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        (plugin_dir / "assets" / "logo.svg").write_text(LOGO_SVG, encoding="utf-8")
        shutil.copy2(agent_file, plugin_dir / "agents" / f"{name}.md")

        safe_desc = desc.replace('"', '\\"')
        skill_md = (
            f"---\n"
            f"name: role-{name}\n"
            f'description: "Activate @{name} ({dept} specialist): {safe_desc}"\n'
            f"---\n\n"
            f"{body}\n"
        )
        (plugin_dir / "skills" / f"role-{name}" / "SKILL.md").write_text(skill_md, encoding="utf-8")
        count += 1
    return count


def main() -> int:
    parser = argparse.ArgumentParser(description="Build standalone Antigravity plugins for every specialist agent")
    parser.add_argument("--out", default=str(ROOT / "dist" / "agent-plugins"))
    args = parser.parse_args()
    n = build_agent_plugins(Path(args.out).resolve())
    print(f"Built {n} standalone per-agent plugins at {Path(args.out).resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
