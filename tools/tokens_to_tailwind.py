#!/usr/bin/env python3
"""Generate Tailwind v4 @theme blocks and CSS :root custom properties from design-tokens.json."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def slugify_token(name: str) -> str:
    clean = re.sub(r"[^a-zA-Z0-9-]+", "-", name.strip().lstrip("-")).strip("-").lower()
    return clean or "token"


def convert_tokens_to_css(tokens: dict) -> str:
    root_lines: list[str] = [":root {"]
    theme_lines: list[str] = ["@theme {"]

    for k, v in tokens.get("css_custom_properties", {}).items():
        slug = slugify_token(str(k))
        root_lines.append(f"  --{slug}: {v};")
        if str(v).startswith("#") or "rgb" in str(v) or "hsl" in str(v):
            theme_lines.append(f"  --color-{slug}: {v};")

    for idx, color in enumerate(tokens.get("colors_detected", [])[:16]):
        cname = f"--palette-{idx + 1}"
        root_lines.append(f"  {cname}: {color};")
        theme_lines.append(f"  --color-palette-{idx + 1}: {color};")

    for idx, fam in enumerate(tokens.get("font_families", [])[:4]):
        fname = "--font-display" if idx == 0 else "--font-sans" if idx == 1 else f"--font-alt-{idx}"
        root_lines.append(f"  {fname}: {fam};")
        theme_lines.append(f"  {fname}: {fam};")

    root_lines.append("}")
    theme_lines.append("}")
    return "\n".join(theme_lines) + "\n\n" + "\n".join(root_lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert design-tokens.json into Tailwind v4 @theme + CSS :root tokens")
    parser.add_argument("tokens", help="Path to design-tokens.json")
    parser.add_argument("--out", default="", help="Optional output CSS file path")
    args = parser.parse_args()

    data = json.loads(Path(args.tokens).read_text(encoding="utf-8"))
    css_out = convert_tokens_to_css(data)
    if args.out:
        out_p = Path(args.out).resolve()
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(css_out, encoding="utf-8")
    else:
        print(css_out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
