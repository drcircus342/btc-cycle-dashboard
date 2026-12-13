#!/usr/bin/env python3
"""Leaf-block segment extractor shared by extract.py and build.py.

A "segment" is the innerHTML of the outermost leaf block element: an element whose
tag is in TEXT_TAGS, that contains no block-level child, and that is not nested
inside another element that qualifies the same way.  Translations replace the whole
innerHTML, so inline markup (<strong>, <a>, <br> …) travels with the text.
"""
import re
from html.parser import HTMLParser

INLINE = {"a", "strong", "em", "span", "b", "i", "code", "br", "small", "sup", "sub", "u",
          "mark", "abbr", "time", "kbd", "s", "del", "ins", "bdi", "bdo", "wbr", "q", "cite"}
# tags whose text is worth translating when they are leaf blocks
TEXT_TAGS = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "li", "td", "th", "button", "label",
             "figcaption", "div", "option", "summary", "legend", "dt", "dd", "caption",
             "blockquote", "a", "span", "option"}
BLOCK_TEXT = TEXT_TAGS - INLINE
SKIP_TAGS = {"script", "style", "svg", "noscript", "template"}
VOID = {"br", "img", "input", "meta", "link", "hr", "source", "area", "base", "col",
        "embed", "param", "track", "wbr"}
TRANSLATABLE = re.compile(r"[A-Za-z\u00c0-\u024f\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]")
TAG_ONLY = re.compile(r"^(?:\s*<[^>]+>\s*)*$")
ANY_TAG = re.compile(r"<[^>]*>")


def tag_only(inner):
    """True when the segment holds nothing but whitespace and tags.

    Written as a tag-strip rather than the once-used TAG_ONLY regex: that pattern
    backtracks exponentially on a segment carrying many sibling tags (the wallet
    gauge rows), which hung the extractor. The result is identical.
    """
    return ANY_TAG.sub("", inner).strip() == ""


class _Parser(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.text = text
        self.line_starts = [0]
        for m in re.finditer("\n", text):
            self.line_starts.append(m.end())
        self.stack = []
        self.found = []          # (start, end, tag, inner)
        self.skip = 0
        self.title_open = None

    # ---- helpers
    def off(self):
        line, col = self.getpos()
        return self.line_starts[line - 1] + col

    def after_open_tag(self):
        return self.text.index(">", self.off()) + 1

    def end_tag_start(self, tag):
        m = re.compile(r"</%s\s*>" % re.escape(tag), re.I).search(self.text, self.off())
        if not m:
            m = re.compile(r"</%s\b" % re.escape(tag), re.I).search(self.text, self.off())
        return None if not m else (m.start(), m.end())

    # ---- parser callbacks
    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip += 1
            return
        if self.skip:
            return
        if tag == "title":
            self.title_open = self.after_open_tag()
            return
        if tag in VOID:
            return
        if tag not in INLINE:
            for fr in self.stack:
                fr["has_block"] = True
        self.stack.append({"tag": tag, "inner": self.after_open_tag(), "has_block": False})

    def handle_startendtag(self, tag, attrs):
        return

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS:
            self.skip = max(0, self.skip - 1)
            return
        if tag == "title":
            self.title_open = None
            return
        if self.skip or tag in VOID:
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                fr = self.stack[i]
                del self.stack[i:]
                end = self.end_tag_start(tag)
                if not end:
                    return
                if tag in TEXT_TAGS and not fr["has_block"]:
                    self._record(fr["inner"], end[0], tag)
                return

    def _record(self, start, end, tag):
        inner = self.text[start:end]
        if not TRANSLATABLE.search(inner) or tag_only(inner):
            return
        self.found.append((start, end, tag, inner))


def segments(text):
    """Return ordered list of dicts {start, end, tag, inner} (outermost first, no nesting)."""
    p = _Parser(text)
    p.feed(text)
    p.close()
    out = []
    last_end = -1
    for start, end, tag, inner in sorted(p.found, key=lambda r: (r[0], -r[1])):
        if start < last_end:
            continue          # inside a segment we already keep
        out.append({"start": start, "end": end, "tag": tag, "inner": inner})
        last_end = end
    return out


LANG_SWITCH_RE = re.compile(r'<div class="lang-switch"[^>]*>.*?</div>', re.S)


def strip_lang_switch(text):
    """Replace the header language switcher with an empty placeholder so it is never
    treated as a translatable segment (build.py writes the 4-way switcher afterwards)."""
    return LANG_SWITCH_RE.sub('<div class="lang-switch" aria-label="Language"></div>', text)
