#!/usr/bin/env python3
"""FIRE 계산기 전용 OG 대표 이미지 생성 — assets/img/og-fire.png (1200×630, 2026-12-27).

cashflow.html 의 og:image / twitter:image 전용 커버다. (다른 페이지의 공용 og-cover.png 와 분리)
- 스타일: og-cover.png 와 같은 다크 네이비 + 오렌지 글로우 + 비트사이클 브랜드
- 문구: FIRE 현금흐름 계산기 · 25종 ETF·종목 선택 · 3년 백테스팅 · 월 세후 현금흐름
- 오른쪽: 최근 12개월 월별 세후 현금흐름을 본뜬 미니 막대 그래픽 (숫자 없이 — 데이터가 바뀌어도 낡지 않게)
- 수치를 넣지 않는다: 정적 이미지의 숫자는 시세 갱신 뒤 낡아 보일 수 있으므로 라벨·그래픽만 둔다.

Usage: python3 tools/make-fire-og.py
"""
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "og-fire.png")
FONT_B = "/workspace/assets/fonts/NotoSansCJKkr-Bold.otf"
FONT_R = "/workspace/assets/fonts/NotoSansCJKkr-Regular.otf"
if not os.path.exists(FONT_B):
    FONT_B = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
if not os.path.exists(FONT_R):
    FONT_R = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

W, H = 1200, 630
ORANGE = (247, 147, 26)
ORANGE_SOFT = (255, 184, 77)
TEXT = (232, 238, 247)
MUTED = (147, 163, 184)
MUTED2 = (107, 124, 147)
GREEN = (74, 222, 128)
GOLD = (251, 191, 36)


def font(path, size):
    return ImageFont.truetype(path, size)


def base_image():
    img = Image.new("RGB", (W, H), (8, 11, 18))
    # 대각선 그라데이션 (#080b12 -> #0f1726)
    grad = Image.new("RGB", (W, H))
    px = grad.load()
    for y in range(H):
        for x in range(0, W, 2):
            t = (x / W + y / H) / 2.0
            r = int(8 + (15 - 8) * t)
            g = int(11 + (23 - 11) * t)
            b = int(18 + (38 - 18) * t)
            px[x, y] = (r, g, b)
            if x + 1 < W:
                px[x + 1, y] = (r, g, b)
    img = grad
    # 글로우 (오렌지: 왼쪽 위, 블루: 오른쪽 아래)
    for (cx, cy, rad, color, a) in [
        (int(W * 0.10), int(H * 0.02), int(W * 0.62), ORANGE, 44),
        (W, H, int(W * 0.60), (56, 189, 248), 26),
    ]:
        glow = Image.new("L", (W, H), 0)
        gd = ImageDraw.Draw(glow)
        for i in range(24, 0, -1):
            f = i / 24.0
            r = int(rad * f)
            v = int(a * (1 - f) ** 1.6)
            gd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=v)
        glow = glow.filter(ImageFilter.GaussianBlur(24))
        layer = Image.new("RGB", (W, H), color)
        img = Image.composite(Image.blend(img, layer, 0.55), img, glow)
    return img


def tw(draw, text, f):
    return draw.textlength(text, font=f)


def fit(draw, text, path, size, max_w, min_size=20):
    s = size
    while s > min_size:
        f = font(path, s)
        if tw(draw, text, f) <= max_w:
            return f, s
        s -= 2
    return font(path, min_size), min_size


def pill(draw, x, y, text, f, pad_x=18, pad_y=10, border=(46, 61, 90), fill=(13, 20, 34), color=(159, 182, 204)):
    w = tw(draw, text, f) + pad_x * 2
    h = f.size + pad_y * 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=fill, outline=border, width=2)
    draw.text((x + pad_x, y + pad_y - 2), text, font=f, fill=color)
    return w


