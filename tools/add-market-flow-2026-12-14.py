#!/usr/bin/env python3
"""de/ja/es 대시보드에 #market-flow(실시간 수급 3종) 섹션을 넣는다 (2026-12-14 1회성).

왜 build.py 가 아니라 직접 넣는가
  tools/i18n/build.py 로 de/ja/es 를 다시 만들면, 12/13 이후 en/index.html 에만 있는
  변화(신호등 타일의 '1개월 전' 줄, 값이 박힌 문자열 키)가 빠져 스페인어판 일부가 영어로
  돌아간다. 그래서 이번에는 섹션 HTML(tools/i18n/market-flow/<lang>.html)만 각 언어
  페이지에 끼워 넣고, 나머지 문장·수치는 tools/prerender-static.py 가 id로 계속 갱신한다.

  번역 자체는 tools/i18n/trans/<lang>/en__index.py 에도 등록해 두었으므로, 나중에
  build.py 로 다시 만들 때도 이 섹션이 함께 나온다(remap-flow-2026-12-14.py).

Usage: python3 tools/add-market-flow-2026-12-14.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
FRAG = os.path.join(HERE, "i18n", "market-flow")
MARK = '<section class="section" id="rainbow">'
SCRIPT_LINE = '<script src="assets/js/flow-charts.js" defer></script>'
CYC = '<script src="assets/js/cycle-charts.js" defer></script>'

# 그래프 aria-label 과 '실시간' 배지 문구는 HTML 조각 안에서 언어별로 바꾼다.
ARIA = {
    "en": [
        ("Coinbase premium over the last 30 days as daily bars — above zero means a premium, below zero a discount",
         None),
    ],
    "de": [
        ("Coinbase premium over the last 30 days as daily bars — above zero means a premium, below zero a discount",
         "Coinbase-Prämie der letzten 30 Tage als Tagesbalken — über null bedeutet Prämie, unter null Abschlag"),
        ("Kimchi premium over the last 30 days as daily bars — above zero means Korea trades higher, below zero a reverse premium",
         "Kimchi-Prämie der letzten 30 Tage als Tagesbalken — über null handelt Korea teurer, unter null ist es ein Reverse-Premium"),
        ("Daily net flow of the US spot bitcoin ETFs over the last 30 trading days — above zero is a net inflow, below zero a net outflow",
         "Täglicher Nettofluss der US-Spot-Bitcoin-ETFs über die letzten 30 Handelstage — über null ist Zufluss, unter null Abfluss"),
    ],
    "ja": [
        ("Coinbase premium over the last 30 days as daily bars — above zero means a premium, below zero a discount",
         "コインベース・プレミアムの直近30日の日次バー — 0線より上はプレミアム、下はディスカウント"),
        ("Kimchi premium over the last 30 days as daily bars — above zero means Korea trades higher, below zero a reverse premium",
         "キムチ・プレミアムの直近30日の日次バー — 0線より上は韓国が高い状態、下は逆プレミアム"),
        ("Daily net flow of the US spot bitcoin ETFs over the last 30 trading days — above zero is a net inflow, below zero a net outflow",
         "米国スポットビットコインETFの直近30営業日の日次純流出入 — 0線より上が純流入、下が純流出"),
    ],
    "es": [
        ("Coinbase premium over the last 30 days as daily bars — above zero means a premium, below zero a discount",
         "Prima de Coinbase de los últimos 30 días en barras diarias: sobre cero es prima, bajo cero descuento"),
        ("Kimchi premium over the last 30 days as daily bars — above zero means Korea trades higher, below zero a reverse premium",
         "Prima kimchi de los últimos 30 días en barras diarias: sobre cero Corea cotiza más alto, bajo cero es prima inversa"),
        ("Daily net flow of the US spot bitcoin ETFs over the last 30 trading days — above zero is a net inflow, below zero a net outflow",
         "Flujo neto diario de los ETF spot de bitcoin de EE. UU. en los últimos 30 días de negociación: sobre cero entrada neta, bajo cero salida neta"),
    ],
}
LIVE = {"de": "live", "ja": "ライブ", "es": "en vivo"}


def frag(lang):
    html = open(os.path.join(FRAG, lang + ".html"), encoding="utf-8").read().rstrip("\n")
    for en, tr in ARIA[lang]:
        if tr:
            html = html.replace('aria-label="%s"' % en, 'aria-label="%s"' % tr)
    html = html.replace(">live</span>", ">%s</span>" % LIVE[lang])
    return html


def add(lang, path):
    s = open(path, encoding="utf-8").read()
    if 'id="market-flow"' in s:
        print("  already present:", path)
        return False
    if MARK not in s:
        print("  !! anchor missing:", path)
        return False
    block = ("  <!-- ==================== Live flow: Coinbase · Kimchi · Spot ETF ==================== -->\n"
             + frag(lang) + "\n\n  ")
    s = s.replace(MARK, block + MARK, 1)
    if SCRIPT_LINE not in s and CYC in s:
        s = s.replace(CYC, CYC + "\n" + SCRIPT_LINE, 1)
    open(path, "w", encoding="utf-8").write(s)
    print("  inserted:", path)
    return True


def main():
    for lang in ("de", "ja", "es"):
        add(lang, os.path.join(ROOT, lang, "index.html"))


if __name__ == "__main__":
    main()
