#!/usr/bin/env python3
"""Searchable Skills & Agents Registry CLI for Development Orchestra."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = ROOT / "skills" / "REGISTRY.json"


def load_registry() -> dict:
    with REGISTRY_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def search_skills(
    query: str = "",
    category: str = "",
    origin: str = "",
) -> list[dict]:
    data = load_registry()
    q = query.strip().lower()
    cat = category.strip().lower()
    orig = origin.strip().lower()
    matches = []
    for item in data.get("skills", []):
        if cat and item.get("category", "").lower() != cat:
            continue
        if orig and item.get("origin", "").lower() != orig:
            continue
        if q:
            haystack = " ".join(
                [
                    item.get("name", ""),
                    item.get("description", ""),
                    item.get("category", ""),
                    item.get("github_source_url", ""),
                ]
            ).lower()
            if q not in haystack:
                continue
        matches.append(item)
    return matches


def main() -> int:
    parser = argparse.ArgumentParser(description="Search Development Orchestra skills registry")
    parser.add_argument("query", nargs="?", default="", help="Substring search query")
    parser.add_argument("--category", default="", help="Filter by category")
    parser.add_argument("--origin", default="", help="Filter by origin (custom|installed-plugin|upstream-oss)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    results = search_skills(args.query, args.category, args.origin)
    if args.json:
        print(json.dumps(results, indent=2))
        return 0

    print(f"Found {len(results)} skill(s):")
    for r in results:
        print(
            f"  - {r['name']} [{r['category']}] ({r['origin']}, {r['license']}) "
            f"-> {r['local_path']} | {r['description'][:90]}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
