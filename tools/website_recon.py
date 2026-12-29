#!/usr/bin/env python3
"""Authorized Website Reconnaissance, Rendered DOM & Frontend Blueprint Extractor."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


class _PageInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._in_title = False
        self.metas: dict[str, str] = {}
        self.links: list[dict[str, str]] = []
        self.scripts: list[str] = []
        self.inline_styles: list[str] = []
        self.inline_scripts: list[str] = []
        self.json_ld: list[str] = []
        self.sections: list[dict[str, str]] = []
        self.headings: list[dict[str, str]] = []
        self.interactive_controls: list[dict[str, str]] = []
        self.svg_count = 0
        self.canvas_count = 0
        self.video_embeds: list[str] = []
        self.manifest_href: str | None = None
        self.priority_hints: list[str] = []
        self.image_srcs: list[str] = []
        self._in_json_ld = False
        self._in_style = False
        self._in_script = False
        self._heading_tag = ""
        self._control_tag = ""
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
            if "manifest" in attr_map.get("rel", "").lower() and attr_map.get("href"):
                self.manifest_href = attr_map["href"]
        elif tag == "style":
            self._in_style = True
            self._buf = []
        elif tag == "script":
            src = attr_map.get("src")
            if src:
                self.scripts.append(src)
            elif attr_map.get("type") == "application/ld+json":
                self._in_json_ld = True
                self._buf = []
            else:
                self._in_script = True
                self._buf = []
        elif tag in ("header", "nav", "main", "section", "article", "aside", "footer"):
            self.sections.append(
                {
                    "tag": tag,
                    "id": attr_map.get("id", ""),
                    "classes": attr_map.get("class", "")[:160],
                }
            )
        elif tag in ("h1", "h2", "h3"):
            self._heading_tag = tag
            self._buf = []
        elif tag in ("button", "input", "select", "textarea", "form"):
            ctrl = {
                "tag": tag,
                "id": attr_map.get("id", ""),
                "type": attr_map.get("type", ""),
                "aria_label": attr_map.get("aria-label", ""),
                "placeholder": attr_map.get("placeholder", ""),
            }
            if tag == "button":
                self._control_tag = tag
                self._buf = []
            self.interactive_controls.append(ctrl)
        elif tag == "svg":
            self.svg_count += 1
        elif tag == "canvas":
            self.canvas_count += 1
        elif tag in ("video", "iframe", "source"):
            src = attr_map.get("src") or attr_map.get("data-src")
            if src:
                self.video_embeds.append(src)
        elif tag == "img" and attr_map.get("src"):
            self.image_srcs.append(attr_map["src"])
        if attr_map.get("fetchpriority"):
            self.priority_hints.append(f"{tag}:{attr_map['fetchpriority']}")

    def handle_endtag(self, tag: str) -> None:
        if tag == "title" and self._in_title:
            self.title = "".join(self._buf).strip()
            self._in_title = False
        elif tag == "style" and self._in_style:
            self.inline_styles.append("".join(self._buf))
            self._in_style = False
        elif tag == "script" and self._in_json_ld:
            self.json_ld.append("".join(self._buf).strip())
            self._in_json_ld = False
        elif tag == "script" and self._in_script:
            self.inline_scripts.append("".join(self._buf))
            self._in_script = False
        elif tag == self._heading_tag and self._heading_tag:
            text = " ".join("".join(self._buf).split())
            if text:
                self.headings.append({"tag": self._heading_tag, "text": text[:140]})
            self._heading_tag = ""
        elif tag == "button" and self._control_tag == "button":
            text = " ".join("".join(self._buf).split())
            if self.interactive_controls and text:
                self.interactive_controls[-1]["label"] = text[:80]
            self._control_tag = ""

    def handle_data(self, data: str) -> None:
        if self._in_title or self._in_json_ld or self._in_style or self._in_script or self._heading_tag or self._control_tag:
            self._buf.append(data)


def _open_url(url: str, timeout: int):
    parsed = urllib.parse.urlparse(url)
    req = urllib.request.Request(url, headers={"User-Agent": "Development-Orchestra-Recon/1.2"})
    if parsed.hostname in ("127.0.0.1", "localhost", "::1"):
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        return opener.open(req, timeout=timeout)
    return urllib.request.urlopen(req, timeout=timeout)


def _render_dom_chromium(url: str, timeout: int) -> str | None:
    browser = shutil.which("chromium") or shutil.which("google-chrome") or shutil.which("chromium-browser")
    if not browser:
        return None
    try:
        res = subprocess.run(
            [
                browser,
                "--headless",
                "--no-sandbox",
                "--disable-gpu",
                "--virtual-time-budget=2500",
                "--dump-dom",
                url,
            ],
            capture_output=True,
            text=True,
            timeout=max(timeout, 20),
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout[:2 * 1024 * 1024]
    except (subprocess.SubprocessError, OSError):
        return None
    return None


def _extract_design_tokens(css_blobs: list[str], stylesheets: list[str]) -> dict:
    combined = "\n".join(css_blobs)
    css_vars = dict(re.findall(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;}{]+);", combined)[:80])
    colors = sorted(set(re.findall(r"#[0-9a-fA-F]{3,8}\b", combined)))[:40]
    keyframes = sorted(set(re.findall(r"@keyframes\s+([a-zA-Z0-9_-]+)", combined)))
    fonts = sorted(set(re.findall(r"font-family\s*:\s*([^;}{]+);", combined)))[:20]
    google_fonts = [href for href in stylesheets if "fonts.googleapis.com" in href or "fonts.bunny.net" in href]
    sticky_count = len(re.findall(r"position\s*:\s*sticky\b", combined))
    return {
        "css_custom_properties": css_vars,
        "colors_detected": colors,
        "keyframes": keyframes,
        "sticky_rules_count": sticky_count,
        "font_families": fonts,
        "font_stylesheets": google_fonts,
    }


def _extract_api_hints(blobs: list[str]) -> list[str]:
    combined = "\n".join(blobs)
    patterns = re.findall(
        r"""(?:fetch|axios\.[a-z]+)\(\s*['"`]((?:https?://[^'"`]+|/api/[^'"`]+|/graphql[^'"`]*))['"`]""",
        combined,
    )
    ws_urls = re.findall(r"""['"`](wss?://[^'"`\s]+)['"`]""", combined)
    return sorted(set(patterns + ws_urls))[:30]


