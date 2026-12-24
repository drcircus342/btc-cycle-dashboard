#!/usr/bin/env python3
"""Build the Korean RSS 2.0 feed (rss.xml) for bitcyclelab.com.

Pulls <title>, <meta name="description"> and the last commit date
(`git log -1 --format=%aD`) from the Korean core pages and Korean guides,
then writes a deterministic RSS 2.0 file at the repo root.

Usage:
    python3 tools/build-rss.py
"""
from __future__ import annotations

import html
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime, parsedate_to_datetime
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.bitcyclelab.com"
RSS_URL = f"{SITE}/rss.xml"
OUT_PATH = ROOT / "rss.xml"

CHANNEL_TITLE = "비트사이클(bitcyclelab) | 비트코인 사이클 대시보드"
CHANNEL_LINK = f"{SITE}/"
CHANNEL_DESCRIPTION = (
    "비트코인 바닥·과열 점수, 200주선·MVRV Z·공포탐욕지수와 시장 펄스를 한눈에 보는 무료 대시보드입니다."
)
CHANNEL_LANGUAGE = "ko"

MAX_ITEMS = 40

# (repo-relative file path, public URL path)
CORE_PAGES: list[tuple[str, str]] = [
    ("index.html", "/"),
    ("pulse.html", "/pulse.html"),
    ("bottom.html", "/bottom.html"),
    ("peak.html", "/peak.html"),
    ("halving.html", "/halving.html"),
    ("wallets.html", "/wallets.html"),
    ("altcoins.html", "/altcoins.html"),
    ("cashflow.html", "/cashflow.html"),
    ("why-bitcoin.html", "/why-bitcoin.html"),
    ("about.html", "/about.html"),
]

GUIDES_DIR = "guides"
KST = timezone(timedelta(hours=9))


class HeadParser(HTMLParser):
    """Collect <title> text and the first meta description content."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._in_title = False
        self._title_parts: list[str] = []
        self.title: str | None = None
        self.description: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "title" and self.title is None:
            self._in_title = True
        elif tag == "meta" and self.description is None:
            attr = {k.lower(): (v or "") for k, v in attrs}
            if attr.get("name", "").lower() == "description" and attr.get("content", "").strip():
                self.description = attr["content"]

    def handle_endtag(self, tag: str) -> None:
        if tag == "title" and self._in_title:
            self._in_title = False
            if self.title is None:
                self.title = "".join(self._title_parts)

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._title_parts.append(data)


def clean_text(value: str) -> str:
    """Normalize whitespace and strip any stray tags for clean plain text."""
    value = html.unescape(value)
    value = re.sub(r"<[^>]+>", " ", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def parse_head(path: Path) -> tuple[str, str]:
    parser = HeadParser()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    title = clean_text(parser.title or "")
    description = clean_text(parser.description or "")
    return title, description


def git_last_commit_date(rel_path: str) -> datetime | None:
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%aD", "--", rel_path],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    raw = out.stdout.strip()
    if out.returncode != 0 or not raw:
        return None
    try:
        return parsedate_to_datetime(raw)
    except (TypeError, ValueError):
        return None


def file_mtime(path: Path) -> datetime:
    return datetime.fromtimestamp(path.stat().st_mtime, tz=KST)


def resolve_date(rel_path: str, path: Path, now: datetime) -> datetime:
    dt = git_last_commit_date(rel_path) or file_mtime(path)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=KST)
    # Never emit a future date; clamp to the build time.
    return min(dt, now)


def collect_entries(now: datetime) -> list[dict[str, object]]:
    entries: list[dict[str, object]] = []

    sources: list[tuple[str, str]] = list(CORE_PAGES)
    guides_dir = ROOT / GUIDES_DIR
    if guides_dir.is_dir():
        for guide in sorted(guides_dir.glob("*.html")):
            if guide.name == "index.html":
                continue
            sources.append((f"{GUIDES_DIR}/{guide.name}", f"/{GUIDES_DIR}/{guide.name}"))

    for rel_path, url_path in sources:
        path = ROOT / rel_path
        if not path.is_file():
            print(f"skip (missing): {rel_path}", file=sys.stderr)
            continue
        title, description = parse_head(path)
        if not title:
            print(f"skip (no <title>): {rel_path}", file=sys.stderr)
            continue
        link = f"{SITE}{url_path}"
        entries.append(
            {
                "title": title,
                "link": link,
                "description": description,
                "pub_date": resolve_date(rel_path, path, now),
                "rel_path": rel_path,
            }
        )

    # Newest first; path breaks ties so output is stable across runs.
    entries.sort(key=lambda e: (e["pub_date"], e["rel_path"]), reverse=True)
    return entries[:MAX_ITEMS]


def build_xml(entries: list[dict[str, object]], now: datetime) -> bytes:
    ET.register_namespace("atom", "http://www.w3.org/2005/Atom")
    rss = ET.Element("rss", {"version": "2.0"})

    channel = ET.SubElement(rss, "channel")
    ET.SubElement(channel, "title").text = CHANNEL_TITLE
    ET.SubElement(channel, "link").text = CHANNEL_LINK
    ET.SubElement(channel, "description").text = CHANNEL_DESCRIPTION
    ET.SubElement(channel, "language").text = CHANNEL_LANGUAGE
    ET.SubElement(channel, "lastBuildDate").text = format_datetime(now.astimezone(KST))
    ET.SubElement(
        channel,
        "{http://www.w3.org/2005/Atom}link",
        {"href": RSS_URL, "rel": "self", "type": "application/rss+xml"},
    )

    for entry in entries:
        item = ET.SubElement(channel, "item")
        ET.SubElement(item, "title").text = str(entry["title"])
        ET.SubElement(item, "link").text = str(entry["link"])
        ET.SubElement(item, "guid", {"isPermaLink": "true"}).text = str(entry["link"])
        ET.SubElement(item, "description").text = str(entry["description"])
        ET.SubElement(item, "pubDate").text = format_datetime(
            entry["pub_date"].astimezone(KST)  # type: ignore[union-attr]
        )

    ET.indent(rss, space="  ")
    body = ET.tostring(rss, encoding="unicode")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n' + body + "\n").encode("utf-8")


def main() -> int:
    now = datetime.now(timezone.utc).replace(microsecond=0)
    entries = collect_entries(now)
    if not entries:
        print("no entries collected", file=sys.stderr)
        return 1
    xml_bytes = build_xml(entries, now)
    OUT_PATH.write_bytes(xml_bytes)
    print(f"wrote {OUT_PATH.relative_to(ROOT)}: {len(entries)} items, {len(xml_bytes)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
