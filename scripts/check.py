#!/usr/bin/env python3
"""Validate Awesome Pion formatting, public hygiene, TOC anchors, and live links."""

from __future__ import annotations

import argparse
import concurrent.futures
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
        if path.suffix not in (".md", ".yml", ".yaml"):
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
        for _, u in found:
            all_urls.add(u)
            if not in_pkg_block:
                curated_urls.add(u)

        if line.startswith("- [") and found:
            first_url = found[0][1]
            if first_url in primary_urls:
                errors.append(
                    f"README.md:{idx}: duplicate entry URL {first_url} (first seen at line {primary_urls[first_url]})"
                )
            else:
                primary_urls[first_url] = idx

    # 5. Optional live unauthenticated link check (catches 404 / private repos)
    targets = all_urls if args.check_all_links else (curated_urls if args.check_links else set())
    if targets:
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            for url, status in pool.map(check_url, sorted(targets)):
                if status != 200:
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
