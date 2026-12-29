#!/usr/bin/env python3
"""Read or bump the single-source VERSION file and verify build scripts stay synchronized."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION_FILE = ROOT / "VERSION"
PACKAGE_JSON = ROOT / "package.json"
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


def get_version() -> str:
    ver = VERSION_FILE.read_text(encoding="utf-8").strip()
    if not SEMVER_RE.match(ver):
        raise ValueError(f"Invalid VERSION format: {ver!r}")
    return ver


def sync_package_json(ver: str, write: bool = False) -> None:
    if not PACKAGE_JSON.exists():
        return
    pkg = json.loads(PACKAGE_JSON.read_text(encoding="utf-8"))
    if write:
        if pkg.get("version") != ver:
            pkg["version"] = ver
            PACKAGE_JSON.write_text(json.dumps(pkg, indent=2) + "\n", encoding="utf-8")
    elif pkg.get("version") != ver:
        raise ValueError(f"package.json version {pkg.get('version')!r} != VERSION {ver!r}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Read or bump Development Orchestra semantic version")
    parser.add_argument("--set", dest="new_version", default="", help="Set new MAJOR.MINOR.PATCH version")
    parser.add_argument("--check", action="store_true", help="Verify VERSION and package.json match valid SemVer")
    args = parser.parse_args()

    if args.new_version:
        target = args.new_version.strip()
        if not SEMVER_RE.match(target):
            raise SystemExit(f"Invalid SemVer: {args.new_version}")
        VERSION_FILE.write_text(target + "\n", encoding="utf-8")
        sync_package_json(target, write=True)
    ver = get_version()
    sync_package_json(ver, write=False)
    print(ver)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