def detect_stack(html: str, headers: dict[str, str], scripts: list[str], parser: _PageInspector) -> list[str]:
    markers: list[str] = []
    joined_scripts = " ".join(scripts).lower()
    joined_videos = " ".join(parser.video_embeds).lower()
    html_lower = html.lower()
    checks = [
        ("Next.js", "__NEXT_DATA__" in html or "/_next/static/" in joined_scripts or "next" in headers.get("x-powered-by", "").lower()),
        ("Nuxt", "__NUXT__" in html or "/_nuxt/" in joined_scripts),
        ("Astro", "astro-island" in html or "/_astro/" in joined_scripts or "astro" in html_lower and "data-astro-" in html_lower),
        ("React", "data-reactroot" in html or "react" in joined_scripts),
        ("Vue", "data-v-" in html or "vue" in joined_scripts),
        ("Angular", "ng-version" in html),
        ("SvelteKit", "__sveltekit" in html or "/_app/immutable/" in joined_scripts),
        ("Vite", "/@vite/" in joined_scripts or 'type="module"' in html),
        ("Tailwind CSS", bool(re.search(r'class="[^"]*\b(?:flex|grid|px-\d|py-\d|text-\w+-\d{3})\b', html))),
        ("Three.js / WebGL", "three" in joined_scripts or "three" in html_lower or parser.canvas_count > 0),
        ("GSAP / Motion", "gsap" in joined_scripts or "framer-motion" in joined_scripts or "lenis" in joined_scripts),
        ("Vimeo", "vimeo.com" in joined_videos or "vimeo.com" in joined_scripts or "player.vimeo.com" in html_lower),
        ("PWA", bool(parser.manifest_href) or "serviceworker" in html_lower),
        ("Open Graph", any(k.startswith("og:") for k in parser.metas)),
        ("Priority Hints", bool(parser.priority_hints)),
        ("Cloudflare", "cloudflare" in headers.get("server", "").lower() or "cloudflareinsights.com" in joined_scripts),
    ]
    for label, matched in checks:
        if matched:
            markers.append(label)
    return markers


