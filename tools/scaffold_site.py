#!/usr/bin/env python3
"""Zero-dependency starter template scaffolder for Development Orchestra."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = ROOT / "templates"
CATALOG_PATH = TEMPLATES_DIR / "CATALOG.json"

TEXT_EXTENSIONS = {
    ".astro",
    ".css",
    ".html",
    ".js",
    ".json",
    ".md",
    ".mdx",
    ".mjs",
    ".ts",
    ".tsx",
    ".yaml",
    ".yml",
}


def load_catalog() -> list[dict]:
    data = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    return list(data.get("templates", []))


def slugify_name(raw: str) -> str:
    slug = re.sub(r"[^a-z0-9-]+", "-", raw.strip().lower()).strip("-")
    return slug or "my-orchestra-site"


def scaffold_project(
    template_id: str,
    name: str,
    dest: Path,
    title: str = "",
    force: bool = False,
) -> dict:
    catalog = {entry["id"]: entry for entry in load_catalog()}
    if template_id not in catalog:
        raise ValueError(f"Unknown template {template_id!r}. Available: {', '.join(sorted(catalog))}")

    src_dir = TEMPLATES_DIR / template_id
    if not src_dir.is_dir():
        raise FileNotFoundError(f"Template directory missing: {src_dir}")

    pkg_name = slugify_name(name)
    display_title = title.strip() or pkg_name.replace("-", " ").title()

    if dest.exists() and any(dest.iterdir()) and not force:
        raise FileExistsError(f"Destination {dest} is not empty (pass --force to overwrite)")

    dest.mkdir(parents=True, exist_ok=True)
    copied: list[str] = []

    for item in sorted(src_dir.rglob("*")):
        rel = item.relative_to(src_dir)
        if "node_modules" in rel.parts or ".git" in rel.parts or rel.name == ".DS_Store":
            continue
        target = dest / rel
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        if item.suffix.lower() in TEXT_EXTENSIONS:
            content = item.read_text(encoding="utf-8")
            content = content.replace("{{PROJECT_NAME}}", pkg_name).replace("{{PROJECT_TITLE}}", display_title)
            target.write_text(content, encoding="utf-8")
        else:
            shutil.copy2(item, target)
        copied.append(str(rel))

    return {
        "status": "OK",
        "template": template_id,
        "name": pkg_name,
        "title": display_title,
        "dest": str(dest.resolve()),
        "files_created": len(copied),
        "next_steps": [f"cd {dest}", "npm install", catalog[template_id]["dev_command"]],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scaffold a starter site from Development Orchestra templates")
    parser.add_argument("--list", action="store_true", help="List available starter templates")
    parser.add_argument("-t", "--template", default="", help="Template ID from templates/CATALOG.json")
    parser.add_argument("-n", "--name", default="", help="Package slug name (e.g. acme-3d-launch)")
    parser.add_argument("--title", default="", help="Human-readable project title")
    parser.add_argument("-d", "--dest", default="", help="Target output directory (defaults to ./<name>)")
    parser.add_argument("--force", action="store_true", help="Allow scaffolding into non-empty destination")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args(argv)

    if args.list:
        templates = load_catalog()
        if args.json:
            print(json.dumps({"templates": templates}, indent=2))
        else:
            for entry in templates:
                print(f"- {entry['id']}: {entry['name']} [{', '.join(entry['stack'])}]")
                print(f"  {entry['description']}")
        return 0

    if not args.template:
        parser.error("Provide --template <id> or --list")

    project_name = args.name or args.template
    target_dir = Path(args.dest) if args.dest else Path.cwd() / slugify_name(project_name)
    result = scaffold_project(
        template_id=args.template,
        name=project_name,
        dest=target_dir,
        title=args.title,
        force=args.force,
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