def main():
    img = base_image()
    d = ImageDraw.Draw(img)

    # ---- 브랜드 (왼쪽 위) ----
    bx, by, bs = 64, 50, 58
    d.rounded_rectangle([bx, by, bx + bs, by + bs], radius=16, fill=ORANGE)
    fb = font(FONT_B, 40)
    d.text((bx + bs / 2, by + bs / 2 - 2), "B", font=fb, fill=(11, 18, 32), anchor="mm")
    # 비트코인 세로 획 두 개
    for dx in (bs * 0.44, bs * 0.62):
        d.line([(bx + dx, by + 9), (bx + dx, by + 17)], fill=(11, 18, 32), width=4)
        d.line([(bx + dx, by + bs - 17), (bx + dx, by + bs - 9)], fill=(11, 18, 32), width=4)
    d.text((bx + bs + 18, by + 2), "비트사이클", font=font(FONT_B, 36), fill=TEXT)
    d.text((bx + bs + 20, by + 44), "BTCYCLE", font=font(FONT_R, 17), fill=MUTED2)
    d.text((W - 64, by + 22), "bitcyclelab.com", font=font(FONT_R, 22), fill=MUTED, anchor="ra")

    # ---- 왼쪽 문구 ----
    lx = 64
    d.text((lx, 148), "FIRE CALCULATOR  ·  비트사이클", font=font(FONT_B, 22), fill=ORANGE)
    title = "FIRE 현금흐름 계산기"
    ft, ts = fit(d, title, FONT_B, 68, 660)
    d.text((lx, 184), title, font=ft, fill=TEXT)
    sub = "25종 ETF·종목 선택 · 3년 백테스팅 · 월 세후 현금흐름"
    fs, ss = fit(d, sub, FONT_B, 30, 660)
    d.text((lx, 184 + ts + 28), sub, font=fs, fill=ORANGE_SOFT)
    d.text((lx, 184 + ts + 28 + ss + 26), "한국·미국 커버드콜 ETF, 고배당주, 미국 초단기 국채(SGOV) 중 직접 골라",
           font=font(FONT_R, 21), fill=MUTED)
    d.text((lx, 184 + ts + 28 + ss + 56), "최근 3년 실제 시세로 월 현금흐름과 FIRE 달성률을 계산하세요.",
           font=font(FONT_R, 21), fill=MUTED)

    # ---- 특징 칩 ----
    cy = 494
    fchip = font(FONT_B, 19)
    cx = lx
    for t in ["25종 실제 ETF·종목", "3년·2년·1년 백테스팅", "AI 추천 프리셋"]:
        w = pill(d, cx, cy, t, fchip, pad_x=16, pad_y=9)
        cx += w + 9

    # ---- 오른쪽 미니 카드 ----
    px0, py0, pw, ph = 770, 116, 366, 404
    d.rounded_rectangle([px0, py0, px0 + pw, py0 + ph], radius=26, fill=(13, 20, 34), outline=(34, 46, 68), width=2)
    d.text((px0 + 26, py0 + 24), "FIRE PORTFOLIO CARD", font=font(FONT_B, 16), fill=ORANGE)
    d.text((px0 + 26, py0 + 52), "세후 월 현금흐름", font=font(FONT_B, 24), fill=MUTED)
    # 달성률 막대
    bar_x, bar_y, bar_w, bar_h = px0 + 26, py0 + 104, pw - 52, 14
    d.rounded_rectangle([bar_x, bar_y, bar_x + bar_w, bar_y + bar_h], radius=7, fill=(30, 42, 63))
    d.rounded_rectangle([bar_x, bar_y, bar_x + int(bar_w * 0.61), bar_y + bar_h], radius=7, fill=ORANGE)
    d.text((px0 + 26, py0 + 128), "FIRE 달성률", font=font(FONT_R, 17), fill=MUTED2)
    d.text((px0 + pw - 26, py0 + 128), "목표 월 생활비", font=font(FONT_R, 17), fill=MUTED2, anchor="ra")

    # 미니 막대 (숫자 없이 — 데이터가 바뀌어도 낡지 않게)
    chart_top, chart_bottom = py0 + 190, py0 + 352
    chart_x0, chart_x1 = px0 + 24, px0 + pw - 24
    heights = [0.20, 0.46, 0.50, 0.30, 0.55, 0.64, 0.36, 0.47, 0.62, 0.31, 0.45, 0.60]
    goal_frac = 0.56
    goal_y = int(chart_bottom - (chart_bottom - chart_top) * goal_frac)
    d.line([(chart_x0, goal_y), (chart_x1, goal_y)], fill=GOLD, width=2)
    for gx in range(chart_x0, chart_x1, 14):
        d.line([(gx, goal_y), (gx + 7, goal_y)], fill=(13, 20, 34), width=3)
    n = len(heights)
    slot = (chart_x1 - chart_x0) / n
    bw = max(10, min(20, slot * 0.58))
    for i, hf in enumerate(heights):
        cxp = chart_x0 + slot * (i + 0.5)
        bh = (chart_bottom - chart_top) * hf
        col = GREEN if hf >= goal_frac else ORANGE
        d.rounded_rectangle([cxp - bw / 2, chart_bottom - bh, cxp + bw / 2, chart_bottom], radius=4, fill=col)
    d.line([(chart_x0, chart_bottom), (chart_x1, chart_bottom)], fill=(34, 46, 68), width=2)
    d.text((px0 + 26, py0 + 362), "최근 12개월 월별 세후 현금흐름 · 점선 = 목표", font=font(FONT_R, 15), fill=MUTED2)

    # ---- 아래 출처 ----
    d.line([(64, 566), (W - 64, 566)], fill=(26, 36, 54), width=2)
    d.text((64, 582), "bitcyclelab.com/cashflow.html", font=font(FONT_B, 24), fill=ORANGE)
    d.text((W - 64, 586), "무료 · 투자 권유 아님 · 실제 데이터 백테스팅", font=font(FONT_R, 19), fill=MUTED2, anchor="ra")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT) // 1024, "KB", img.size)


if __name__ == "__main__":
    main()