def _probe_playwright_deep(
    url: str,
    timeout: int,
    out_dir: Path | None,
    scroll_frames: int,
    inspect_webgl: bool,
) -> dict:
    """Optional Node/Playwright Chromium deep probe for scroll keyframes, computed layout geometry, and WebGL calls."""
    node_bin = shutil.which("node")
    if not node_bin:
        return {}
    js_script = """
const { chromium } = require('playwright');
(async () => {
  const url = process.env.RECON_URL;
  const framesN = parseInt(process.env.RECON_FRAMES || '0', 10);
  const outDir = process.env.RECON_OUT || '';
  const probeGl = process.env.RECON_WEBGL === '1';
  const browser = await chromium.launch({
    executablePath: ['/usr/bin/chromium','/usr/bin/google-chrome','/usr/bin/chromium-browser'].find((p) => require('fs').existsSync(p)),
    headless: true,
    args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader'],
  });
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await ctx.newPage();
  if (probeGl) {
    await page.addInitScript(() => {
      window.__reconGl = { contexts: [], shaderSources: 0, viewports: [] };
      const orig = HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext = function(t, ...rest) {
        if (typeof t === 'string' && t.includes('webgl')) window.__reconGl.contexts.push(t);
        const c = orig.call(this, t, ...rest);
        if (c && typeof t === 'string' && t.includes('webgl') && !c.__hooked) {
          c.__hooked = true;
          if (typeof c.shaderSource === 'function') {
            const oS = c.shaderSource.bind(c);
            c.shaderSource = (...a) => { window.__reconGl.shaderSources++; return oS(...a); };
          }
        }
        return c;
      };
    });
  }
  await page.goto(url, { waitUntil: 'networkidle', timeout: 25000 });
  const layoutGeometry = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('header,main,section,footer').forEach((el) => {
      const r = el.getBoundingClientRect();
      const cs = getComputedStyle(el);
      out.push({
        tag: el.tagName.toLowerCase(),
        id: el.id || '',
        rect: { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height) },
        position: cs.position,
        fontFamily: cs.fontFamily.slice(0, 64),
        fontSizePx: cs.fontSize,
        color: cs.color,
        backgroundColor: cs.backgroundColor,
      });
    });
    return out.slice(0, 40);
  });
  const keyframes = [];
  if (framesN > 0) {
    const fs = require('fs');
    const path = require('path');
    if (outDir) fs.mkdirSync(path.join(outDir, 'keyframes'), { recursive: true });
    const maxY = await page.evaluate(() => Math.max(1, document.documentElement.scrollHeight - window.innerHeight));
    for (let i = 0; i <= framesN; i++) {
      const frac = i / framesN;
      await page.evaluate((y) => window.scrollTo(0, y), Math.round(maxY * frac));
      await page.waitForTimeout(180);
      const snap = await page.evaluate((f) => ({
        scroll_pct: Math.round(f * 100),
        scroll_y: Math.round(window.scrollY),
        visible_sections: Array.from(document.querySelectorAll('section,footer')).filter((s) => {
          const r = s.getBoundingClientRect();
          return r.top < window.innerHeight && r.bottom > 0;
        }).map((s) => s.id || s.tagName.toLowerCase()),
        active_classes: Array.from(document.querySelectorAll('[class*="is-"]')).map((e) => (e.id || e.tagName.toLowerCase()) + ':' + Array.from(e.classList).filter((c) => c.startsWith('is-')).join(',')).slice(0, 20),
      }), frac);
      keyframes.push(snap);
      if (outDir) await page.screenshot({ path: path.join(outDir, 'keyframes', `frame_${String(i).padStart(2, '0')}.png`) });
    }
  }
  const webglProfile = probeGl ? await page.evaluate(() => window.__reconGl || null) : null;
  await browser.close();
  console.log(JSON.stringify({ layout_geometry: layoutGeometry, keyframes, webgl_profile: webglProfile }));
})().catch((e) => { console.error(e.message); process.exit(1); });
"""
    import os
    env = dict(os.environ)
    env["RECON_URL"] = url
    env["RECON_FRAMES"] = str(scroll_frames)
    env["RECON_OUT"] = str(out_dir or "")
    env["RECON_WEBGL"] = "1" if inspect_webgl else "0"
    try:
        res = subprocess.run(
            [node_bin, "-e", js_script],
            capture_output=True,
            text=True,
            env=env,
            timeout=max(timeout * 3, 45),
        )
        if res.returncode == 0 and res.stdout.strip():
            return json.loads(res.stdout.splitlines()[-1])
    except (subprocess.SubprocessError, OSError, json.JSONDecodeError):
        return {}
    return {}


