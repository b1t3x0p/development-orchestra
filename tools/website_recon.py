#!/usr/bin/env python3
"""Authorized Website Reconnaissance & Stack Fingerprinting CLI (read-only, secret-safe)."""

from __future__ import annotations

import argparse
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser


class _PageInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._in_title = False
        self.metas: dict[str, str] = {}
        self.links: list[dict[str, str]] = []
        self.scripts: list[str] = []
        self.json_ld: list[str] = []
        self._in_json_ld = False
        self._buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if tag == "title":
            self._in_title = True
            self._buf = []
        elif tag == "meta":
            key = attr_map.get("name") or attr_map.get("property")
            if key and "content" in attr_map:
                self.metas[key.lower()] = attr_map["content"]
        elif tag == "link":
            self.links.append({"rel": attr_map.get("rel", ""), "href": attr_map.get("href", "")})
        elif tag == "script":
            src = attr_map.get("src")
            if src:
                self.scripts.append(src)
            elif attr_map.get("type") == "application/ld+json":
                self._in_json_ld = True
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "title" and self._in_title:
            self.title = "".join(self._buf).strip()
            self._in_title = False
        elif tag == "script" and self._in_json_ld:
            self.json_ld.append("".join(self._buf).strip())
            self._in_json_ld = False

    def handle_data(self, data: str) -> None:
        if self._in_title or self._in_json_ld:
            self._buf.append(data)


def detect_stack(html: str, headers: dict[str, str], scripts: list[str]) -> list[str]:
    markers: list[str] = []
    joined_scripts = " ".join(scripts)
    checks = [
        ("Next.js", "__NEXT_DATA__" in html or "/_next/static/" in joined_scripts or "next" in headers.get("x-powered-by", "").lower()),
        ("Nuxt", "__NUXT__" in html or "/_nuxt/" in joined_scripts),
        ("React", "data-reactroot" in html or "react" in joined_scripts.lower()),
        ("Vue", "data-v-" in html or "vue" in joined_scripts.lower()),
        ("Angular", "ng-version" in html),
        ("Astro", "astro-island" in html or "/_astro/" in joined_scripts),
        ("SvelteKit", "__sveltekit" in html or "/_app/immutable/" in joined_scripts),
        ("Vite", "/@vite/" in joined_scripts or "type=\"module\"" in html),
        ("Tailwind CSS", bool(re.search(r'class="[^"]*\b(?:flex|grid|px-\d|py-\d|text-\w+-\d{3})\b', html))),
    ]
    for label, matched in checks:
        if matched:
            markers.append(label)
    return markers


def inspect_url(url: str, timeout: int = 10) -> dict:
    parsed = urllib.parse.urlparse(url)
    req = urllib.request.Request(url, headers={"User-Agent": "Development-Orchestra-Recon/1.0"})
    if parsed.hostname in ("127.0.0.1", "localhost", "::1"):
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        cm = opener.open(req, timeout=timeout)
    else:
        cm = urllib.request.urlopen(req, timeout=timeout)
    with cm as resp:
        raw_headers = {k.lower(): v for k, v in resp.headers.items()}
        # Redact cookies or auth headers
        for sensitive in ("set-cookie", "authorization", "cookie"):
            if sensitive in raw_headers:
                raw_headers[sensitive] = "<REDACTED>"
        body = resp.read(512 * 1024).decode("utf-8", errors="replace")
        status = resp.status

    parser = _PageInspector()
    parser.feed(body)
    security_headers = {
        h: raw_headers.get(h, "MISSING")
        for h in (
            "content-security-policy",
            "strict-transport-security",
            "x-frame-options",
            "x-content-type-options",
            "referrer-policy",
        )
    }
    return {
        "url": url,
        "http_status": status,
        "title": parser.title,
        "detected_stack": detect_stack(body, raw_headers, parser.scripts),
        "meta": parser.metas,
        "stylesheets": [l["href"] for l in parser.links if "stylesheet" in l.get("rel", "")],
        "canonical": next((l["href"] for l in parser.links if l.get("rel") == "canonical"), None),
        "scripts_count": len(parser.scripts),
        "scripts_sample": parser.scripts[:20],
        "json_ld_count": len(parser.json_ld),
        "security_headers": security_headers,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect an authorized website URL (read-only)")
    parser.add_argument("url", help="Target http(s) URL (must be owned or authorized)")
    parser.add_argument("--timeout", type=int, default=10)
    args = parser.parse_args()
    if not args.url.startswith(("http://", "https://")):
        print("Error: URL must start with http:// or https://")
        return 2
    try:
        report = inspect_url(args.url, timeout=args.timeout)
    except urllib.error.URLError as exc:
        print(json.dumps({"url": args.url, "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
