#!/usr/bin/env python3
"""Validate Awesome Pion formatting, public hygiene, TOC anchors, site CSP rules and live links."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

# Generic local/private leak patterns (no repository or host names).
GENERIC_LEAK_PATTERNS = [
    r"(?:^|[\s`'\"(])/(?:Users|home|root)/[A-Za-z0-9._-]+/",
    r"https?://(?:127\.0\.0\.1|localhost|10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)(?:[:/]|$)",
    r"https?://[A-Za-z0-9.-]+\.(?:internal|local|lan)(?:[:/]|$)",
]

LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
HTML_URL_RE = re.compile(r'(?:src|srcset|href)="(https?://[^"\s]+)"')
LEAK_SCAN_SUFFIXES = (".md", ".yml", ".yaml", ".json", ".html", ".js", ".css", ".svg", ".py")

# Served by .github/workflows/pages.yml once the site is deployed from main; a miss is a warning.
PENDING_DEPLOY_PREFIXES = ("https://afk-surf.github.io/pion-awesome/",)

SITE = ROOT / "site"
SITE_FORBIDDEN = [
    (re.compile(r"<script(?![^>]*\bsrc=)[^>]*>", re.I), "inline <script>"),
    (re.compile(r"<style\b", re.I), "inline <style>"),
    (re.compile(r"\sstyle\s*=", re.I), "inline style= attribute"),
    (re.compile(r"\son[a-z]+\s*=", re.I), "inline event handler attribute"),
]
SITE_JS_FORBIDDEN = [
    (re.compile(r"\.innerHTML\b|\.outerHTML\s*=|insertAdjacentHTML|document\.write|\beval\(|new Function\("), "unsafe DOM/eval API"),
]


def check_site() -> list[str]:
    errors: list[str] = []
    index = SITE / "index.html"
    if not index.exists():
        return ["site/index.html: missing"]
    html = index.read_text(encoding="utf-8")
    csp = re.search(r'http-equiv="Content-Security-Policy"\s+content="([^"]+)"', html)
    if not csp:
        errors.append("site/index.html: missing Content-Security-Policy meta tag")
    else:
        policy = csp.group(1)
        for need in ("default-src 'none'", "script-src 'self'", "style-src 'self'"):
            if need not in policy:
                errors.append(f"site/index.html: CSP must contain {need}")
        if "unsafe-" in policy:
            errors.append("site/index.html: CSP must not allow unsafe-* sources")
    for path in sorted(SITE.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        for pat, what in SITE_FORBIDDEN:
            m = pat.search(text)
            if m:
                errors.append(f"{path.relative_to(ROOT)}: {what}: {m.group(0).strip()}")
        for ref in re.findall(r'(?:src|href)="(?![a-z][a-z0-9+.-]*:|#)([^"]+)"', text):
            if not (path.parent / ref.split("?")[0]).exists():
                errors.append(f"{path.relative_to(ROOT)}: missing local file {ref}")
    for path in sorted(SITE.rglob("*.js")):
        text = path.read_text(encoding="utf-8")
        for pat, what in SITE_JS_FORBIDDEN:
            m = pat.search(text)
            if m:
                errors.append(f"{path.relative_to(ROOT)}: {what}: {m.group(0)}")
    eco = SITE / "data" / "ecosystem.json"
    if eco.exists():
        data = json.loads(eco.read_text(encoding="utf-8"))
        for group in data.get("groups", []):
            for entry in group.get("entries", []):
                for key in ("light", "dark"):
                    rel = (entry.get("shots") or {}).get(key)
                    if rel and not (SITE / rel).is_file():
                        errors.append(f"site/data/ecosystem.json: {entry['name']}: missing site/{rel}")
    return errors
ANCHOR_RE = re.compile(r"\[([^\]]+)\]\(#([A-Za-z0-9_-]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


def github_slug(heading: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", heading)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.strip().lower()
    out: list[str] = []
    for ch in text:
        if ch.isalnum() or ch in (" ", "-"):
            out.append("-" if ch == " " else ch)
    return "".join(out)


def check_url(url: str) -> tuple[str, int | str]:
    headers = {"User-Agent": "pion-awesome-link-check/1.0"}
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return url, resp.status
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 405):
                continue
            return url, exc.code
        except Exception as exc:
            if method == "HEAD":
                continue
            return url, str(exc)
    return url, "unreachable"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-links",
        action="store_true",
        help="Perform live unauthenticated HTTP checks on all curated external links",
    )
    parser.add_argument(
        "--check-all-links",
        action="store_true",
        help="Perform live unauthenticated HTTP checks on every link including all package URLs",
    )
    args = parser.parse_args()

    text = README.read_text(encoding="utf-8")
    lines = text.splitlines()
    errors: list[str] = []

    # 1. Generic local/private path & RFC1918 URL scan across tracked text files
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix not in LEAK_SCAN_SUFFIXES or path.name == "check.py":
            continue
        content = path.read_text(encoding="utf-8", errors="replace")
        for pat in GENERIC_LEAK_PATTERNS:
            m = re.search(pat, content, flags=re.IGNORECASE | re.MULTILINE)
            if m:
                errors.append(
                    f"{path.relative_to(ROOT)}: local or private address reference: {m.group(0).strip()}"
                )

    # 2. Trailing whitespace & awesome badge
    if "awesome.re/badge.svg" not in text:
        errors.append("README.md: missing Awesome badge")
    for idx, line in enumerate(lines, 1):
        if line.endswith(" ") or line.endswith("\t"):
            errors.append(f"README.md:{idx}: trailing whitespace")

    # 3. Heading slug registry and TOC anchor check
    slugs: set[str] = set()
    in_code = False
    for line in lines:
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        hm = HEADING_RE.match(line)
        if hm:
            slugs.add(github_slug(hm.group(2)))

    for idx, line in enumerate(lines, 1):
        for _, anchor in ANCHOR_RE.findall(line):
            if anchor not in slugs:
                errors.append(
                    f"README.md:{idx}: broken internal anchor #{anchor}"
                )

    # 4. Duplicate bullet-entry primary URL check & link collection
    primary_urls: dict[str, int] = {}
    curated_urls: set[str] = set()
    all_urls: set[str] = set()
    in_pkg_block = False
    for idx, line in enumerate(lines, 1):
        if "<!-- BEGIN:PION-PACKAGES -->" in line:
            in_pkg_block = True
        elif "<!-- END:PION-PACKAGES -->" in line:
            in_pkg_block = False

        found = LINK_RE.findall(line)
        for u in [u for _, u in found] + HTML_URL_RE.findall(line):
            all_urls.add(u)
            if not in_pkg_block:
                curated_urls.add(u)

        if (line.startswith("- [") or line.startswith("| [")) and found:
            first_url = found[0][1]
            if first_url in primary_urls:
                errors.append(
                    f"README.md:{idx}: duplicate entry URL {first_url} (first seen at line {primary_urls[first_url]})"
                )
            else:
                primary_urls[first_url] = idx

    # 5. Site rules: strict CSP, no inline script/style/handlers, local files exist
    errors.extend(check_site())

    # 6. Optional live unauthenticated link check (catches 404 / private repos)
    targets = all_urls if args.check_all_links else (curated_urls if args.check_links else set())
    if targets:
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            for url, status in pool.map(check_url, sorted(targets)):
                if status == 200:
                    continue
                if url.startswith(PENDING_DEPLOY_PREFIXES):
                    print(f"WARNING: not deployed yet ({status}): {url}", file=sys.stderr)
                else:
                    errors.append(f"Link check failed ({status}): {url}")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(
        f"OK: validated {len(primary_urls)} entries, {len(slugs)} headings, {len(all_urls)} URLs"
        + (f" ({len(targets)} checked live)" if targets else "")
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