def inspect_url(
    url: str,
    timeout: int = 10,
    render: bool = False,
    out_dir: Path | None = None,
    scroll_frames: int = 0,
    inspect_webgl: bool = False,
) -> dict:
    with _open_url(url, timeout=timeout) as resp:
        raw_headers = {k.lower(): v for k, v in resp.headers.items()}
        for sensitive in ("set-cookie", "authorization", "cookie"):
            if sensitive in raw_headers:
                raw_headers[sensitive] = "<REDACTED>"
        static_html = resp.read(1024 * 1024).decode("utf-8", errors="replace")
        status = resp.status

    rendered_dom = _render_dom_chromium(url, timeout) if render else None
    html_to_parse = rendered_dom or static_html

    parser = _PageInspector()
    parser.feed(html_to_parse)

    stylesheets = [l["href"] for l in parser.links if "stylesheet" in l.get("rel", "") and l.get("href")]
    css_blobs = list(parser.inline_styles)
    fetched_css: list[tuple[str, str]] = []
    for idx, href in enumerate(stylesheets[:8]):
        abs_css = urllib.parse.urljoin(url, href)
        try:
            with _open_url(abs_css, timeout=min(timeout, 5)) as css_resp:
                css_txt = css_resp.read(512 * 1024).decode("utf-8", errors="replace")
                css_blobs.append(css_txt)
                fetched_css.append((f"sheet_{idx}.css", css_txt))
        except (urllib.error.URLError, OSError):
            pass

    design_tokens = _extract_design_tokens(css_blobs, stylesheets)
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
    deep_probe: dict = {}
    if render or scroll_frames > 0 or inspect_webgl:
        deep_probe = _probe_playwright_deep(url, timeout, out_dir, scroll_frames, inspect_webgl)

    report = {
        "url": url,
        "http_status": status,
        "render_mode": "headless-chromium" if rendered_dom else "static-html",
        "title": parser.title,
        "detected_stack": detect_stack(html_to_parse, raw_headers, parser.scripts, parser),
        "meta": parser.metas,
        "canonical": next((l["href"] for l in parser.links if l.get("rel") == "canonical"), None),
        "pwa_manifest": parser.manifest_href,
        "priority_hints": parser.priority_hints[:20],
        "layout_sections": parser.sections[:60],
        "headings_outline": parser.headings[:40],
        "interactive_controls": parser.interactive_controls[:50],
        "design_tokens": design_tokens,
        "layout_geometry": deep_probe.get("layout_geometry", []),
        "keyframes": deep_probe.get("keyframes", []),
        "webgl_profile": deep_probe.get("webgl_profile"),
        "svg_count": parser.svg_count,
        "canvas_count": parser.canvas_count,
        "video_embeds": parser.video_embeds[:20],
        "images_sample": parser.image_srcs[:30],
        "stylesheets": stylesheets[:20],
        "scripts_count": len(parser.scripts),
        "scripts_sample": parser.scripts[:20],
        "api_hints": _extract_api_hints(parser.inline_scripts + [html_to_parse]),
        "json_ld_count": len(parser.json_ld),
        "security_headers": security_headers,
    }

    if out_dir is not None:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "rendered.html").write_text(html_to_parse, encoding="utf-8")
        (out_dir / "design-tokens.json").write_text(json.dumps(design_tokens, indent=2) + "\n", encoding="utf-8")
        (out_dir / "blueprint.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        if deep_probe.get("keyframes"):
            (out_dir / "keyframes.json").write_text(json.dumps(deep_probe["keyframes"], indent=2) + "\n", encoding="utf-8")
        styles_dir = out_dir / "styles"
        styles_dir.mkdir(exist_ok=True)
        for fname, css_txt in fetched_css:
            (styles_dir / fname).write_text(css_txt, encoding="utf-8")
        if parser.inline_styles:
            (styles_dir / "inline.css").write_text("\n\n".join(parser.inline_styles), encoding="utf-8")
        report["snapshot_dir"] = str(out_dir)

    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect an authorized website URL (read-only)")
    parser.add_argument("url", help="Target http(s) URL (must be owned or authorized)")
    parser.add_argument("--timeout", type=int, default=10)
    parser.add_argument("--render", action="store_true", help="Render JS via local headless Chromium when available")
    parser.add_argument("--scroll-frames", type=int, default=0, help="Capture N scroll keyframes (0..100%%) via Playwright when available")
    parser.add_argument("--inspect-webgl", action="store_true", help="Probe WebGL contexts and shader invocations when Playwright is available")
    parser.add_argument("--out", default="", help="Optional output directory to save rendered.html, styles/, design-tokens.json, blueprint.json")
    args = parser.parse_args()
    if not args.url.startswith(("http://", "https://")):
        print("Error: URL must start with http:// or https://")
        return 2
    out_dir = Path(args.out).resolve() if args.out else None
    try:
        report = inspect_url(
            args.url,
            timeout=args.timeout,
            render=args.render,
            out_dir=out_dir,
            scroll_frames=args.scroll_frames,
            inspect_webgl=args.inspect_webgl,
        )
    except urllib.error.URLError as exc:
        print(json.dumps({"url": args.url, "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
