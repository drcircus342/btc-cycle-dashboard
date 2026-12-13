#!/usr/bin/env python3
"""#market-flow(실시간 수급 3종) 섹션을 de/ja/es 번역에 연결한다 (2026-12-14 1회성).

en/index.html 중간에 섹션이 들어가면서 tools/i18n/segments/en__index.json 의 세그먼트 id가
뒤로 밀렸다. 이 스크립트는

  1) segments_old/ 와 segments/ 를 영어 원문으로 대조해 trans/<lang>/en__index.py 의
     숫자 키(id)를 새 id로 옮기고(파일 서식은 그대로, 키 숫자만 교체),
  2) 새 섹션에서 번역이 필요한 문장 26개를 문자열 키로 PAGE 에 덧붙인다.

id로만 값을 바꾸는 세그먼트(flow-main·flow-chart div)는 번역하지 않는다 — 값을
tools/prerender-static.py 가 id 기준으로 다시 채우기 때문이다.

Usage: python3 tools/i18n/remap-flow-2026-12-14.py
"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from segs import segments  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OLD = os.path.join(HERE, "segments_old")
NEW = os.path.join(HERE, "segments")
KEY = "en__index"

# ── 새 섹션 문장 (영어 원문 → 언어별 번역). 값은 index.html 안의 실제 세그먼트 텍스트.
T = {
    "de": {
        "Market Flow · 3 Live Flow Signals": "Market Flow · 3 Live-Flusssignale",
        "Who is buying right now — premiums &amp; ETF money": "Wer kauft gerade — Prämien &amp; ETF-Gelder",
        "Price tells you <b>how much</b>; flow tells you <b>who is paying up</b>. Green bars above the zero line mean a premium or net inflow, red bars below mean a discount or net outflow, and the thick bar on the right is the most recent day.":
            "Der Preis sagt, <b>wie viel</b>; der Fluss sagt, <b>wer mehr zahlt</b>. Grüne Balken über der Nulllinie bedeuten Prämie oder Nettozufluss, rote Balken darunter Abschlag oder Nettoabfluss; der dicke Balken rechts ist der jüngste Tag.",
        "Coinbase premium": "Coinbase-Prämie",
        "US exchange − global price": "US-Börse − Weltmarktpreis",
        "US buyers paying up": "US-Käufer zahlen mehr",
        "Korean demand ahead": "Koreanische Nachfrage vorn",
        "vs yesterday · −0.04% → +0.14%": "ggü. gestern · −0.04% → +0.14%",
        "30-day average −0.11%": "30-Tage-Schnitt −0.11%",
        "US institutions and individuals are paying more than the global price.":
            "US-Institutionen und Privatanleger zahlen mehr als den Weltmarktpreis.",
        "5-day average −0.01% · 2 of 30 days at a premium": "5-Tage-Schnitt −0.01% · 2 von 30 Tagen mit Prämie",
        "Kimchi premium": "Kimchi-Prämie",
        "Upbit KRW − FX-converted global price": "Upbit KRW − umgerechneter Weltmarktpreis",
        "vs yesterday · +2.00% → +1.76%": "ggü. gestern · +2.00% → +1.76%",
        "30-day average +2.26%": "30-Tage-Schnitt +2.26%",
        "Korea is trading 1.8% above the FX-converted global price.":
            "Korea handelt 1.8% über dem umgerechneten Weltmarktpreis.",
        "5-day average +2.20% · 30-day high +4.72%": "5-Tage-Schnitt +2.20% · 30-Tage-Hoch +4.72%",
        "US spot ETF net flow": "Nettozufluss US-Spot-ETF",
        "daily total of 12 funds": "Tagessumme von 12 Fonds",
        "2 days of outflows": "2 Tage Abflüsse",
        "vs yesterday · −$41M → −$197M": "ggü. gestern · −$41M → −$197M",
        "30-day average −$233M": "30-Tage-Schnitt −$233M",
        "+$571M net inflow over the last 5 trading days — fund money is coming back in.":
            "+$571M Nettozufluss in den letzten 5 Handelstagen — Fondsgelder fließen wieder hinein.",
        "30-day total −$7.0B · 6 of 30 days net inflows": "30-Tage-Summe −$7.0B · 6 von 30 Tagen mit Zufluss",
        '<span class="cyc-lg"><i style="background:rgba(34,197,94,.85)"></i>above zero · premium / net inflow</span>\n'
        '<span class="cyc-lg"><i style="background:rgba(239,68,68,.85)"></i>below zero · discount / net outflow</span>\n'
        '<span class="cyc-lg"><i class="flow-last-i"></i>thick bar on the right = most recent day</span>':
            '<span class="cyc-lg"><i style="background:rgba(34,197,94,.85)"></i>über null · Prämie / Nettozufluss</span>\n'
            '<span class="cyc-lg"><i style="background:rgba(239,68,68,.85)"></i>unter null · Abschlag / Nettoabfluss</span>\n'
            '<span class="cyc-lg"><i class="flow-last-i"></i>dicker Balken rechts = jüngster Tag</span>',
        "Sources — Coinbase and Binance daily closes (UTC days), Upbit KRW daily closes × the USD/KRW rate (Frankfurter), and the daily total of the 12 US spot bitcoin funds (SecretSatoshis Report Library).\n"
        '        ETF values follow US trading days. <span id="flowAsOf">as of Dec 13, 2026 · ETF Dec 11, 2026</span> · refreshed every 6 hours':
            "Quellen — Tagesschlusskurse von Coinbase und Binance (UTC-Tage), Upbit-KRW-Schlusskurse × USD/KRW-Kurs (Frankfurter) und die Tagessumme der 12 US-Spot-Bitcoin-Fonds (SecretSatoshis Report Library).\n"
            '        ETF-Werte folgen den US-Handelstagen. <span id="flowAsOf">Stand 13.12.2026 · ETF 11.12.2026</span> · alle 6 Stunden aktualisiert',
    },
    "ja": {
        "Market Flow · 3 Live Flow Signals": "Market Flow · 資金フロー3種",
        "Who is buying right now — premiums &amp; ETF money": "今、誰が買っているか — プレミアムとETF資金",
        "Price tells you <b>how much</b>; flow tells you <b>who is paying up</b>. Green bars above the zero line mean a premium or net inflow, red bars below mean a discount or net outflow, and the thick bar on the right is the most recent day.":
            "価格は<b>いくらか</b>を、資金フローは<b>誰が高く買っているか</b>を示します。0線より上の緑のバーはプレミアム・純流入、下の赤いバーはディスカウント・純流出で、右端の太いバーが直近の1日です。",
        "Coinbase premium": "コインベース・プレミアム",
        "US exchange − global price": "米国取引所 − 世界価格",
        "US buyers paying up": "米国の買い優勢",
        "Korean demand ahead": "韓国の需要が上回る",
        "vs yesterday · −0.04% → +0.14%": "前日比 · −0.04% → +0.14%",
        "30-day average −0.11%": "30日平均 −0.11%",
        "US institutions and individuals are paying more than the global price.":
            "米国の機関・個人が世界価格より高く買っています。",
        "5-day average −0.01% · 2 of 30 days at a premium": "5日平均 −0.01% · 30日中2日がプレミアム",
        "Kimchi premium": "キムチ・プレミアム",
        "Upbit KRW − FX-converted global price": "Upbit ウォン − 為替換算した世界価格",
        "vs yesterday · +2.00% → +1.76%": "前日比 · +2.00% → +1.76%",
        "30-day average +2.26%": "30日平均 +2.26%",
        "Korea is trading 1.8% above the FX-converted global price.":
            "韓国は為替換算した世界価格より1.8%高く取引されています。",
        "5-day average +2.20% · 30-day high +4.72%": "5日平均 +2.20% · 30日高値 +4.72%",
        "US spot ETF net flow": "米国スポットETF 純流入",
        "daily total of 12 funds": "12本のファンドの1日合計",
        "2 days of outflows": "2日連続の純流出",
        "vs yesterday · −$41M → −$197M": "前日比 · −$41M → −$197M",
        "30-day average −$233M": "30日平均 −$233M",
        "+$571M net inflow over the last 5 trading days — fund money is coming back in.":
            "直近5営業日で+$571Mの純流入。ファンド資金が戻っています。",
        "30-day total −$7.0B · 6 of 30 days net inflows": "30日累計 −$7.0B · 30日中6日が純流入",
        '<span class="cyc-lg"><i style="background:rgba(34,197,94,.85)"></i>above zero · premium / net inflow</span>\n'
        '<span class="cyc-lg"><i style="background:rgba(239,68,68,.85)"></i>below zero · discount / net outflow</span>\n'
        '<span class="cyc-lg"><i class="flow-last-i"></i>thick bar on the right = most recent day</span>':
            '<span class="cyc-lg"><i style="background:rgba(34,197,94,.85)"></i>0線より上 · プレミアム / 純流入</span>\n'
            '<span class="cyc-lg"><i style="background:rgba(239,68,68,.85)"></i>0線より下 · ディスカウント / 純流出</span>\n'
            '<span class="cyc-lg"><i class="flow-last-i"></i>右端の太いバー = 直近の1日</span>',
        "Sources — Coinbase and Binance daily closes (UTC days), Upbit KRW daily closes × the USD/KRW rate (Frankfurter), and the daily total of the 12 US spot bitcoin funds (SecretSatoshis Report Library).\n"
        '        ETF values follow US trading days. <span id="flowAsOf">as of Dec 13, 2026 · ETF Dec 11, 2026</span> · refreshed every 6 hours':
            "出所 — Coinbase・Binanceの日足終値（UTC）、Upbitのウォン日足 × USD/KRWレート（Frankfurter）、米国スポットビットコインETF 12本の1日合計（SecretSatoshis Report Library）。\n"
            '        ETFの値は米国の取引日基準です。<span id="flowAsOf">2026年12月13日 時点 · ETF 2026年12月11日</span> · 6時間ごとに自動更新',
    },
    "es": {
        "Market Flow · 3 Live Flow Signals": "Market Flow · 3 señales de flujo",
        "Who is buying right now — premiums &amp; ETF money": "Quién compra ahora — primas y dinero de los ETF",
        "Price tells you <b>how much</b>; flow tells you <b>who is paying up</b>. Green bars above the zero line mean a premium or net inflow, red bars below mean a discount or net outflow, and the thick bar on the right is the most recent day.":
            "El precio dice <b>cuánto</b>; el flujo dice <b>quién paga más</b>. Las barras verdes sobre la línea cero son prima o entrada neta, las rojas por debajo son descuento o salida neta, y la barra gruesa de la derecha es el día más reciente.",
        "Coinbase premium": "Prima de Coinbase",
        "US exchange − global price": "Bolsa de EE. UU. − precio global",
        "US buyers paying up": "Compradores de EE. UU. pagan más",
        "Korean demand ahead": "Demanda coreana por delante",
        "vs yesterday · −0.04% → +0.14%": "vs ayer · −0.04% → +0.14%",
        "30-day average −0.11%": "Media de 30 días −0.11%",
        "US institutions and individuals are paying more than the global price.":
            "Las instituciones y los particulares de EE. UU. pagan más que el precio global.",
        "5-day average −0.01% · 2 of 30 days at a premium": "Media de 5 días −0.01% · 2 de 30 días con prima",
        "Kimchi premium": "Prima kimchi",
        "Upbit KRW − FX-converted global price": "Upbit KRW − precio global convertido",
        "vs yesterday · +2.00% → +1.76%": "vs ayer · +2.00% → +1.76%",
        "30-day average +2.26%": "Media de 30 días +2.26%",
        "Korea is trading 1.8% above the FX-converted global price.":
            "Corea cotiza 1.8% por encima del precio global convertido.",
        "5-day average +2.20% · 30-day high +4.72%": "Media de 5 días +2.20% · máximo de 30 días +4.72%",
        "US spot ETF net flow": "Entrada neta de ETF spot de EE. UU.",
        "daily total of 12 funds": "total diario de 12 fondos",
        "2 days of outflows": "2 días de salidas",
        "vs yesterday · −$41M → −$197M": "vs ayer · −$41M → −$197M",
        "30-day average −$233M": "Media de 30 días −$233M",
        "+$571M net inflow over the last 5 trading days — fund money is coming back in.":
            "+$571M de entrada neta en los últimos 5 días de negociación: el dinero de los fondos vuelve.",
        "30-day total −$7.0B · 6 of 30 days net inflows": "Total de 30 días −$7.0B · 6 de 30 días con entrada",
        '<span class="cyc-lg"><i style="background:rgba(34,197,94,.85)"></i>above zero · premium / net inflow</span>\n'
        '<span class="cyc-lg"><i style="background:rgba(239,68,68,.85)"></i>below zero · discount / net outflow</span>\n'
        '<span class="cyc-lg"><i class="flow-last-i"></i>thick bar on the right = most recent day</span>':
            '<span class="cyc-lg"><i style="background:rgba(34,197,94,.85)"></i>sobre cero · prima / entrada neta</span>\n'
            '<span class="cyc-lg"><i style="background:rgba(239,68,68,.85)"></i>bajo cero · descuento / salida neta</span>\n'
            '<span class="cyc-lg"><i class="flow-last-i"></i>barra gruesa a la derecha = día más reciente</span>',
        "Sources — Coinbase and Binance daily closes (UTC days), Upbit KRW daily closes × the USD/KRW rate (Frankfurter), and the daily total of the 12 US spot bitcoin funds (SecretSatoshis Report Library).\n"
        '        ETF values follow US trading days. <span id="flowAsOf">as of Dec 13, 2026 · ETF Dec 11, 2026</span> · refreshed every 6 hours':
            "Fuentes — cierres diarios de Coinbase y Binance (días UTC), cierres en KRW de Upbit × tipo USD/KRW (Frankfurter) y el total diario de los 12 fondos spot de bitcoin de EE. UU. (SecretSatoshis Report Library).\n"
            '        Los valores de ETF siguen los días de negociación de EE. UU. <span id="flowAsOf">al 13 dic 2026 · ETF 11 dic 2026</span> · se actualiza cada 6 horas',
    },
}

ALLOW = ["live"]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def id_remap():
    """섹션은 42~73번(32개)으로 통째로 들어갔다 — 앞은 그대로, 뒤는 +32."""
    old = json.load(open(os.path.join(OLD, KEY + ".json"), encoding="utf-8"))["segments"]
    new = {s["id"]: s["en"] for s in json.load(open(os.path.join(NEW, KEY + ".json"), encoding="utf-8"))["segments"]}
    start = next(s["id"] for s in json.load(open(os.path.join(NEW, KEY + ".json"), encoding="utf-8"))["segments"]
                 if s["en"].startswith("Market Flow"))
    shift = len([s for s in new if start <= s < start + 200]) and 32
    out, same, moved = {}, 0, 0
    for seg in old:
        oid = seg["id"]
        nid = oid if oid < start else oid + shift
        out[oid] = nid
        if new.get(nid) == seg["en"]:
            same += 1
        else:
            moved += 1
    print("  section start %d · shift %d · text identical %d · changed since (values) %d"
          % (start, shift, same, moved))
    return out


def rewrite_ids(path, mapping):
    lines = open(path, encoding="utf-8").read().split("\n")
    n = 0
    for i, line in enumerate(lines):
        m = re.match(r"^(\s+)(\d+)(: )", line)
        if not m or not line.lstrip().startswith(tuple("0123456789")):
            continue
        oid = int(m.group(2))
        if oid not in mapping:
            print("  !! id not mapped:", oid)
            continue
        lines[i] = m.group(1) + str(mapping[oid]) + m.group(3) + line[m.end():]
        n += 1
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    return n


def append_page(path, pairs):
    lines = open(path, encoding="utf-8").read().split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith("PAGE = {"))
    end = next(i for i in range(start + 1, len(lines)) if lines[i] == "}")
    exist = open(path, encoding="utf-8").read()
    block = []
    for en, tr in pairs:
        key = json.dumps(norm(en), ensure_ascii=False)
        if key in exist:
            continue
        block.append('    %s: """%s""",' % (key, tr))
    if not block:
        return 0
    lines[end:end] = block
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    return len(block)


def main():
    mapping = id_remap()
    print("id map entries:", len(mapping))
    for lang in ("de", "ja", "es"):
        path = os.path.join(HERE, "trans", lang, KEY + ".py")
        moved = rewrite_ids(path, mapping)
        added = append_page(path, list(T[lang].items()))
        src = open(path, encoding="utf-8").read()
        if "ALLOW = " not in src:
            src = src.rstrip("\n") + "\n\nALLOW = {%s}\n" % ", ".join('"%s"' % a for a in ALLOW)
            open(path, "w", encoding="utf-8").write(src)
        print("%-3s ids %3d · new strings %2d" % (lang, moved, added))


if __name__ == "__main__":
    main()
