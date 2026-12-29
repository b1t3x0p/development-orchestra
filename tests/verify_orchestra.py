#!/usr/bin/env python3
"""Automated verification suite for Development Orchestra."""

from __future__ import annotations

import http.server
import json
import re
import shutil
import socketserver
import subprocess
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def assert_true(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def verify_agents() -> int:
    agent_files = sorted((ROOT / "agents").glob("*/*.md"))
    assert_true(len(agent_files) == 94, f"Expected 94 agent files, found {len(agent_files)}")
    allowed_tools = {
        "read_file",
        "write_file",
        "edit_file",
        "run_command",
        "search_web",
        "invoke_subagent",
        "send_message",
        "ask_question",
        "update_steps",
        "update_focus",
    }
    seen_names: set[str] = set()
    required_sections = [
        "## Identity & Role",
        "## Core Responsibilities",
        "## Assigned Skills",
        "## Tools & Coordination",
        "## Limitations & Guardrails",
        "## Output Format",
    ]
    for path in agent_files:
        txt = path.read_text(encoding="utf-8")
        assert_true(txt.startswith("---\n"), f"{path}: missing YAML frontmatter")
        fm = txt.split("---", 2)[1]
        m_name = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
        assert_true(bool(m_name), f"{path}: missing name in frontmatter")
        name = m_name.group(1)
        assert_true(name == path.stem, f"{path}: name {name} != filename {path.stem}")
        assert_true(name not in seen_names, f"Duplicate agent name: {name}")
        seen_names.add(name)
        assert_true("description:" in fm, f"{path}: missing description")
        assert_true("mainAgent: true" in fm, f"{path}: missing mainAgent: true")
        assert_true("subagent: true" in fm, f"{path}: missing subagent: true")
        m_tools = re.search(r"^tools:\s*\[([^\]]+)\]\s*$", fm, re.M)
        assert_true(bool(m_tools), f"{path}: missing tools list")
        parsed_tools = [t.strip() for t in m_tools.group(1).split(",") if t.strip()]
        bad = [t for t in parsed_tools if t not in allowed_tools]
        assert_true(not bad, f"{path}: invalid Antigravity tools {bad}")
        for sec in required_sections:
            assert_true(sec in txt, f"{path}: missing section {sec}")
    return len(agent_files)


def verify_skills_and_registry() -> tuple[int, int]:
    skill_files = sorted((ROOT / "skills").glob("*/*/SKILL.md"))
    assert_true(len(skill_files) == 13, f"Expected 13 custom skills, found {len(skill_files)}")
    for path in skill_files:
        txt = path.read_text(encoding="utf-8")
        assert_true(txt.startswith("---\n"), f"{path}: missing YAML frontmatter")
        fm = txt.split("---", 2)[1]
        assert_true("name:" in fm and "description:" in fm, f"{path}: missing name/description")
        assert_true("Safety" in txt, f"{path}: missing safety rules")

    reg = json.loads((ROOT / "skills" / "REGISTRY.json").read_text(encoding="utf-8"))
    names = [s["name"] for s in reg["skills"]]
    assert_true(len(names) == len(set(names)), "Duplicate skill names in REGISTRY.json")
    for path in skill_files:
        assert_true(path.parent.name in names, f"Custom skill {path.parent.name} missing from REGISTRY.json")

    res = subprocess.run(
        ["python3", str(ROOT / "tools" / "skill_registry.py"), "website", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    found = json.loads(res.stdout)
    assert_true(any(x["name"] == "website-reverse-engineering" for x in found), "skill_registry.py search failed")
    return len(skill_files), len(names)


def verify_workflows() -> int:
    wf_files = sorted((ROOT / "workflows").glob("*.md"))
    assert_true(len(wf_files) == 20, f"Expected 20 workflows, found {len(wf_files)}")
    for path in wf_files:
        txt = path.read_text(encoding="utf-8")
        assert_true(txt.startswith("---\n") and "description:" in txt.split("---", 2)[1], f"{path}: invalid frontmatter")
    return len(wf_files)


def verify_orchestra_state() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            ["python3", str(ROOT / "tools" / "orchestra_state.py"), "--root", tmp, "init", "--goal", "Test SaaS"],
            check=True,
            capture_output=True,
        )
        for fname in ("GOAL.md", "STATE.md", "TASKS.json", "LOCKS.json", "HANDOFFS.md"):
            assert_true((Path(tmp) / ".orchestra" / fname).exists(), f"Missing {fname}")

        subprocess.run(
            ["python3", str(ROOT / "tools" / "orchestra_state.py"), "--root", tmp, "lock", "--agent", "backend-developer", "src/api.ts"],
            check=True,
            capture_output=True,
        )
        conflict = subprocess.run(
            ["python3", str(ROOT / "tools" / "orchestra_state.py"), "--root", tmp, "lock", "--agent", "frontend-developer", "src/api.ts"],
            capture_output=True,
            text=True,
        )
        assert_true(conflict.returncode != 0 and "LOCK_CONFLICT" in conflict.stdout, "Expected lock conflict")
        subprocess.run(
            ["python3", str(ROOT / "tools" / "orchestra_state.py"), "--root", tmp, "unlock", "--agent", "backend-developer"],
            check=True,
            capture_output=True,
        )
        # Validate clean initialized state passes
        val_ok = subprocess.run(
            ["python3", str(ROOT / "tools" / "orchestra_state.py"), "--root", tmp, "validate"],
            capture_output=True,
            text=True,
            check=True,
        )
        assert_true('"status": "PASS"' in val_ok.stdout, "Expected validate PASS")
        # Inject un-evidenced done task and assert validate fails
        tpath = Path(tmp) / ".orchestra" / "TASKS.json"
        tdata = json.loads(tpath.read_text(encoding="utf-8"))
        tdata["tasks"].append({"id": "T1", "status": "done", "depends_on": []})
        tpath.write_text(json.dumps(tdata), encoding="utf-8")
        val_bad = subprocess.run(
            ["python3", str(ROOT / "tools" / "orchestra_state.py"), "--root", tmp, "validate"],
            capture_output=True,
            text=True,
        )
        assert_true(val_bad.returncode != 0 and '"status": "FAIL"' in val_bad.stdout, "Expected validate FAIL on un-evidenced done task")


def verify_visual_diff_and_storyboard() -> None:
    from PIL import Image

    with tempfile.TemporaryDirectory() as tmp:
        img1 = Path(tmp) / "a.png"
        img2 = Path(tmp) / "b.png"
        Image.new("RGB", (64, 64), (184, 110, 55)).save(img1)
        Image.new("RGB", (64, 64), (184, 110, 55)).save(img2)
        res = subprocess.run(
            ["python3", str(ROOT / "tools" / "visual_diff.py"), "--ref", str(img1), "--local", str(img2), "--min-ssim", "0.99"],
            capture_output=True,
            text=True,
            check=True,
        )
        assert_true('"ssim": 1.0' in res.stdout, f"Unexpected visual_diff output: {res.stdout}")
    # Verify video_storyboard.py CLI parses cleanly
    sb_help = subprocess.run(
        ["python3", str(ROOT / "tools" / "video_storyboard.py"), "--help"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert_true("--threshold" in sb_help.stdout, "video_storyboard.py help check failed")


def verify_har_tokens_mcp_and_version() -> str:
    expected_ver = subprocess.run(
        ["python3", str(ROOT / "scripts" / "bump-version.py"), "--check"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()

    with tempfile.TemporaryDirectory() as tmp:
        har_p = Path(tmp) / "cap.har"
        har_p.write_text(
            json.dumps({
                "log": {
                    "entries": [{
                        "request": {
                            "method": "POST",
                            "url": "https://api.example.local/api/users/42",
                            "queryString": [{"name": "token", "value": "secret"}, {"name": "page", "value": "1"}],
                            "postData": {"text": json.dumps({"email": "a@b.c", "password": "secret"})},
                        },
                        "response": {
                            "status": 200,
                            "content": {"mimeType": "application/json", "text": json.dumps({"id": 42, "ok": True})},
                        },
                    }]
                }
            }),
            encoding="utf-8",
        )
        har_res = subprocess.run(
            ["python3", str(ROOT / "tools" / "har_to_openapi.py"), str(har_p)],
            capture_output=True,
            text=True,
            check=True,
        )
        spec = json.loads(har_res.stdout)
        assert_true("/api/users/{id}" in spec["paths"], "HAR path normalization failed")
        assert_true("<REDACTED>" in har_res.stdout and '"secret"' not in har_res.stdout, "HAR secret redaction failed")

        tok_p = Path(tmp) / "tokens.json"
        tok_p.write_text(
            json.dumps({
                "css_custom_properties": {"--brand": "#dc5000"},
                "colors_detected": ["#ffedd7"],
                "font_families": ["'Space Grotesk', sans-serif"],
            }),
            encoding="utf-8",
        )
        tok_res = subprocess.run(
            ["python3", str(ROOT / "tools" / "tokens_to_tailwind.py"), str(tok_p)],
            capture_output=True,
            text=True,
            check=True,
        )
        assert_true("@theme {" in tok_res.stdout and "--color-brand: #dc5000;" in tok_res.stdout, "Tailwind token conversion failed")

    # Smoke-test stdio MCP JSON-RPC initialize & tools/list
    mcp_in = (
        json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize"}) + "\n"
        + json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}) + "\n"
    )
    mcp_res = subprocess.run(
        ["python3", str(ROOT / "mcp" / "orchestra_mcp.py")],
        input=mcp_in,
        capture_output=True,
        text=True,
        check=True,
    )
    lines = [json.loads(line) for line in mcp_res.stdout.strip().splitlines()]
    assert_true(lines[0]["result"]["serverInfo"]["version"] == expected_ver or lines[0]["result"]["serverInfo"]["name"] == "development-orchestra-mcp", "MCP initialize failed")
    assert_true(len(lines[1]["result"]["tools"]) == 5, "Expected 5 MCP tools from orchestra_mcp.py")
    assert_true((ROOT / ".github" / "workflows" / "ci.yml").exists(), "Missing .github/workflows/ci.yml")
    assert_true((ROOT / ".github" / "workflows" / "release.yml").exists(), "Missing .github/workflows/release.yml")

    # Verify starter templates catalog and scaffold_site.py across every template
    catalog = json.loads((ROOT / "templates" / "CATALOG.json").read_text(encoding="utf-8"))
    template_ids = [t["id"] for t in catalog.get("templates", [])]
    assert_true(len(template_ids) == 10, f"Expected 10 site templates in CATALOG.json, found {len(template_ids)}")
    with tempfile.TemporaryDirectory() as scf_tmp:
        for tid in template_ids:
            dest = Path(scf_tmp) / tid
            scf = subprocess.run(
                [
                    "python3",
                    str(ROOT / "tools" / "scaffold_site.py"),
                    "--template",
                    tid,
                    "--name",
                    f"test-{tid}",
                    "--title",
                    f"Test {tid}",
                    "--dest",
                    str(dest),
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            scf_data = json.loads(scf.stdout)
            assert_true(scf_data["status"] == "OK" and scf_data["files_created"] >= 5, f"Scaffold failed for {tid}")
            tpl_pkg = json.loads((dest / "package.json").read_text(encoding="utf-8"))
            assert_true(tpl_pkg["name"] == f"test-{tid}", f"Template placeholder not replaced in {tid}/package.json")
            assert_true((dest / catalog["templates"][template_ids.index(tid)]["entry"]).exists(), f"Missing entry file for {tid}")

    pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    assert_true(pkg.get("name") == "@b1t3x0p/development-orchestra", "Unexpected package.json name")
    assert_true(pkg.get("version") == expected_ver, "package.json version out of sync with VERSION")
    cli_ver = subprocess.run(
        ["node", str(ROOT / "bin" / "cli.js"), "--version"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    assert_true(cli_ver == expected_ver, f"bin/cli.js --version returned {cli_ver!r}, expected {expected_ver!r}")
    return expected_ver


def verify_website_recon() -> None:
    html = (
        '<!doctype html><html><head><title>Local Recon Test</title>'
        '<meta name="description" content="Test site">'
        '<meta property="og:title" content="Local OG">'
        '<link rel="canonical" href="http://127.0.0.1/test">'
        '<link rel="manifest" href="/manifest.webmanifest">'
        '<style>:root { --brand-primary: #38bdf8; } body { font-family: Inter, sans-serif; } @keyframes fadeIn { from { opacity: 0; } }</style>'
        '<script src="/_next/static/chunks/main.js"></script>'
        '<script src="/_astro/client.js"></script>'
        '<script type="application/ld+json">{"@type":"WebSite"}</script>'
        '</head><body><header id="top"></header><main><div id="app" class="flex px-4">Hello</div>'
        '<canvas id="hero-3d"></canvas><iframe src="https://player.vimeo.com/video/12345"></iframe>'
        '<img src="/hero.webp" fetchpriority="high"></main>'
        '<script id="__NEXT_DATA__">{}</script>'
        '<script>document.getElementById("app").setAttribute("data-rendered","yes"); fetch("/api/v1/items");</script>'
        '</body></html>'
    ).encode("utf-8")

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Set-Cookie", "session=secret-cookie-value; HttpOnly")
            self.end_headers()
            self.wfile.write(html)

        def log_message(self, format, *args):
            return

    with socketserver.TCPServer(("127.0.0.1", 0), Handler) as httpd:
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            with tempfile.TemporaryDirectory() as snap_tmp:
                res = subprocess.run(
                    [
                        "python3",
                        str(ROOT / "tools" / "website_recon.py"),
                        f"http://127.0.0.1:{port}/",
                        "--render",
                        "--out",
                        snap_tmp,
                    ],
                    capture_output=True,
                    text=True,
                    check=True,
                )
                data = json.loads(res.stdout)
                assert_true(data["title"] == "Local Recon Test", "website_recon title mismatch")
                assert_true("Next.js" in data["detected_stack"], "Next.js marker not detected")
                for marker in ("Astro", "Three.js / WebGL", "Vimeo", "PWA", "Open Graph", "Priority Hints"):
                    assert_true(marker in data["detected_stack"], f"{marker} marker not detected")
                assert_true(data["canvas_count"] == 1, "Canvas count mismatch")
                assert_true(data["pwa_manifest"] == "/manifest.webmanifest", "PWA manifest missing")
                assert_true(data["design_tokens"]["css_custom_properties"].get("--brand-primary") == "#38bdf8", "CSS var missing")
                assert_true("fadeIn" in data["design_tokens"]["keyframes"], "Keyframe missing")
                assert_true("/api/v1/items" in data["api_hints"], "API hint missing")
                assert_true("secret-cookie-value" not in res.stdout, "Cookie was not redacted!")
                assert_true((Path(snap_tmp) / "rendered.html").exists(), "rendered.html snapshot missing")
                assert_true((Path(snap_tmp) / "design-tokens.json").exists(), "design-tokens.json missing")
                assert_true((Path(snap_tmp) / "blueprint.json").exists(), "blueprint.json missing")
                assert_true((Path(snap_tmp) / "styles" / "inline.css").exists(), "inline.css missing")
        finally:
            httpd.shutdown()


def verify_antigravity_plugin_build() -> dict | None:
    with tempfile.TemporaryDirectory() as tmp:
        out_dir = Path(tmp) / "plugin"
        subprocess.run(
            ["python3", str(ROOT / "scripts" / "build-antigravity-plugin.py"), "--out", str(out_dir)],
            check=True,
            capture_output=True,
        )
        if shutil.which("agy"):
            res = subprocess.run(
                ["agy", "plugin", "validate", str(out_dir), "--strict", "--json"],
                capture_output=True,
                text=True,
                check=True,
            )
            return json.loads(res.stdout)
    return None


def verify_multiplatform_exports() -> list[dict]:
    import tomllib

    with tempfile.TemporaryDirectory() as tmp:
        res = subprocess.run(
            ["python3", str(ROOT / "scripts" / "build-multiplatform.py"), "--platform", "all", "--target", tmp],
            capture_output=True,
            text=True,
            check=True,
        )
        summary = json.loads(res.stdout)
        assert_true(len(summary) == 6, f"Expected 6 platform exports, found {len(summary)}")
        for item in summary:
            assert_true(item["agents"] == 94, f"Platform {item['platform']} agent count != 94")
        assert_true((Path(tmp) / "claude-code" / ".claude-plugin" / "plugin.json").exists(), "Missing claude-code manifest")
        assert_true((Path(tmp) / "opencode" / ".opencode" / "agents" / "goal.md").exists(), "Missing opencode goal agent")
        assert_true((Path(tmp) / "codex" / ".codex" / "agents" / "goal.md").exists(), "Missing codex goal agent")
        assert_true((Path(tmp) / "cursor" / ".cursor" / "rules" / "development-orchestra.mdc").exists(), "Missing cursor rules")
        ext_json = Path(tmp) / "gemini-cli" / "gemini-extension.json"
        assert_true(ext_json.exists(), "Missing gemini-cli manifest")
        json.loads(ext_json.read_text(encoding="utf-8"))
        # Validate every exported Gemini CLI .toml file parses with tomllib
        toml_files = sorted((Path(tmp) / "gemini-cli").rglob("*.toml"))
        assert_true(len(toml_files) == 20, f"Expected 20 Gemini CLI TOML commands, found {len(toml_files)}")
        for tf in toml_files:
            tomllib.loads(tf.read_text(encoding="utf-8"))
        assert_true((Path(tmp) / "copilot" / ".github" / "agents" / "goal.agent.md").exists(), "Missing copilot goal agent")
        return summary


def verify_release_zips() -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        res = subprocess.run(
            ["python3", str(ROOT / "scripts" / "build-release-zips.py"), "--out", tmp],
            capture_output=True,
            text=True,
            check=True,
        )
        zips = sorted(p.name for p in Path(tmp).glob("*.zip"))
        assert_true(len(zips) == 7, f"Expected 7 platform zip bundles, found {len(zips)}: {zips}")
        # Smoke-test root install.sh against a temp target
        target = Path(tmp) / "smoke-opencode"
        subprocess.run(
            ["bash", str(ROOT / "install.sh"), "--platform", "opencode", "--target", str(target)],
            capture_output=True,
            text=True,
            check=True,
        )
        assert_true((target / ".opencode" / "agents" / "goal.md").exists(), "install.sh smoke test failed")
        return zips


def main() -> int:
    agents_n = verify_agents()
    custom_skills_n, total_skills_n = verify_skills_and_registry()
    wf_n = verify_workflows()
    verify_orchestra_state()
    verify_visual_diff_and_storyboard()
    ver = verify_har_tokens_mcp_and_version()
    verify_website_recon()
    plugin_report = verify_antigravity_plugin_build()
    multi_report = verify_multiplatform_exports()
    zip_names = verify_release_zips()
    print(
        json.dumps(
            {
                "status": "PASS",
                "version": ver,
                "agents_verified": agents_n,
                "custom_skills_verified": custom_skills_n,
                "total_skills_indexed": total_skills_n,
                "workflows_verified": wf_n,
                "antigravity_plugin_validate": plugin_report,
                "multiplatform_exports": multi_report,
                "release_zips_verified": zip_names,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
