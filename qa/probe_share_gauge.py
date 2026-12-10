"""공유 카드 PNG의 게이지 방향을 픽셀로 확인한다.

PNG를 받아 각 행에서 왼쪽 끝·오른쪽 끝 색을 읽고, 게이지 줄(왼끝 빨강 → 오른끝 초록,
또는 그 반대)을 찾아 보고한다.

  python3 qa/probe_share_gauge.py ko-bottom-1080x1080.png ...
"""
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def classify(rgb):
    r, g, b = rgb[:3]
    if r > 150 and g < 110 and b < 110:
        return "red"
    if g > 150 and r < 130 and b < 130:
        return "green"
    if r > 180 and g > 90 and b < 90:
        return "orange"
    return "-"


def scan(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    pad = int(w * 0.07)
    best = []
    for y in range(h):
        left = im.getpixel((pad + 6, y))
        right = im.getpixel((w - pad - 6, y))
        cl, cr = classify(left), classify(right)
        if cl in ("red", "orange") and cr == "green":
            best.append(y)
    return im.size, (min(best), max(best)) if best else None


for name in sys.argv[1:]:
    path = os.path.join(ROOT, "qa", "sns", name)
    if not os.path.exists(path):
        print(name, "missing")
        continue
    size, rows = scan(path)
    print(f"{name}: {size[0]}x{size[1]} gauge rows {rows} ->",
          "0=red ... 100=green" if rows else "no red-to-green row found")
