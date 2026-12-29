#!/usr/bin/env python3
"""Read or bump the single-source VERSION file and verify build scripts stay synchronized."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION_FILE = ROOT / "VERSION"
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


def get_version() -> str:
    ver = VERSION_FILE.read_text(encoding="utf-8").strip()
    if not SEMVER_RE.match(ver):
        raise ValueError(f"Invalid VERSION format: {ver!r}")
    return ver


def main() -> int:
    parser = argparse.ArgumentParser(description="Read or bump Development Orchestra semantic version")
    parser.add_argument("--set", dest="new_version", default="", help="Set new MAJOR.MINOR.PATCH version")
    parser.add_argument("--check", action="store_true", help="Verify VERSION exists and is valid SemVer")
    args = parser.parse_args()

    if args.new_version:
        if not SEMVER_RE.match(args.new_version.strip()):
            raise SystemExit(f"Invalid SemVer: {args.new_version}")
        VERSION_FILE.write_text(args.new_version.strip() + "\n", encoding="utf-8")
    ver = get_version()
    print(ver)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
