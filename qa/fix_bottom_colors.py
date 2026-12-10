#!/usr/bin/env python3
"""저점 유사도 점수판의 정적 HTML 스냅샷 색을 0=빨강 · 100=녹색으로 뒤집는다.

index.html · en/index.html 안의 .bs-band 색 점과 .bs-ind-track 막대 색은
JS가 그리기 전 첫 화면에 보이는 값이다. JS(scoreColor)와 같은 역방향 그라데이션으로
다시 계산해 넣는다.

  python3 qa/fix_bottom_colors.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = [os.path.join(ROOT, "index.html"), os.path.join(ROOT, "en", "index.html")]

STOPS = [(0, (239, 68, 68)), (25, (249, 115, 22)), (50, (250, 204, 21)),
         (75, (132, 204, 22)), (100, (34, 197, 94))]
BAND = {0: "#ef4444", 1: "#f97316", 2: "#facc15", 3: "#84cc16", 4: "#22c55e"}


def color(s):
    s = max(0.0, min(100.0, s))
    for i in range(1, len(STOPS)):
        if s <= STOPS[i][0]:
            a, b = STOPS[i - 1], STOPS[i]
            t = (s - a[0]) / (b[0] - a[0]) if b[0] != a[0] else 0
            return tuple(round(a[1][j] + (b[1][j] - a[1][j]) * t) for j in range(3))
    return STOPS[-1][1]


def flip_tracks(text):
    pat = re.compile(r'(class="bs-ind-track"><i style="width:([\d.]+)%;background:)rgb\(\d+,\d+,\d+\)(")')
    n = [0]

    def sub(m):
        n[0] += 1
        r, g, b = color(float(m.group(2)))
        return f"{m.group(1)}rgb({r},{g},{b}){m.group(3)}"
    return pat.sub(sub, text), n[0]


def flip_bands(text):
    pat = re.compile(r'(class="bs-band(?: is-on)?"><i style="background:)(#[0-9a-f]{6})(")')
    idx = [0]
    n = [0]

    def sub(m):
        n[0] += 1
        i = idx[0] % 5
        idx[0] += 1
        return m.group(1) + BAND[i] + m.group(3)
    return pat.sub(sub, text), n[0]


for path in FILES:
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    out, nt = flip_tracks(src)
    out, nb = flip_bands(out)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(out)
    print(os.path.relpath(path, ROOT), "tracks:", nt, "bands:", nb)
