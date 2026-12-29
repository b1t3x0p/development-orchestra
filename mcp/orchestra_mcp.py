#!/usr/bin/env python3
"""Stdlib stdio Model Context Protocol (MCP) server exposing Development Orchestra tools."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"

TOOLS_SPEC = [
    {
        "name": "orchestra_state_validate",
        "description": "Validate .orchestra/ shared state, DAG acyclicity, locks, and done-task evidence.",
        "inputSchema": {
            "type": "object",
            "properties": {"root": {"type": "string", "default": "."}},
        },
    },
    {
        "name": "orchestra_lock",
        "description": "Acquire file-ownership locks in .orchestra/LOCKS.json for a specialist agent.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "root": {"type": "string", "default": "."},
                "agent": {"type": "string"},
                "paths": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["agent", "paths"],
        },
    },
    {
        "name": "skill_registry_search",
        "description": "Search Development Orchestra custom and open-source indexed skills.",
        "inputSchema": {
            "type": "object",
            "properties": {"query": {"type": "string", "default": ""}},
        },
    },
    {
        "name": "website_recon",
        "description": "Read-only reconnaissance and token extraction of an authorized URL.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string"},
                "render": {"type": "boolean", "default": False},
            },
            "required": ["url"],
        },
    },
    {
        "name": "site_scaffold",
        "description": "List starter site templates or scaffold one (3D scrollytelling, 3D configurator, SaaS Next.js, agency portfolio, docs/blog).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "action": {"type": "string", "enum": ["list", "scaffold"], "default": "list"},
                "template": {"type": "string"},
                "name": {"type": "string"},
                "title": {"type": "string"},
                "dest": {"type": "string"},
            },
        },
    },
]


def _run_py(script: str, args: list[str]) -> str:
    res = subprocess.run(
        [sys.executable, str(TOOLS_DIR / script), *args],
        capture_output=True,
        text=True,
        timeout=30,
    )
    return res.stdout.strip() or res.stderr.strip()


def handle_tool_call(name: str, arguments: dict) -> dict:
    if name == "orchestra_state_validate":
        out = _run_py("orchestra_state.py", ["--root", str(arguments.get("root", ".")), "validate"])
        return {"content": [{"type": "text", "text": out}]}
    if name == "orchestra_lock":
        agent = str(arguments["agent"])
        paths = [str(p) for p in arguments.get("paths", [])]
        out = _run_py("orchestra_state.py", ["--root", str(arguments.get("root", ".")), "lock", "--agent", agent, *paths])
        return {"content": [{"type": "text", "text": out}]}
    if name == "skill_registry_search":
        q = str(arguments.get("query", ""))
        out = _run_py("skill_registry.py", [q, "--json"])
        return {"content": [{"type": "text", "text": out}]}
    if name == "website_recon":
        url = str(arguments["url"])
        flags = [url]
        if arguments.get("render"):
            flags.append("--render")
        out = _run_py("website_recon.py", flags)
        return {"content": [{"type": "text", "text": out}]}
    if name == "site_scaffold":
        action = str(arguments.get("action", "list"))
        if action == "list":
            out = _run_py("scaffold_site.py", ["--list", "--json"])
            return {"content": [{"type": "text", "text": out}]}
        flags = ["--template", str(arguments["template"])]
        if arguments.get("name"):
            flags.extend(["--name", str(arguments["name"])])
        if arguments.get("title"):
            flags.extend(["--title", str(arguments["title"])])
        if arguments.get("dest"):
            flags.extend(["--dest", str(arguments["dest"])])
        out = _run_py("scaffold_site.py", flags)
        return {"content": [{"type": "text", "text": out}]}
    raise ValueError(f"Unknown tool: {name}")


def main() -> int:
    for line in sys.stdin:
        raw = line.strip()
        if not raw:
            continue
        req = json.loads(raw)
        req_id = req.get("id")
        method = req.get("method", "")
        params = req.get("params") or {}
        if req_id is None:
            continue
        try:
            if method == "initialize":
                ver_file = ROOT / "VERSION"
                srv_ver = ver_file.read_text(encoding="utf-8").strip() if ver_file.exists() else "1.3.0"
                result = {
                    "protocolVersion": "2024-11-05",
                    "serverInfo": {"name": "development-orchestra-mcp", "version": srv_ver},
                    "capabilities": {"tools": {}},
                }
            elif method == "tools/list":
                result = {"tools": TOOLS_SPEC}
            elif method == "tools/call":
                result = handle_tool_call(params.get("name", ""), params.get("arguments") or {})
            else:
                result = {}
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": req_id, "result": result}) + "\n")
            sys.stdout.flush()
        except Exception as exc:
            sys.stdout.write(
                json.dumps({"jsonrpc": "2.0", "id": req_id, "error": {"code": -32603, "message": str(exc)}}) + "\n"
            )
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
