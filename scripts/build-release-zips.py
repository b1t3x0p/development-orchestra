#!/usr/bin/env python3
"""Package ready-to-unzip release archives per platform in dist/zips/."""

from __future__ import annotations

import argparse
import shutil
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Reuse exporters from build-multiplatform.py and build-antigravity-plugin.py
import importlib.util


def _load_mod(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


def _zip_dir(src_dir: Path, out_zip: Path) -> None:
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(src_dir.rglob("*")):
            if p.is_file():
                zf.write(p, p.relative_to(src_dir))


def build_all_zips(out_dir: Path) -> list[str]:
    mp = _load_mod("build_multiplatform", ROOT / "scripts" / "build-multiplatform.py")
    ag_plugin = _load_mod("build_antigravity_plugin", ROOT / "scripts" / "build-antigravity-plugin.py")
    ag_agents = _load_mod("build_agent_plugins", ROOT / "scripts" / "build-agent-plugins.py")

    created: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)

        # 1. Antigravity bundle zip (ready to unzip into .agents/ or ~/.gemini/config/)
        agy_stage = tmp_path / "antigravity"
        ag_plugin.build_plugin(agy_stage / "plugins" / "development-orchestra")
        ag_agents.build_agent_plugins(agy_stage / "plugins")
        shutil.copytree(ROOT / "workflows", agy_stage / "workflows")
        (agy_stage / "agents").mkdir(parents=True, exist_ok=True)
        for af in sorted((ROOT / "agents").glob("*/*.md")):
            shutil.copy2(af, agy_stage / "agents" / af.name)
        agy_zip = out_dir / "development-orchestra-antigravity.zip"
        _zip_dir(agy_stage, agy_zip)
        created.append(str(agy_zip))

        # 2. All other platforms
        for plat, fn in mp.EXPORTERS.items():
            p_stage = tmp_path / plat
            p_stage.mkdir(parents=True, exist_ok=True)
            fn(p_stage)
            p_zip = out_dir / f"development-orchestra-{plat}.zip"
            _zip_dir(p_stage, p_zip)
            created.append(str(p_zip))

    return created


def main() -> int:
    parser = argparse.ArgumentParser(description="Build per-platform release ZIP bundles")
    parser.add_argument("--out", default=str(ROOT / "dist" / "zips"))
    args = parser.parse_args()
    zips = build_all_zips(Path(args.out).resolve())
    for z in zips:
        print(f"Created {z}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
