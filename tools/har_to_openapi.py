#!/usr/bin/env python3
"""Reconstruct a redacted OpenAPI 3.1.0 specification from an authorized HAR capture."""

from __future__ import annotations

import argparse
import json
import re
import urllib.parse
from collections import defaultdict
from pathlib import Path

SENSITIVE_KEYS = {"authorization", "cookie", "set-cookie", "x-api-key", "x-csrf-token", "password", "secret", "token"}
UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$", re.I)
NUM_RE = re.compile(r"^\d+$")


def normalize_path(raw_path: str) -> str:
    segs = []
    for seg in raw_path.strip("/").split("/"):
        if not seg:
            continue
        if UUID_RE.match(seg) or NUM_RE.match(seg):
            segs.append("{id}")
        else:
            segs.append(seg)
    return "/" + "/".join(segs)


def infer_schema(val: object, depth: int = 0) -> dict:
    if depth > 4:
        return {"type": "object"}
    if val is None:
        return {"type": "null"}
    if isinstance(val, bool):
        return {"type": "boolean"}
    if isinstance(val, int):
        return {"type": "integer"}
    if isinstance(val, float):
        return {"type": "number"}
    if isinstance(val, str):
        return {"type": "string"}
    if isinstance(val, list):
        return {"type": "array", "items": infer_schema(val[0], depth + 1) if val else {}}
    if isinstance(val, dict):
        props = {}
        for k, v in list(val.items())[:25]:
            props[k] = {"type": "string", "description": "<REDACTED>"} if k.lower() in SENSITIVE_KEYS else infer_schema(v, depth + 1)
        return {"type": "object", "properties": props}
    return {}


def har_to_openapi(har_data: dict, title: str = "Reconstructed API") -> dict:
    entries = har_data.get("log", {}).get("entries", [])
    paths: dict[str, dict] = defaultdict(dict)
    hosts: set[str] = set()

    for entry in entries:
        req = entry.get("request", {})
        resp = entry.get("response", {})
        url = req.get("url", "")
        if not url.startswith(("http://", "https://")):
            continue
        parsed = urllib.parse.urlparse(url)
        mime = (resp.get("content", {}).get("mimeType") or "").lower()
        method = req.get("method", "GET").lower()
        # Focus on API/XHR/JSON/GraphQL endpoints rather than static assets
        is_api = (
            "/api/" in parsed.path
            or "graphql" in parsed.path.lower()
            or "json" in mime
            or req.get("postData") is not None
        )
        if not is_api:
            continue

        hosts.add(f"{parsed.scheme}://{parsed.netloc}")
        norm = normalize_path(parsed.path)
        op: dict = paths[norm].get(method, {"responses": {}})

        q_params = []
        for q in req.get("queryString", []):
            qname = q.get("name", "")
            if qname and qname.lower() not in SENSITIVE_KEYS:
                q_params.append({"name": qname, "in": "query", "required": False, "schema": {"type": "string"}})
        if q_params:
            op["parameters"] = q_params

        post_txt = (req.get("postData") or {}).get("text", "")
        if post_txt:
            try:
                body_json = json.loads(post_txt)
                op["requestBody"] = {
                    "content": {"application/json": {"schema": infer_schema(body_json)}}
                }
            except json.JSONDecodeError:
                pass

        status_str = str(resp.get("status") or 200)
        res_txt = (resp.get("content") or {}).get("text", "")
        res_entry: dict = {"description": f"Observed HTTP {status_str}"}
        if res_txt:
            try:
                res_json = json.loads(res_txt)
                res_entry["content"] = {"application/json": {"schema": infer_schema(res_json)}}
            except json.JSONDecodeError:
                pass
        op["responses"][status_str] = res_entry
        paths[norm][method] = op

    return {
        "openapi": "3.1.0",
        "info": {"title": title, "version": "1.0.0", "description": "Redacted schema reconstructed from authorized HAR capture."},
        "servers": [{"url": h} for h in sorted(hosts)[:5]],
        "paths": dict(sorted(paths.items())),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert an authorized HAR capture into redacted OpenAPI 3.1 JSON")
    parser.add_argument("har", help="Input .har file path")
    parser.add_argument("--out", default="", help="Optional output file (.json)")
    parser.add_argument("--title", default="Reconstructed Website API")
    args = parser.parse_args()

    har_data = json.loads(Path(args.har).read_text(encoding="utf-8"))
    spec = har_to_openapi(har_data, title=args.title)
    out_txt = json.dumps(spec, indent=2) + "\n"
    if args.out:
        out_path = Path(args.out).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(out_txt, encoding="utf-8")
    else:
        print(out_txt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
