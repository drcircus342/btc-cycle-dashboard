#!/usr/bin/env python3
"""Submit URLs of bitcyclelab.com to IndexNow (Bing, Naver, Yandex, Seznam ...).

IndexNow is a single POST that tells every participating search engine which
URLs were added or changed. The site proves ownership with a key file at the
site root, `<32-hex-key>.txt`, whose content is the key itself.

Usage (run after the change is deployed to https://www.bitcyclelab.com):
    python3 tools/ping-indexnow.py                      # sitemap.xml의 한국어 URL 전체
    python3 tools/ping-indexnow.py --lang all           # 6개국어 전체 URL
    python3 tools/ping-indexnow.py --changed-since 2026-12-26
    python3 tools/ping-indexnow.py --urls https://www.bitcyclelab.com/pulse.html
    python3 tools/ping-indexnow.py --dry-run            # 보내지 않고 목록만 확인
    python3 tools/ping-indexnow.py --check-key          # 키 파일 HTTP 200 확인 후 전송

Options:
    --sitemap PATH_OR_URL  sitemap source (default: repo sitemap.xml)
    --lang ko|all          ko = 한국어 페이지만 (default), all = 전 언어
    --changed-since DATE   sitemap <lastmod> >= DATE (YYYY-MM-DD) only
    --batch-size N         URLs per request (default 10000, IndexNow max)
    --timeout SEC          HTTP timeout (default 30)
    --key HEX              32-hex key override (default: auto-detect key file)

Exit code 0 when every request returns HTTP 200 or 202.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.bitcyclelab.com"
HOST = "www.bitcyclelab.com"
ENDPOINT = "https://api.indexnow.org/indexnow"
USER_AGENT = "bitcyclelab-indexnow-ping/1.0 (+https://www.bitcyclelab.com/)"

KEY_FILE_RE = re.compile(r"^([0-9a-f]{32})\.txt$")
HREFLANG_PATH_RE = re.compile(r"^https?://[^/]+/(en|de|ja|es|zh)(/|$)")
# robots.txt Disallow: /404.html
ALWAYS_SKIP = {f"{SITE}/404.html"}


def find_key() -> tuple[str, Path]:
    """Locate the IndexNow key file in the repo root and verify its content."""
    candidates = []
    for p in sorted(ROOT.iterdir()):
        m = KEY_FILE_RE.match(p.name)
        if m and p.is_file():
            candidates.append((m.group(1), p))
    if not candidates:
        sys.exit(f"IndexNow key file (<32-hex>.txt) not found in {ROOT}")
    if len(candidates) > 1:
        names = ", ".join(p.name for _, p in candidates)
        sys.exit(f"Multiple IndexNow key files found: {names}. Pass --key explicitly.")
    key, path = candidates[0]
    content = path.read_text(encoding="utf-8").strip()
    if content != key:
        sys.exit(f"{path.name} content does not match its file name.")
    return key, path


def load_sitemap(source: str) -> str:
    if source.startswith(("http://", "https://")):
        req = urllib.request.Request(source, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read().decode("utf-8", errors="replace")
    return Path(source).read_text(encoding="utf-8")


def sitemap_entries(xml_text: str) -> list[tuple[str, str]]:
    """Return [(loc, lastmod)] from a sitemap.xml."""
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    root = ET.fromstring(xml_text.lstrip("\ufeff"))
    out: list[tuple[str, str]] = []
    for url in root.findall("sm:url", ns):
        loc_el = url.find("sm:loc", ns)
        if loc_el is None or not loc_el.text:
            continue
        lastmod_el = url.find("sm:lastmod", ns)
        out.append((loc_el.text.strip(), (lastmod_el.text or "").strip() if lastmod_el is not None else ""))
    return out


def filter_urls(
    entries: list[tuple[str, str]],
    lang: str,
    changed_since: str | None,
) -> list[str]:
    urls: list[str] = []
    for loc, lastmod in entries:
        if loc in ALWAYS_SKIP:
            continue
        if not loc.startswith(SITE + "/"):
            continue
        if lang == "ko" and HREFLANG_PATH_RE.match(loc):
            continue
        if changed_since and (not lastmod or lastmod[:10] < changed_since):
            continue
        urls.append(loc)
    # keep sitemap order, drop duplicates
    seen: set[str] = set()
    return [u for u in urls if not (u in seen or seen.add(u))]


def check_key_location(key_location: str, key: str, timeout: int) -> None:
    req = urllib.request.Request(key_location, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace").strip()
            print(f"keyLocation {key_location} -> HTTP {resp.status}")
            if resp.status != 200 or body != key:
                sys.exit(
                    f"key file mismatch: HTTP {resp.status}, body={body!r} (배포 후 다시 확인하세요)"
                )
    except urllib.error.HTTPError as e:
        sys.exit(f"keyLocation {key_location} -> HTTP {e.code} (키 파일이 배포되지 않았습니다)")
    except urllib.error.URLError as e:
        sys.exit(f"keyLocation {key_location} request failed: {e}")


def post_batch(urls: list[str], key: str, key_location: str, timeout: int) -> int:
    payload = {
        "host": HOST,
        "key": key,
        "keyLocation": key_location,
        "urlList": urls,
    }
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=data,
        method="POST",
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            code = resp.status
            body = resp.read().decode("utf-8", errors="replace").strip()
            print(f"POST {ENDPOINT} ({len(urls)} URLs) -> HTTP {code} {body[:300]}")
            return code
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace").strip()
        print(f"POST {ENDPOINT} ({len(urls)} URLs) -> HTTP {e.code} {body[:300]}", file=sys.stderr)
        return e.code
    except urllib.error.URLError as e:
        print(f"POST {ENDPOINT} failed: {e}", file=sys.stderr)
        return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Submit bitcyclelab.com URLs to IndexNow")
    ap.add_argument("--sitemap", default=str(ROOT / "sitemap.xml"), help="sitemap.xml path or URL")
    ap.add_argument("--lang", choices=["ko", "all"], default="ko")
    ap.add_argument("--changed-since", default=None, help="YYYY-MM-DD lower bound on sitemap lastmod")
    ap.add_argument("--urls", nargs="+", default=None, help="explicit URL list (skips sitemap)")
    ap.add_argument("--batch-size", type=int, default=10000)
    ap.add_argument("--timeout", type=int, default=30)
    ap.add_argument("--key", default=None)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check-key", action="store_true")
    args = ap.parse_args()

    if args.key:
        key = args.key
        if not re.fullmatch(r"[0-9a-f]{32}", key):
            sys.exit("--key must be 32 lowercase hex characters")
    else:
        key, _ = find_key()
    key_location = f"{SITE}/{key}.txt"

    if args.urls:
        urls = []
        for u in args.urls:
            if not u.startswith(SITE + "/") or u in ALWAYS_SKIP:
                sys.exit(f"URL must belong to {SITE}/ and be indexable: {u}")
            urls.append(u)
    else:
        entries = sitemap_entries(load_sitemap(args.sitemap))
        urls = filter_urls(entries, args.lang, args.changed_since)

    if not urls:
        print("No URLs to submit.")
        return 0

    print(f"IndexNow key: {key}")
    print(f"keyLocation : {key_location}")
    print(f"URLs        : {len(urls)}")
    for u in urls:
        print(f"  {u}")
    if args.dry_run:
        print("(dry run — nothing sent)")
        return 0

    if args.check_key:
        check_key_location(key_location, key, args.timeout)

    codes = []
    for i in range(0, len(urls), args.batch_size):
        batch = urls[i : i + args.batch_size]
        codes.append(post_batch(batch, key, key_location, args.timeout))

    ok = all(c in (200, 202) for c in codes)
    print("Result:", "OK" if ok else f"FAILED ({codes})")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
