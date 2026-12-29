#!/usr/bin/env python3
"""시장 펄스(pulse.html) 5개 외국어판 생성기 (en·de·ja·es·zh) — 2026-12-30 갱신.

한국어 pulse.html(기준 2026-12-30 07:00 KST)의 구조·수치·X 원문 URL 5건·
기준 시각·면책 고지를 그대로 옮기고, '오늘의 쉬운 그림 해설'(5만 달러를 못 지켰다 — $48,000 턱걸이, 오늘 볼 숫자 세 가지)은
순수 HTML/CSS 인포그래픽(.pulse-infog)으로 각 언어에 맞게 그린다.

실행:  python3 tools/build-pulse-i18n.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.bitcyclelab.com"
LANGS = ["en", "de", "ja", "es", "zh"]
HREFLANG = {"ko": "ko", "en": "en", "de": "de", "ja": "ja", "es": "es", "zh": "zh-CN"}
OG_LOCALE = {"en": "en_US", "de": "de_DE", "ja": "ja_JP", "es": "es_ES", "zh": "zh_CN"}
LANG_ATTR = {"en": "en", "de": "de", "ja": "ja", "es": "es", "zh": "zh-CN"}
LANG_LABEL = {"ko": ("한국어", "KO"), "en": ("English", "EN"), "de": ("Deutsch", "DE"),
              "ja": ("日本語", "JA"), "es": ("Español", "ES"), "zh": ("中文", "ZH")}

X_URLS = [
    "https://x.com/Trader1PA/status/2137837721548947741",
    "https://x.com/glassnode/status/2137994417235497121",
    "https://x.com/PatrickBTCNews/status/2138009537026142556",
    "https://x.com/Munts001/status/2137905169249534191",
    "https://x.com/xwincapital/status/2138002533029462356",
]

# ---------------------------------------------------------------------------
# 언어별 문구
# ---------------------------------------------------------------------------
T = {}

T["en"] = {
 "title": "Why did Bitcoin move today? Market pulse at a glance | BT Cycle",
 "desc": "Today's reasons Bitcoin rose or fell, and investor sentiment — explained in one picture and 3 lines every morning. Optimistic 20% · Neutral 40% · Defensive 40%.",
 "keywords": "bitcoin market pulse, bitcoin sentiment, why did bitcoin move today, X twitter views, bitcoin market temperature, FOMC minutes, Mt. Gox, 10-year Treasury yield, death cross, spot ETF, liquidation map, fear and greed index, whale deposits",
 "author": "Chiyong Kim | BT Cycle operator",
 "tw_title": "Bitcoin Market Pulse: why Bitcoin moved today | BT Cycle",
 "tw_desc": "Bitcoin's rise and fall reasons and investor sentiment, explained without jargon in one picture and 3 lines every morning.",
 "art_headline": "Why Bitcoin moved today — market pulse from 5 X views (2026-12-30)",
 "art_desc": "A market-sentiment snapshot that splits 5 public X (Twitter) views from Dec 29–30, 2026 into optimistic, neutral and defensive, with today's market temperature, reasons for the move and flow points.",
 "art_about": "Bitcoin market sentiment",
 "bc2": "Market Pulse",
 "skip": "Skip to content",
 "menu_open": "Open menu",
 "nav_aria": "Main menu",
 "lang_aria": "Language",
 "nav": [
  [
   "/en/",
   "Dashboard"
  ],
  [
   "/en/pulse.html",
   "Pulse"
  ],
  [
   "/en/bottom.html",
   "Bottom"
  ],
  [
   "/en/peak.html",
   "Peak"
  ],
  [
   "/en/halving.html",
   "Halving"
  ],
  [
   "/en/wallets.html",
   "Wallets"
  ],
  [
   "/en/altcoins.html",
   "Altcoins"
  ],
  [
   "/en/cashflow.html",
   "Cashflow"
  ],
  [
   "/en/why-bitcoin.html",
   "Why Bitcoin"
  ],
  [
   "/en/guides/",
   "Guides"
  ],
  [
   "/en/about.html",
   "About"
  ],
  [
   "/contact.html",
   "Contact"
  ]
 ],
 "eyebrow": "Bitcoin Market Pulse · 2026-12-30",
 "h1": "Today’s Bitcoin: <span class=\"hl\">why</span> did it move?",
 "lead": "We gathered 5 public market views posted on X (Twitter) on Dec 29–30, 2026 and split them into <strong>optimistic, neutral and defensive</strong>. The sample is small (n=5), so please read it only as a reference for the mood. Unfamiliar terms are explained in one line in the <a class=\"pulse-term\" href=\"#easy-picture\">easy picture guide</a> below.",
 "stamp1": "As of 2026-12-30 07:00 KST",
 "stamp2": "X public posts sample n=5",
 "stamp3": "Not investment advice",
 "gauge_k": "Today’s market temperature",
 "gauge_verdict": "<span class=\"hl\">Neutral · Defensive 40% each</span> — clinging to $48,000, waiting on the FOMC minutes",
 "gauge_n": "Sample n=5 · Dec 29–30, 2026",
 "gauge_aria": "Market view thermometer: optimistic 1 post 20%, neutral 2 posts 40%, defensive 2 posts 40% — neutral and defensive tied at 40%",
 "gauge_read": "Bitcoin bounced to <strong>$49,240</strong> overnight, then slid all day to <strong>$47,710</strong> — just above Monday's <strong>$47,646</strong> low — and trades near <strong>$48,000</strong> at 07:00 KST. Optimistic (20%) rests on the weekly view that <strong>no weekly candle has ever closed below $46,428, and while that holds a move to $60,000 looks increasingly likely</strong>; Neutral (40%) on Glassnode's check that <strong>a discount this deep below the 200-week average appeared only in the 2022 bear market, and past bottoms still took months to form</strong> and on the daily brief that <strong>the overnight $49,240 bounce failed and ETFs are buying without lifting price</strong>; Defensive (40%) on the weekly review that <strong>even with a stronger-than-usual bounce, 6 of 7 past crashes retested the low within three months — a $47,500–49,700 box</strong> — and on the <strong>XWIN index at 37/100 (mild decline)</strong>.",
 "l_opt": "Optimistic",
 "l_neu": "Neutral",
 "l_def": "Defensive",
 "l_opt_n": "1 post",
 "l_neu_n": "2 posts",
 "l_def_n": "2 posts",
 "why_h": "Why it rose and fell today",
 "why_p": "The reasons it rose, the reasons it gave back, and flows — in three cards.",
 "up_badge": "↑ Why it rose",
 "up_k": "3 straight days of ETF inflows · overnight bounce to $49,240",
 "up_num": "+$449.3M",
 "up_p": "Bitcoin bounced to <strong>$49,240</strong> overnight and, after sliding all day, held Monday's <strong>$47,646</strong> low and stopped at <strong>$47,710</strong> (about <strong>$48,000</strong> at 07:00 KST). US <a class=\"pulse-term\" href=\"#pulseGlossary\">spot ETFs</a> took in <strong>+$147.8M</strong> on Monday Dec 28 (IBIT +$78.1M, FBTC +$67.6M) — a third straight inflow day, <strong>+$449.3M</strong> over three sessions and <strong>+$155.4M</strong> over the last five. <a class=\"pulse-term\" href=\"#pulseGlossary\">Exchange net outflow</a> on Dec 28 was <strong>19,565 BTC</strong>, and the 7-day average of <a class=\"pulse-term\" href=\"#pulseGlossary\">whale deposits</a> (100+ BTC) to Binance fell <strong>72%</strong> from <strong>6,700 BTC</strong> on Dec 8 to <strong>1,900 BTC</strong> on Dec 28. Bitcoin processed <strong>1,005,818</strong> transactions in a day — its first day above a million — and XWIN notes Coinbase spot buying has begun to absorb the selling.",
 "down_badge": "↓ Why it gave back",
 "down_k": "10-year at 5.1% · Mt. Gox · FOMC wait — $49,240 down to $47,710",
 "down_num": "$47,710",
 "down_p": "In New York on Dec 29 the US 10-year Treasury yield touched <strong>5.10%</strong> and closed at <strong>5.06%</strong> (highest since Dec 4). A soft 7-year auction at <strong>4.985%</strong> and a dollar index at <strong>106.8</strong>, the highest since March 2025, added pressure. The S&amp;P 500 fell <strong>−0.34%</strong> with a <a class=\"pulse-term\" href=\"#pulseGlossary\">death cross</a> (50-day average below the 200-day), the Nasdaq <strong>−0.61%</strong> and the Philadelphia semiconductor index <strong>−1.94%</strong>. Mt. Gox wallets moving <strong>34,358 BTC</strong> (about <strong>$1.66B</strong>) to eight new addresses is another weight, and the market is waiting for the AI-chip export curbs starting Jan 1 and the <strong>FOMC minutes at 04:00 KST on Dec 31</strong> (an 84% chance of a +25bp hike in January is priced). The <a class=\"pulse-term\" href=\"#pulseGlossary\">Fear &amp; Greed</a> index is <strong>12 (extreme fear)</strong> — <strong>47 straight days</strong> of extreme fear, the third-longest streak since 2018. Resistance is <strong>$48,300–48,800</strong> then <strong>$49,150–49,550</strong>; support is <strong>$47,650–47,700</strong> then <strong>$47,050–47,400</strong>.",
 "flow_badge": "⇄ Flow point",
 "flow_k": "70% of nearby liquidations are shorts above · ETFs buy 3 days vs −$1.97B over 30 days",
 "flow_num": "$543.6M",
 "flow_p": "<strong>70%</strong> of nearby <a class=\"pulse-term\" href=\"#pulseGlossary\">liquidation map</a> levels sit in shorts above price (<strong>$543.6M</strong>), against <strong>$236.0M</strong> of longs below (biggest long $47,383, biggest short $48,778) — a break above $48,300 could force a short squeeze toward $48,800. Futures <a class=\"pulse-term\" href=\"#pulseGlossary\">open interest</a> is about <strong>718,410 BTC</strong> ($34.49B, −0.96% in 24h, −6.9% in 7 days) and the <a class=\"pulse-term\" href=\"#pulseGlossary\">funding rate</a> is <strong>+0.0041%</strong> per 8h. ETFs took <strong>+$449.3M</strong> over three straight sessions, but are <strong>−$1.97B</strong> over 30 days and about <strong>−$7.4B</strong> (about 133,500 BTC) cumulatively in 2026. Strategy bought zero BTC on Dec 21–27 (its first week without a purchase since October; holds 855,000 BTC). The <strong>7%</strong> gap between the 90-day average whale deposit price of <strong>$60.8k</strong> and retail's <strong>$65.2k</strong> has appeared only in 2020 and 2022 (about 5,000 BTC of whale deposits also arrived on Dec 28, the day of the Cuba strike response). <a class=\"pulse-term\" href=\"#pulseGlossary\">Realized price</a> (average holder cost) is <strong>$49,410</strong> and long-term holders' average cost is <strong>$46,311</strong> — price is still below both.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Today’s easy picture guide",
 "easy_p": "Put the hard numbers down for a moment and look first at <strong>one picture + plain words</strong>.",
 "easy_badge": "Picture as of 2026-12-30 07:00 KST",
 "infog": {
  "kicker": "Bitcoin in plain words",
  "title": "Lost $50,000 — clinging to $48,000, three numbers to watch today",
  "sub": "Bitcoin holding the $48,000 line in thin year-end trading — here is today in three simple numbers.",
  "b1_h": "1. Price: $49,240 → $47,710 → about $48,000 now",
  "b1_note": "Around 07:00 KST it trades near $48,000 — after a bounce to $49,240 overnight and a slide to $47,710, with Monday's $47,646 low still defended.",
  "lad_high_e": "↑ Ceiling (overnight bounce high)",
  "lad_high_v": "$49,240",
  "lad_now_e": "● Now (07:00 KST)",
  "lad_now_v": "about $48,000",
  "lad_low_e": "↓ Floor (Dec 29 low · above Monday's $47,646)",
  "lad_low_v": "$47,710",
  "b1_aria": "Ceiling $49,240 · now about $48,000 · floor $47,710",
  "b1_key": "Key point: reclaim $48,300–48,800 and $49,150–49,550 comes into view; a close below $47,646 opens $47,050–47,400, then a run at a new low.",
  "b2_h": "2. Flows: 70% of nearby liquidations are shorts above",
  "b2_note": "70% of nearby liquidation levels are shorts above price ($543.6M), against $236.0M of longs below. Biggest long $47,383 · biggest short $48,778.",
  "m_have": "Shorts above $543.6M (70%)",
  "m_gap": "Longs below $236.0M",
  "m_have_w": "70%",
  "m_gap_w": "30%",
  "m_aria": "Liquidation map: $543.6M in shorts above (70%), $236.0M in longs below (30%) — the upside cluster is far larger",
  "cap_left": "↑ Short liquidations (above $48,778 · $48,300–48,800)",
  "cap_right": "↓ Long liquidations (below $47,383 · $47,646)",
  "b3_h": "3. Events: FOMC minutes 04:00 KST Dec 31 · 3 straight days of ETF buying",
  "b3_note": "ETFs took +$147.8M on Dec 28, a third straight inflow day (+$449.3M over three days). But 30 days are −$1.97B and 2026 cumulative is −$7.4B.",
  "d_plus_e": "Dec 28 one-day ETF (IBIT +$78.1M · FBTC +$67.6M)",
  "d_plus_v": "+$147.8M",
  "d_minus_e": "30-day ETF net outflow (3-day total +$449.3M)",
  "d_minus_v": "−$1.97B",
  "d_aria": "Dec 28 one-day ETF +$147.8M · 30-day cumulative −$1.97B",
  "b4_h": "So here's how to read it now",
  "c1_t": "Up: $48,300–48,800 → $49,150–49,550",
  "c1_d": "Reclaim the overnight high of $49,240 and close above $50,400, and $52,000 opens up.",
  "c2_t": "Down: $47,646 → $47,050–47,400 → retest of $40,800",
  "c2_d": "A close below $47,646 invites a new post-Christmas low. Lose $47,500 and $46,300 comes next — at worst a retest of the Dec 5 low of $40,800.",
  "c3_t": "Next: FOMC minutes 04:00 KST Dec 31 · AI-chip curbs start Jan 1",
  "c3_d": "Markets price an 84% chance of a +25bp hike in January. A hawkish minutes could push yields and the dollar back up.",
  "foot": "Plain-language infographic · Not investment advice · As of 2026-12-30 07:00 KST"
 },
 "figcap": "Figure 1. The day Bitcoin lost $50K — about <strong>$48,000</strong> now, overnight high <strong>$49,240</strong> · low <strong>$47,710</strong> · liquidation map shorts <strong>$543.6M</strong> vs longs <strong>$236.0M</strong> · 3-day ETFs <strong>+$449.3M</strong>. Figures as of 2026-12-30 07:00 KST.",
 "sum_k": "3-second summary",
 "sum1_b": "Overnight $49,240 → $47,710 → about $48,000 now. Monday's $47,646 low still holds.",
 "sum1_s": "Reclaim $48,300–48,800 and $49,150–49,550 comes into view; a close below $47,646 opens $47,050–47,400 then a new low.",
 "sum2_b": "70% of nearby liquidations are shorts above ($543.6M), longs below $236.0M.",
 "sum2_s": "OI 718,410 BTC (−6.9% in 7 days), funding +0.0041%/8h, ETFs 3 straight days +$449.3M · 30 days −$1.97B · 2026 −$7.4B.",
 "sum3_b": "Fear &amp; Greed 12 (47 straight days of extreme fear), 10-year 5.06%, Mt. Gox 34,358 BTC, FOMC minutes 04:00 KST Dec 31.",
 "sum3_s": "S&amp;P 500 death cross, dollar index 106.8, AI-chip curbs start Jan 1, an 84% chance of a +25bp hike in January.",
 "gloss_title": "Hard terms, one line each",
 "gloss": [
  [
   "Spot ETF",
   "A Bitcoin product you buy in a brokerage account. Net inflow = money coming in, net outflow = money leaving"
  ],
  [
   "Exchange net outflow",
   "When more coins leave exchanges than enter. Read as a sign that the supply for sale is shrinking"
  ],
  [
   "Open interest (futures & options)",
   "The total of futures and options contracts not yet closed. Bigger means larger price swings"
  ],
  [
   "Liquidation map",
   "A map of prices where leveraged traders get forced to sell or buy back. Price tends to be pulled toward it"
  ],
  [
   "Funding rate",
   "The fee longs and shorts pay each other in futures. Positive means longs (the bulls) are paying"
  ],
  [
   "Realized price",
   "The average purchase price of all Bitcoin. Above it most holders are in profit, below it in loss"
  ],
  [
   "Whale deposits",
   "Large wallets (100+ BTC) moving coins into exchanges. More of it can mean more supply for sale"
  ],
  [
   "Death cross",
   "The 50-day average falling below the 200-day average. Usually read as a bearish signal, though its hit rate varies"
  ],
  [
   "Fear &amp; Greed (12)",
   "A 0–100 gauge of market mood. 12 is ‘extreme fear’ — very scared"
  ],
  [
   "FOMC minutes",
   "The record of the US central bank’s rate meeting. A clue to where rates are headed"
  ],
  [
   "Short-term holder (STH)",
   "People who bought recently. They tend to sell fast when in a loss and sell into rallies"
  ],
  [
   "Realized cap",
   "The whole market valued at the price each coin last moved — when it shrinks, the ‘cost’ sitting in the market shrinks too"
  ]
 ],
 "views_h": "5 views from people and institutions",
 "views_p": "Key points from public X posts of Dec 29–30, 2026 — open <strong>View original on X</strong> on each card to check directly.",
 "views_badge": "n=5 sample",
 "plain": "In plain words",
 "src": "View original on X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistic · Weekly outlook",
   "date": "2026-12-29",
   "handle": "@Trader1PA",
   "role": "",
   "summary": "$BTC weekly outlook. Despite repeated attempts to push lower, Bitcoin has not closed a single weekly candle below $46,428. As long as this weekly structure holds, a move toward $60,000 looks increasingly likely.",
   "plain": "No weekly candle has ever closed below $46,428 — a sign buyers keep stepping in there. If that line holds, this chart read sees a path to $60,000."
  },
  {
   "cls": "neu",
   "tag": "Neutral · On-chain check",
   "date": "2026-12-30",
   "handle": "@glassnode",
   "role": "",
   "summary": "A Glassnode on-chain check: Bitcoin is deep in cycle-bottom territory and trades well below its 200-week moving average (about $69,000). Across Bitcoin’s history, discounts this deep appeared only during the 2022 bear market — but past bottoms at this depth still took months to form.",
   "plain": "The data says it is very cheap by history. But bottoms have usually taken months, not a day — a careful note that a quick rebound should not be expected yet."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Daily brief",
   "date": "2026-12-30",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "Overnight it bounced to $49,240, then sold off all day to near $47,900 (−1.5% vs Monday). Mt. Gox-linked wallets moved 34,358 BTC (about $1.66B) to eight new addresses, with no sign yet of a sale or exchange deposits. The US 10-year hit 5.1% ahead of the December FOMC minutes, and Coinbase volume is under half its usual pace. Spot ETFs took +$147.8M on Dec 28, a third straight day and $449M over three — money is coming in but not lifting price. Strategy bought zero last week (the first week without a purchase since October), and futures traders, the dip buyers until now, joined the selling today, leaving open interest flat at about 720k BTC. 70% of nearby liquidation levels are shorts above ($543.6M, biggest $48,778) against $236.0M of longs below (biggest $47,383). Price is below realized price near $49.5k and Fear &amp; Greed is 12. Resistance $48,300–48,800 then $49,150–49,550; support $47,650–47,700 then $47,050–47,400. A close below $47,646 would be a fresh post-Christmas low.",
   "plain": "The bounce ended at $49,240 and it slid back to $47,900. ETFs are buying, but yields and Mt. Gox nerves keep price down."
  },
  {
   "cls": "def",
   "tag": "Defensive · Weekly review",
   "date": "2026-12-29",
   "handle": "@Munts001",
   "role": "",
   "summary": "A Dec 29 review: Bitcoin is $48,191, about 18.2% above its Dec 5 low of $40,788 — a stronger rebound than usual. Glassnode compared it with seven large crashes since 2018: December 2026 sits above their typical path, but 6 of the 7 closed below their first low within three months. ETFs took +$147.8M on Dec 28 and +$449.3M over three trading days, yet are −$1.97B over 30 days; the average holder cost is $49,410 and long-term holders $46,311, both above price. Liquidation estimates: about $369M of longs at $47,000–47,500 against about $928M of shorts at $50,300–51,700. The base case is sideways between $47,500 and $49,700; a daily close above $50,400 opens $52,000, and below $47,500 risks $46,300 and a retest of the Dec 5 low of $40,800. The next test is the FOMC minutes at 04:00 KST on Dec 31.",
   "plain": "The bounce is stronger than usual, but most past crashes still revisited the low within three months. So rather than call a direction, this cautious view expects sideways between $47,500 and $49,700."
  },
  {
   "cls": "def",
   "tag": "Defensive · Institutional index",
   "date": "2026-12-30",
   "handle": "@xwincapital",
   "role": "",
   "summary": "The XWIN Capital Index (Dec 30, 04:00 JST basis) is 37/100, up 2 points from 35 (provisional) a day earlier, still in the ‘mild decline’ band (20–39). It sees ‘signs of improvement in BTC spot demand and its capacity to absorb selling’, but not a trend change given annual capital outflows, high rates and weak ETH. BTC $48,088 (−1.06%); US spot ETFs +$147.8M on Dec 28, a third straight session (+$449.3M) and +$155.4M over five days. Yet 2026 ETF flows are about −133,500 BTC, realized cap is $994.57B (−11.3% year-to-date) and apparent demand is +762,958 BTC over 30 days but −513,176 BTC for the year. Binance whale deposits, 7-day average, fell from 6,700 BTC on Dec 8 to 1,900 BTC on Dec 28 (−72%), and loss-making short-term-holder deposits from 30,370 BTC on Dec 5 to 7,400 BTC on Dec 28 (−76%). Open interest $34.49B (−0.96%), 718,410 BTC (−6.9% in 7 days); funding +0.0041%/8h.",
   "plain": "A cautious 37: still a mild decline, but ETF inflows and spot buying are starting to absorb the selling."
  }
 ],
 "cross_h": "Short-term views are noise — judge with the long-term indicators",
 "cross_lead": "Today’s X views are <strong>optimistic 20% · neutral 40% · defensive 40%</strong> — neutral and defensive are tied. Cross-check where we stand on BT Cycle’s three long-term indicators.",
 "cross_cards": [
  [
   "/en/bottom.html",
   "Bottom",
   "Bottom similarity score",
   "How close to a bottom on long-term indicators →"
  ],
  [
   "/en/peak.html",
   "Peak",
   "Overheat score",
   "How overheated by long-term indicators →"
  ],
  [
   "/en/halving.html",
   "Halving",
   "Halving position",
   "Where we are in the 4-year cycle →"
  ]
 ],
 "operator_note": "<strong>Operator’s note</strong> — Short-term noise is loud, but check real trading decisions against the long-term indicators (bottom · overheat) as well.",
 "faq_h": "Frequently asked questions",
 "faq": [
  [
   "How are the market pulse’s optimistic, neutral and defensive percentages calculated?",
   "We sampled the 5 public posts about market direction on X (Twitter) from Dec 29–30, 2026, and classified them as optimistic 1 (20%), neutral·watching 2 (40%), cautious·defensive 2 (40%). With only 5 posts (n=5), there is no statistical representativeness; it is a reference indicator for reading the market mood."
  ],
  [
   "Why did Bitcoin rise or fall today?",
   "Bitcoin bounced to $49,240 overnight, then slid to a Dec 29 low of $47,710 — just above Monday's $47,646 low — and trades near $48,000 at 07:00 KST on Dec 30. The support side: three straight days of spot ETF inflows (+$449.3M), an exchange net outflow of 19,565 BTC and a 72% drop in whale deposit pressure. The pressure side: a US 10-year yield of 5.1%, an S&P 500 death cross, Mt. Gox’s 34,358 BTC, Fear &amp; Greed at 12 and the FOMC minutes at 04:00 KST on Dec 31. Resistance is $48,300–48,800 and $49,150–49,550; support is $47,650–47,700 and $47,050–47,400."
  ],
  [
   "Can I decide to trade based on the market pulse alone?",
   "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — bottom similarity (bottom.html), overheat score (peak.html) and halving position (halving.html). This page is not investment advice."
  ],
  [
   "Where can I check the original figures and statements?",
   "The ‘View original on X’ button on each view card takes you straight to the post. Figures are as shown in posts public as of 2026-12-30 07:00 KST; prices and flow data may change afterwards."
  ]
 ],
 "faq3_html": "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — <a href=\"/en/bottom.html\">bottom similarity</a>, <a href=\"/en/peak.html\">overheat score</a> and <a href=\"/en/halving.html\">halving position</a>. This page is not investment advice.",
 "disc_title": "Investor notice · Sources",
 "disc": "This page is information summarising 5 posts publicly available on X (Twitter) on Dec 29–30, 2026 and is not investment advice nor a recommendation to buy or sell. A sample of n=5 has no statistical representativeness. Open the <strong>View original on X</strong> link on each view card to check the original text and context. Quoted figures are as shown in the original posts and may change afterwards. Crypto assets are high-risk and you can lose your entire principal. <a href=\"/en/about.html#disclaimer\">Full disclaimer</a>",
 "foot_brand": "Free tools and guides for reading the Bitcoin cycle in numbers. Not a buy signal — a calculator so you can decide for yourself.",
 "foot_tools_h": "Tools",
 "foot_tools": [
  [
   "/en/",
   "Cycle dashboard"
  ],
  [
   "/en/pulse.html",
   "Today’s market pulse"
  ],
  [
   "/en/bottom.html",
   "Bottom dashboard"
  ],
  [
   "/en/peak.html",
   "Peak predictor"
  ],
  [
   "/en/cashflow.html",
   "Cashflow calculator (FIRE)"
  ],
  [
   "/en/why-bitcoin.html",
   "Why Bitcoin"
  ],
  [
   "/en/strategies.html",
   "Strategies &amp; backtest"
  ],
  [
   "/en/wallets.html",
   "Wallets comparison"
  ],
  [
   "/en/halving.html",
   "Halving &amp; cycle"
  ],
  [
   "/en/altcoins.html",
   "Altcoin top 30"
  ]
 ],
 "foot_site_h": "Site",
 "foot_site": [
  [
   "/en/guides/",
   "Guides"
  ],
  [
   "/en/about.html",
   "About &amp; data sources"
  ],
  [
   "/contact.html",
   "Contact"
  ]
 ],
 "foot_privacy": [
  "/en/privacy.html",
  "Privacy policy"
 ],
 "foot_terms": [
  "/en/terms.html",
  "Terms of use"
 ],
 "foot_disc": "For information only; not investment advice. Prices may be delayed or inaccurate. © <span data-year>2026</span> BT Cycle. All rights reserved.",
 "foot_bottom_l": "Market pulse sources: 5 public X posts of Dec 29–30, 2026 (original link on each card) · sample n=5",
 "foot_links": [
  [
   "/en/privacy.html",
   "Privacy"
  ],
  [
   "/en/terms.html",
   "Terms"
  ],
  [
   "/en/about.html",
   "Operator"
  ],
  [
   "/en/about.html#verification",
   "Methodology"
  ],
  [
   "/en/about.html#sources",
   "Data sources"
  ],
  [
   "/en/about.html#disclaimer",
   "Disclaimer"
  ]
 ]
}

T["de"] = {
 "title": "Warum bewegte sich Bitcoin heute? Marktpuls auf einen Blick | BT Cycle",
 "desc": "Warum Bitcoin heute stieg oder fiel und wie Anleger gestimmt sind — jeden Morgen in einem Bild und 3 Zeilen erklärt. Optimistisch 20% · Neutral 40% · Defensiv 40%.",
 "keywords": "Bitcoin Marktpuls, Bitcoin Stimmung, warum bewegte sich Bitcoin heute, X Twitter Stimmen, Bitcoin Markttemperatur, FOMC-Protokoll, Mt. Gox, 10-jährige US-Rendite, Death Cross, Spot-ETF, Liquidationskarte, Fear-and-Greed-Index, Wal-Einzahlungen",
 "author": "Chiyong Kim | Betreiber von BT Cycle",
 "tw_title": "Bitcoin-Marktpuls: Warum Bitcoin heute bewegte | BT Cycle",
 "tw_desc": "Gründe für Bitcoins Anstieg und Rückfall und die Anlegerstimmung, ohne Fachjargon in einem Bild und 3 Zeilen erklärt.",
 "art_headline": "Warum bewegte sich Bitcoin heute — Marktpuls aus 5 X-Stimmen (2026-12-30)",
 "art_desc": "Ein Stimmungs-Snapshot, der 5 öffentliche X-(Twitter-)Stimmen vom 29.–30. Dezember 2026 in optimistisch, neutral und defensiv teilt — mit heutiger Markttemperatur, Beweggründen und Zuflüssen.",
 "art_about": "Bitcoin-Marktstimmung",
 "bc2": "Marktpuls",
 "skip": "Zum Inhalt springen",
 "menu_open": "Menü öffnen",
 "nav_aria": "Hauptmenü",
 "lang_aria": "Sprache",
 "nav": [
  [
   "/de/",
   "Dashboard"
  ],
  [
   "/de/pulse.html",
   "Puls"
  ],
  [
   "/de/bottom.html",
   "Boden"
  ],
  [
   "/de/peak.html",
   "Top"
  ],
  [
   "/de/halving.html",
   "Halving"
  ],
  [
   "/de/wallets.html",
   "Wallets"
  ],
  [
   "/de/altcoins.html",
   "Altcoins"
  ],
  [
   "/de/cashflow.html",
   "Cashflow"
  ],
  [
   "/de/why-bitcoin.html",
   "Warum Bitcoin"
  ],
  [
   "/de/guides/",
   "Guides"
  ],
  [
   "/de/about.html",
   "Über"
  ],
  [
   "/contact.html",
   "Kontakt"
  ]
 ],
 "eyebrow": "Bitcoin Marktpuls · 2026-12-30",
 "h1": "Bitcoin heute: <span class=\"hl\">Warum</span> bewegte er sich?",
 "lead": "Wir haben 5 öffentliche Marktstimmen gesammelt, die am 29.–30. Dezember 2026 auf X (Twitter) veröffentlicht wurden, und in <strong>optimistisch, neutral und defensiv</strong> geteilt. Die Stichprobe ist klein (n=5) — bitte nur als Hinweis auf die Stimmung lesen. Unbekannte Begriffe werden unten im <a class=\"pulse-term\" href=\"#easy-picture\">Bildleitfaden</a> in einer Zeile erklärt.",
 "stamp1": "Stand 2026-12-30 07:00 KST",
 "stamp2": "Öffentliche X-Posts, Stichprobe n=5",
 "stamp3": "Keine Anlageberatung",
 "gauge_k": "Heutige Markttemperatur",
 "gauge_verdict": "<span class=\"hl\">Neutral · Defensiv je 40%</span> — Klammern an $48,000, Warten auf das FOMC-Protokoll",
 "gauge_n": "Stichprobe n=5 · 29.–30. Dez. 2026",
 "gauge_aria": "Stimmungs-Thermometer: optimistisch 1 Post 20%, neutral 2 Posts 40%, defensiv 2 Posts 40% — neutral und defensiv gleichauf bei 40%",
 "gauge_read": "Bitcoin sprang über Nacht auf <strong>$49,240</strong>, rutschte dann den ganzen Tag bis auf <strong>$47,710</strong> — knapp über dem Montagstief von <strong>$47,646</strong> — und steht um 07:00 KST bei etwa <strong>$48,000</strong>. Optimistisch (20%) stützt sich auf die Wochenprognose, dass <strong>noch keine Wochenkerze unter $46,428 geschlossen hat und bei intaktem Muster ein Weg auf $60,000 immer wahrscheinlicher wird</strong>; Neutral (40%) auf Glassnodes Einschätzung, dass <strong>ein so tiefer Abschlag unter dem 200-Wochen-Schnitt zuletzt nur im Bärenmarkt 2022 vorkam und frühere Böden Monate brauchten</strong>, und auf den Tagesbericht, dass <strong>der nächtliche Sprung auf $49,240 scheiterte und ETFs kaufen, ohne den Preis zu heben</strong>; Defensiv (40%) auf der Wochenprüfung, dass <strong>6 von 7 früheren Crashs trotz stärkerer Erholung innerhalb von drei Monaten das Tief erneut testeten — eine Box von $47,500–49,700</strong> — und auf den <strong>XWIN-Index mit 37/100 (leichter Rückgang)</strong>.",
 "l_opt": "Optimistisch",
 "l_neu": "Neutral",
 "l_def": "Defensiv",
 "l_opt_n": "1 Post",
 "l_neu_n": "2 Posts",
 "l_def_n": "2 Posts",
 "why_h": "Warum stieg und fiel es heute",
 "why_p": "Gründe für den Anstieg · Gründe für den Rückzug · Kapitalfluss — in drei Karten.",
 "up_badge": "↑ Grund für den Anstieg",
 "up_k": "3 Tage in Folge ETF-Zuflüsse · Sprung auf $49,240 über Nacht",
 "up_num": "+$449.3M",
 "up_p": "Bitcoin sprang über Nacht auf <strong>$49,240</strong> und hielt nach dem Tagesverkauf das Montagstief von <strong>$47,646</strong> — gestoppt bei <strong>$47,710</strong> (etwa <strong>$48,000</strong> um 07:00 KST). US-<a class=\"pulse-term\" href=\"#pulseGlossary\">Spot-ETFs</a> nahmen am Montag, 28. Dez., <strong>+$147.8M</strong> auf (IBIT +$78.1M, FBTC +$67.6M) — der dritte Zuflusstag in Folge, <strong>+$449.3M</strong> in drei Sitzungen und <strong>+$155.4M</strong> in den letzten fünf. Der <a class=\"pulse-term\" href=\"#pulseGlossary\">Netto-Börsenabfluss</a> am 28. Dez. betrug <strong>19,565 BTC</strong>, und der 7-Tage-Schnitt der <a class=\"pulse-term\" href=\"#pulseGlossary\">Wal-Einzahlungen</a> (100+ BTC) an Binance fiel um <strong>72%</strong> von <strong>6,700 BTC</strong> am 8. Dez. auf <strong>1,900 BTC</strong> am 28. Dez. Bitcoin verarbeitete <strong>1,005,818</strong> Transaktionen an einem Tag — erstmals über einer Million — und laut XWIN beginnt der Coinbase-Spotkauf, den Verkaufsdruck aufzunehmen.",
 "down_badge": "↓ Grund für den Rückzug",
 "down_k": "10-Jahres-Rendite 5,1% · Mt. Gox · FOMC-Warten — von $49,240 auf $47,710",
 "down_num": "$47,710",
 "down_p": "In New York stieg am 29. Dez. die 10-jährige US-Rendite zeitweise auf <strong>5.10%</strong> und schloss bei <strong>5.06%</strong> (höchster Stand seit dem 4. Dez.). Eine schwache 7-Jahres-Auktion mit <strong>4.985%</strong> und ein Dollarindex von <strong>106.8</strong> — höchster Stand seit März 2025 — belasteten zusätzlich. Der S&amp;P 500 fiel um <strong>−0.34%</strong> mit einem <a class=\"pulse-term\" href=\"#pulseGlossary\">Death Cross</a> (50-Tage-Schnitt unter dem 200-Tage-Schnitt), der Nasdaq um <strong>−0.61%</strong>, der Philadelphia-Halbleiterindex um <strong>−1.94%</strong>. Dass Mt.-Gox-Wallets <strong>34,358 BTC</strong> (etwa <strong>$1.66B</strong>) auf acht neue Adressen verschoben, ist ein weiteres Gewicht; dazu kommt das Warten auf die ab 1. Jan. geltenden KI-Chip-Exportbeschränkungen und das <strong>FOMC-Protokoll am 31. Dez. um 04:00 KST</strong> (84% Wahrscheinlichkeit für +25bp im Januar eingepreist). Der <a class=\"pulse-term\" href=\"#pulseGlossary\">Fear &amp; Greed</a>-Index steht bei <strong>12 (extreme Angst)</strong> — <strong>47 Tage in Folge</strong> extreme Angst, die drittlängste Serie seit 2018. Widerstand: <strong>$48,300–48,800</strong>, dann <strong>$49,150–49,550</strong>; Unterstützung: <strong>$47,650–47,700</strong>, dann <strong>$47,050–47,400</strong>.",
 "flow_badge": "⇄ Kapitalfluss",
 "flow_k": "70% der nahen Liquidationen sind Shorter oben · ETFs kaufen 3 Tage, aber −$1.97B auf 30 Tage",
 "flow_num": "$543.6M",
 "flow_p": "<strong>70%</strong> der nahen Level in der <a class=\"pulse-term\" href=\"#pulseGlossary\">Liquidationskarte</a> liegen in Shorts über dem Preis (<strong>$543.6M</strong>), dagegen <strong>$236.0M</strong> Longs darunter (größter Long $47,383, größter Short $48,778) — ein Ausbruch über $48,300 könnte einen Short-Squeeze bis $48,800 auslösen. Das <a class=\"pulse-term\" href=\"#pulseGlossary\">Open Interest</a> der Futures liegt bei etwa <strong>718,410 BTC</strong> ($34.49B, −0.96% in 24h, −6.9% in 7 Tagen), die <a class=\"pulse-term\" href=\"#pulseGlossary\">Funding Rate</a> bei <strong>+0.0041%</strong> je 8h. ETFs nahmen an drei Tagen in Folge <strong>+$449.3M</strong> auf, doch auf 30 Tage sind es <strong>−$1.97B</strong> und 2026 kumuliert etwa <strong>−$7.4B</strong> (rund 133,500 BTC). Strategy kaufte vom 21.–27. Dez. null BTC (erste Woche ohne Kauf seit Oktober; hält 855,000 BTC). Der <strong>7%</strong>-Abstand zwischen dem 90-Tage-Durchschnittspreis der Wal-Einzahlungen von <strong>$60.8k</strong> und dem der Privatanleger von <strong>$65.2k</strong> trat seit 2018 nur 2020 und 2022 auf (am 28. Dez., dem Reaktionstag auf den Kuba-Angriff, kamen zudem rund 5,000 BTC Wal-Einzahlungen). Der <a class=\"pulse-term\" href=\"#pulseGlossary\">Realized Price</a> (Durchschnittseinstand der Halter) liegt bei <strong>$49,410</strong>, der Langzeithalter-Durchschnitt bei <strong>$46,311</strong> — der Preis liegt noch unter beiden.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Heutige Bild-Erklärung — ganz einfach",
 "easy_p": "Die schwierigen Zahlen kurz beiseitelegen und zuerst <strong>ein Bild + einfache Worte</strong> ansehen.",
 "easy_badge": "Bildstand 2026-12-30 07:00 KST",
 "infog": {
  "kicker": "Bitcoin im Klartext",
  "title": "Die $50,000 nicht gehalten — Klammern an $48,000, drei Zahlen für heute",
  "sub": "Bitcoin hält in dünnem Jahresendhandel die Linie von $48,000 — heute in drei einfachen Zahlen.",
  "b1_h": "1. Kurs: $49,240 → $47,710 → jetzt rund $48,000",
  "b1_note": "Gegen 07:00 KST rund $48,000 — nach einem Sprung über Nacht auf $49,240 und einem Rückgang auf $47,710, während das Montagstief von $47,646 noch verteidigt wird.",
  "lad_high_e": "↑ Decke (Hoch des nächtlichen Sprungs)",
  "lad_high_v": "$49,240",
  "lad_now_e": "● Jetzt (07:00 KST)",
  "lad_now_v": "rund $48,000",
  "lad_low_e": "↓ Boden (Tief am 29.12. · über dem Montagstief $47,646)",
  "lad_low_v": "$47,710",
  "b1_aria": "Decke $49,240 · jetzt rund $48,000 · Boden $47,710",
  "b1_key": "Kernpunkt: $48,300–48,800 zurückerobern → $49,150–49,550 rückt ins Bild; Schluss unter $47,646 → $47,050–47,400, dann Angriff auf ein neues Tief.",
  "b2_h": "2. Flüsse: 70% der nahen Liquidationen sind Shorter oben",
  "b2_note": "70% der nahen Liquidationslevel sind Shorts über dem Preis ($543.6M), dagegen $236.0M Longs darunter. Größter Long $47,383 · größter Short $48,778.",
  "m_have": "Shorts oben $543.6M (70%)",
  "m_gap": "Longs unten $236.0M",
  "m_have_w": "70%",
  "m_gap_w": "30%",
  "m_aria": "Liquidationskarte: $543.6M in Shorts oben (70%), $236.0M in Longs unten (30%) — oben deutlich größer",
  "cap_left": "↑ Short-Liquidationen (oben $48,778 · $48,300–48,800)",
  "cap_right": "↓ Long-Liquidationen (unten $47,383 · $47,646)",
  "b3_h": "3. Termine: FOMC-Protokoll 31.12. 04:00 KST · 3 Tage in Folge ETF-Käufe",
  "b3_note": "ETFs nahmen am 28. Dez. +$147.8M auf, dritter Zuflusstag in Folge (3 Tage +$449.3M). Doch auf 30 Tage sind es −$1.97B und 2026 kumuliert −$7.4B.",
  "d_plus_e": "ETF am 28.12., ein Tag (IBIT +$78.1M · FBTC +$67.6M)",
  "d_plus_v": "+$147.8M",
  "d_minus_e": "30-Tage-ETF-Abfluss (3 Tage zusammen +$449.3M)",
  "d_minus_v": "−$1.97B",
  "d_aria": "ETF am 28. Dezember +$147.8M · 30 Tage kumuliert −$1.97B",
  "b4_h": "So liest man es jetzt",
  "c1_t": "Oben: $48,300–48,800 → $49,150–49,550",
  "c1_d": "Das Nachthoch von $49,240 zurückerobern und über $50,400 schließen öffnet $52,000.",
  "c2_t": "Unten: $47,646 → $47,050–47,400 → erneuter Test von $40,800",
  "c2_d": "Ein Schluss unter $47,646 lädt zu einem neuen Tief nach Weihnachten ein. Fällt $47,500, folgt $46,300 — im schlimmsten Fall ein erneuter Test des Tiefs vom 5. Dez. bei $40,800.",
  "c3_t": "Nächstes: FOMC-Protokoll 31.12. 04:00 KST · KI-Chip-Regeln ab 1.1.",
  "c3_d": "Der Markt preist eine 84%ige Wahrscheinlichkeit für +25bp im Januar ein. Ein hawkishes Protokoll könnte Renditen und Dollar wieder hochtreiben.",
  "foot": "Bildratgeber · Keine Anlageberatung · Stand 2026-12-30 07:00 KST"
 },
 "figcap": "Abbildung 1. Der Tag, an dem Bitcoin die $50K nicht hielt — jetzt rund <strong>$48,000</strong>, Nachthoch <strong>$49,240</strong> · Tief <strong>$47,710</strong> · Liquidationskarte Shorts <strong>$543.6M</strong> vs Longs <strong>$236.0M</strong> · ETF 3 Tage <strong>+$449.3M</strong>. Stand 2026-12-30 07:00 KST.",
 "sum_k": "3-Sekunden-Zusammenfassung",
 "sum1_b": "Über Nacht $49,240 → $47,710 → jetzt rund $48,000. Das Montagstief $47,646 hält noch.",
 "sum1_s": "$48,300–48,800 zurückerobern öffnet $49,150–49,550; ein Schluss unter $47,646 öffnet $47,050–47,400, dann ein neues Tief.",
 "sum2_b": "70% der nahen Liquidationen sind Shorts oben ($543.6M), Longs unten $236.0M.",
 "sum2_s": "OI 718,410 BTC (7 Tage −6.9%), Funding +0.0041%/8h, ETFs 3 Tage in Folge +$449.3M · 30 Tage −$1.97B · 2026 −$7.4B.",
 "sum3_b": "Fear &amp; Greed 12 (47 Tage in Folge extreme Angst), 10-Jahres-Rendite 5.06%, Mt. Gox 34,358 BTC, FOMC-Protokoll 31.12. 04:00 KST.",
 "sum3_s": "S&amp;P 500 Death Cross, Dollarindex 106.8, KI-Chip-Regeln ab 1.1., 84% Wahrscheinlichkeit für +25bp im Januar.",
 "gloss_title": "Schwierige Begriffe, in einer Zeile einfach",
 "gloss": [
  [
   "Spot-ETF",
   "Ein Bitcoin-Produkt, das man im Wertpapierdepot kauft. Nettozufluss = Geld kommt herein, Nettoabfluss = Geld geht hinaus"
  ],
  [
   "Netto-Börsenabfluss",
   "Mehr Coins verlassen Börsen, als hineinkommen. Gilt als Zeichen, dass das Angebot zum Verkauf sinkt"
  ],
  [
   "Open Interest (Futures & Optionen)",
   "Die Summe aller noch offenen Futures- und Optionskontrakte. Größer bedeutet stärkere Kursschwankungen"
  ],
  [
   "Liquidationskarte",
   "Eine Karte der Kurse, an denen gehebelte Trader zwangsweise verkaufen oder zurückkaufen müssen. Der Kurs wird dorthin gezogen"
  ],
  [
   "Funding Rate",
   "Die Gebühr, die Longs und Shorts bei Futures einander zahlen. Positiv heißt, die Longs (Bullish) zahlen"
  ],
  [
   "Realized Price",
   "Der durchschnittliche Kaufpreis aller Bitcoin. Darüber sind die meisten im Gewinn, darunter im Verlust"
  ],
  [
   "Wal-Einzahlungen",
   "Große Wallets (100+ BTC), die Coins an Börsen schicken. Mehr davon kann mehr Verkaufsangebot bedeuten"
  ],
  [
   "Death Cross",
   "Der 50-Tage-Schnitt fällt unter den 200-Tage-Schnitt. Meist als Bärensignal gelesen, die Trefferquote schwankt aber"
  ],
  [
   "Fear &amp; Greed (12)",
   "Ein 0–100-Thermometer der Marktstimmung. 12 ist ‘extreme Angst’ — sehr verängstigt"
  ],
  [
   "FOMC-Protokoll",
   "Das Protokoll der Zinssitzung der US-Notenbank. Ein Hinweis, wohin die Zinsen steuern"
  ],
  [
   "Kurzfristhalter (STH)",
   "Menschen, die kürzlich gekauft haben. Im Verlust verkaufen sie schnell und verkaufen in jede Erholung"
  ],
  [
   "Realized Cap",
   "Der ganze Markt bewertet zum Preis der letzten Bewegung jeder Coin — schrumpft er, schrumpfen auch die ‘Kosten’ im Markt"
  ]
 ],
 "views_h": "5 Stimmen von Personen und Institutionen",
 "views_p": "Kernpunkte öffentlicher X-Posts vom 29.–30. Dez. 2026 — öffnen Sie <strong>Original auf X ansehen</strong> auf jeder Karte zur direkten Prüfung.",
 "views_badge": "n=5 Stichprobe",
 "plain": "Einfach gesagt",
 "src": "Original auf X ansehen ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistisch · Wochenausblick",
   "date": "2026-12-29",
   "handle": "@Trader1PA",
   "role": "",
   "summary": "$BTC-Wochenausblick. Trotz mehrerer Versuche, weiter nach unten zu drücken, hat Bitcoin keine einzige Wochenkerze unter $46,428 geschlossen. Solange diese Wochenstruktur hält, scheint ein Weg auf $60,000 zunehmend wahrscheinlich.",
   "plain": "Keine Wochenkerze hat je unter $46,428 geschlossen — ein Zeichen, dass dort Käufer eingreifen. Hält diese Linie, sieht diese Chart-Lesung Weg bis $60,000."
  },
  {
   "cls": "neu",
   "tag": "Neutral · On-Chain-Check",
   "date": "2026-12-30",
   "handle": "@glassnode",
   "role": "",
   "summary": "Ein Glassnode-On-Chain-Check: Bitcoin ist tief im ‘Zyklusbodengebiet’ und handelt weit unter seinem 200-Wochen-Durchschnitt (etwa $69,000). In der Geschichte von Bitcoin gab es so tiefe Abschläge nur im Bärenmarkt 2022 — doch frühere Böden dieser Tiefe brauchten ebenfalls Monate.",
   "plain": "Die Daten sagen, dass es historisch sehr billig ist. Aber Böden brauchten meist Monate, nicht einen Tag — ein vorsichtiger Hinweis, noch keine schnelle Erholung zu erwarten."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Tagesbericht",
   "date": "2026-12-30",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "Über Nacht stieg es auf $49,240, verkaufte dann den ganzen Tag bis nahe $47,900 (−1.5% ggü. Montag). Mt.-Gox-Wallets verschoben 34,358 BTC (etwa $1.66B) auf acht neue Adressen, ohne Anzeichen von Verkauf oder Börseneinzahlung. Die US-10-Jahres-Rendite erreichte 5.1% vor dem FOMC-Protokoll im Dezember, und das Coinbase-Volumen liegt unter der Hälfte des Üblichen. Spot-ETFs nahmen am 28. Dez. +$147.8M auf, dritter Tag in Folge und $449M in drei Tagen — Geld kommt herein, hebt aber den Preis nicht. Strategy kaufte letzte Woche null (erste Woche ohne Kauf seit Oktober), und die Futures-Trader, bislang Käufer der Dips, verkauften heute mit, sodass das Open Interest mit etwa 720k BTC flach blieb. 70% der nahen Liquidationslevel sind Shorts oben ($543.6M, größter $48,778) gegen $236.0M Longs unten (größter $47,383). Der Preis liegt unter dem Realized Price von etwa $49.5k, Fear &amp; Greed bei 12. Widerstand $48,300–48,800, dann $49,150–49,550; Unterstützung $47,650–47,700, dann $47,050–47,400. Ein Schluss unter $47,646 wäre ein neues Tief nach Weihnachten.",
   "plain": "Die Erholung endete bei $49,240 und es rutschte zurück auf $47,900. ETFs kaufen, aber Renditen und Mt.-Gox-Nerven halten den Preis unten."
  },
  {
   "cls": "def",
   "tag": "Defensiv · Wochenprüfung",
   "date": "2026-12-29",
   "handle": "@Munts001",
   "role": "",
   "summary": "Eine Prüfung vom 29. Dez.: Bitcoin steht bei $48,191, etwa 18.2% über dem Tief vom 5. Dez. von $40,788 — eine stärkere Erholung als üblich. Glassnode verglich sie mit sieben großen Crashs seit 2018: Dezember 2026 liegt über deren typischem Pfad, aber 6 der 7 schlossen innerhalb von drei Monaten unter ihrem ersten Tief. ETFs nahmen am 28. Dez. +$147.8M und an drei Handelstagen +$449.3M auf, stehen aber auf 30 Tage bei −$1.97B; der Durchschnittseinstand der Halter ist $49,410 und der Langfristhalter $46,311, beide über dem Preis. Liquidationsschätzungen: etwa $369M Longs bei $47,000–47,500 gegen etwa $928M Shorts bei $50,300–51,700. Basis ist Seitwärts zwischen $47,500 und $49,700; ein Tagesschluss über $50,400 öffnet $52,000, unter $47,500 drohen $46,300 und ein erneuter Test des Tiefs vom 5. Dez. bei $40,800. Die nächste Prüfung ist das FOMC-Protokoll am 31. Dez. um 04:00 KST.",
   "plain": "Die Erholung ist stärker als üblich, doch die meisten früheren Crashs sahen das Tief innerhalb von drei Monaten wieder. Statt eine Richtung zu rufen, erwartet diese vorsichtige Sicht Seitwärts zwischen $47,500 und $49,700."
  },
  {
   "cls": "def",
   "tag": "Defensiv · Institutioneller Index",
   "date": "2026-12-30",
   "handle": "@xwincapital",
   "role": "",
   "summary": "Der XWIN Capital Index (30. Dez., Basis 04:00 JST) liegt bei 37/100, zwei Punkte über 35 (vorläufig) vom Vortag, weiter im Band ‘leichter Rückgang’ (20–39). Er sieht ‘Anzeichen einer Verbesserung der BTC-Spotnachfrage und ihrer Fähigkeit, Verkäufe aufzunehmen’, aber keine Trendwende angesichts jährlicher Kapitalabflüsse, hoher Zinsen und schwachem ETH. BTC $48,088 (−1.06%); US-Spot-ETFs am 28. Dez. +$147.8M, dritte Sitzung in Folge (+$449.3M) und +$155.4M über fünf Tage. Doch die ETF-Flüsse 2026 liegen bei etwa −133,500 BTC, die Realized Cap bei $994.57B (−11.3% im Jahresverlauf) und die scheinbare Nachfrage bei +762,958 BTC auf 30 Tage, aber −513,176 BTC im Jahr. Die 7-Tage-Durchschnitte der Binance-Wal-Einzahlungen fielen von 6,700 BTC am 8. Dez. auf 1,900 BTC am 28. Dez. (−72%), verlustbringende Kurzfristhalter-Einzahlungen von 30,370 BTC am 5. Dez. auf 7,400 BTC am 28. Dez. (−76%). Open Interest $34.49B (−0.96%), 718,410 BTC (−6.9% in 7 Tagen); Funding +0.0041%/8h.",
   "plain": "Eine vorsichtige 37: noch leichter Rückgang, doch ETF-Zuflüsse und Spotkäufe beginnen, den Verkaufsdruck aufzunehmen."
  }
 ],
 "cross_h": "Kurzfristige Stimmen sind Lärm — urteilen Sie mit den Langfrist-Indikatoren",
 "cross_lead": "Die heutigen X-Stimmen sind <strong>optimistisch 20% · neutral 40% · defensiv 40%</strong> — neutral und defensiv gleichauf. Prüfen Sie unsere Position mit den drei Langfrist-Indikatoren von BT Cycle.",
 "cross_cards": [
  [
   "/de/bottom.html",
   "Boden",
   "Bodenähnlichkeits-Score",
   "Nähe zum Boden aus Langfrist-Indikatoren →"
  ],
  [
   "/de/peak.html",
   "Top",
   "Überhitzungs-Score",
   "Überhitzung aus Langfrist-Indikatoren →"
  ],
  [
   "/de/halving.html",
   "Halving",
   "Halving-Position",
   "Wo wir im 4-Jahres-Zyklus stehen →"
  ]
 ],
 "operator_note": "<strong>Notiz des Betreibers</strong> — Kurzfristiger Lärm ist laut, aber echte Handelsentscheidungen bitte auch gegen die Langfrist-Indikatoren (Boden · Überhitzung) prüfen.",
 "faq_h": "Häufige Fragen",
 "faq": [
  [
   "Wie werden die optimistischen, neutralen und defensiven Prozente des Marktpulses berechnet?",
   "Wir haben die 5 öffentlichen Posts zur Marktrichtung auf X (Twitter) vom 29.–30. Dezember 2026 als Stichprobe genommen und sie als optimistisch 1 (20%), neutral·abwartend 2 (40%), vorsichtig·defensiv 2 (40%) eingestuft. Bei nur 5 Posts (n=5) gibt es keine statistische Aussagekraft; es ist ein Referenzindikator für die Marktstimmung."
  ],
  [
   "Warum stieg oder fiel Bitcoin heute?",
   "Bitcoin sprang über Nacht auf $49,240, rutschte dann auf ein Tief von $47,710 am 29. Dez. — knapp über dem Montagstief von $47,646 — und steht am 30. Dez. um 07:00 KST bei etwa $48,000. Stützend: drei Tage in Folge Spot-ETF-Zuflüsse (+$449.3M), ein Börsen-Nettoabfluss von 19,565 BTC und ein 72%iger Rückgang des Wal-Einzahlungsdrucks. Belastend: US-10-Jahres-Rendite 5.1%, S&amp;P-500-Death-Cross, Mt. Gox 34,358 BTC, Fear &amp; Greed 12 und das FOMC-Protokoll am 31. Dez. um 04:00 KST. Widerstand $48,300–48,800 und $49,150–49,550; Unterstützung $47,650–47,700 und $47,050–47,400."
  ],
  [
   "Kann ich allein anhand des Marktpulses handeln?",
   "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist Referenzmaterial. Prüfen Sie Ihre eigentliche Entscheidung zusammen mit den Langfrist-Indikatoren von BT Cycle — Bodensimilarität (bottom.html), Überhitzungsscore (peak.html) und Halving-Position (halving.html). Diese Seite ist keine Anlageberatung."
  ],
  [
   "Wo kann ich die zitierten Zahlen und Aussagen im Original prüfen?",
   "Die Schaltfläche ‘Original auf X ansehen’ auf jeder Karte führt direkt zum Beitrag. Die Zahlen entsprechen den Angaben in öffentlichen Posts mit Stand 2026-12-30 07:00 KST; Preise und Flussdaten können sich danach ändern."
  ]
 ],
 "faq3_html": "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche Entscheidung mit den Langfrist-Indikatoren von BT Cycle — <a href=\"/de/bottom.html\">Bodenähnlichkeit</a>, <a href=\"/de/peak.html\">Überhitzungs-Score</a>, <a href=\"/de/halving.html\">Halving-Position</a> — gegenprüfen. Diese Seite ist keine Anlageberatung.",
 "disc_title": "Anlegerhinweis · Quellenangabe",
 "disc": "Diese Seite fasst 5 öffentlich auf X (Twitter) am 29.–30. Dezember 2026 veröffentlichte Posts zusammen. Sie ist keine Anlageberatung und keine Kauf- oder Verkaufsempfehlung. Eine Stichprobe von n=5 hat keine statistische Aussagekraft. Öffnen Sie den Link <strong>Original auf X ansehen</strong> auf jeder Karte, um Text und Kontext zu prüfen. Zitierte Zahlen entsprechen den Originalposts und können sich ändern. Krypto-Assets sind hochriskant; ein Totalverlust des Kapitals ist möglich. <a href=\"/de/about.html#disclaimer\">Vollständiger Haftungsausschluss</a>",
 "foot_brand": "Kostenlose Werkzeuge und Guides, um den Bitcoin-Zyklus in Zahlen zu lesen. Kein Kaufsignal — ein Rechner, damit Sie selbst entscheiden können.",
 "foot_tools_h": "Werkzeuge",
 "foot_tools": [
  [
   "/de/",
   "Zyklus-Dashboard"
  ],
  [
   "/de/pulse.html",
   "Heutiger Marktpuls"
  ],
  [
   "/de/bottom.html",
   "Boden-Dashboard"
  ],
  [
   "/de/peak.html",
   "Top-Prognose"
  ],
  [
   "/de/cashflow.html",
   "Cashflow-Rechner (FIRE)"
  ],
  [
   "/de/why-bitcoin.html",
   "Warum Bitcoin"
  ],
  [
   "/de/strategies.html",
   "Strategien &amp; Backtest"
  ],
  [
   "/de/wallets.html",
   "Wallets-Vergleich"
  ],
  [
   "/de/halving.html",
   "Halving &amp; Zyklus"
  ],
  [
   "/de/altcoins.html",
   "Altcoins Top 30"
  ]
 ],
 "foot_site_h": "Seite",
 "foot_site": [
  [
   "/de/guides/",
   "Guides"
  ],
  [
   "/de/about.html",
   "Über die Seite &amp; Datenquellen"
  ],
  [
   "/contact.html",
   "Kontakt"
  ]
 ],
 "foot_privacy": [
  "/de/privacy.html",
  "Datenschutzerklärung"
 ],
 "foot_terms": [
  "/de/terms.html",
  "Nutzungsbedingungen"
 ],
 "foot_disc": "Nur zu Informationszwecken, keine Anlageberatung. Angezeigte Preise können verzögert oder ungenau sein. © <span data-year>2026</span> BT Cycle. Alle Rechte vorbehalten.",
 "foot_bottom_l": "Quellen des Marktpulses: 5 öffentliche X-Posts vom 29.–30. Dez. 2026 (Originallink auf jeder Karte) · Stichprobe n=5",
 "foot_links": [
  [
   "/de/privacy.html",
   "Datenschutz"
  ],
  [
   "/de/terms.html",
   "Nutzungsbedingungen"
  ],
  [
   "/de/about.html",
   "Betreiber"
  ],
  [
   "/de/about.html#verification",
   "Methodik"
  ],
  [
   "/de/about.html#sources",
   "Datenquellen"
  ],
  [
   "/de/about.html#disclaimer",
   "Haftungshinweis"
  ]
 ]
}

T["ja"] = {
 "title": "ビットコインは今日なぜ動いた？ 市場心理をひと目で | BT Cycle",
 "desc": "今日ビットコインが上がった・下がった理由と投資家心理を、毎朝1枚の図と3行でやさしく解説。楽観 20%·中立 40%·防御 40%.",
 "keywords": "ビットコイン市場パルス, ビットコイン心理, 今日ビットコインが動いた理由, X ツイッター 意見, ビットコイン市場温度, FOMC議事録, マウントゴックス, 米10年債利回り, デスクロス, 現物ETF, 清算マップ, 恐怖貪欲指数, クジラ入金",
 "author": "Chiyong Kim | BT Cycle 運営者",
 "tw_title": "ビットコイン市場パルス：今日なぜ動いた？ | BT Cycle",
 "tw_desc": "ビットコイン上昇・下落の理由と投資家心理を、むずかしい言葉なしで図と3行でやさしく見る毎朝のブリーフィングです。",
 "art_headline": "今日ビットコインはなぜ動いたか — Xの5つの視点から見る市場パルス（2026-12-30）",
 "art_desc": "2026年12月29〜30日のX（ツイッター）公開視点5件を楽観・中立・防御に分け、今日の市場温度と上げ下げの理由、需給ポイントを整理した市場心理スナップショット。",
 "art_about": "ビットコインの市場心理",
 "bc2": "市場パルス",
 "skip": "本文へスキップ",
 "menu_open": "メニューを開く",
 "nav_aria": "メインメニュー",
 "lang_aria": "言語",
 "nav": [
  [
   "/ja/",
   "ダッシュボード"
  ],
  [
   "/ja/pulse.html",
   "パルス"
  ],
  [
   "/ja/bottom.html",
   "底値"
  ],
  [
   "/ja/peak.html",
   "天井"
  ],
  [
   "/ja/halving.html",
   "半減期"
  ],
  [
   "/ja/wallets.html",
   "ウォレット比較"
  ],
  [
   "/ja/altcoins.html",
   "アルトコイン"
  ],
  [
   "/ja/cashflow.html",
   "キャッシュフロー"
  ],
  [
   "/ja/why-bitcoin.html",
   "ビットコイン入門"
  ],
  [
   "/ja/guides/",
   "ガイド"
  ],
  [
   "/ja/about.html",
   "このサイト"
  ],
  [
   "/contact.html",
   "お問い合わせ"
  ]
 ],
 "eyebrow": "Bitcoin Market Pulse · 2026-12-30",
 "h1": "今日のビットコイン、<span class=\"hl\">なぜ</span>動いた？",
 "lead": "X（ツイッター）に2026-12-29〜30に公開された市場の視点5件を集め、<strong>楽観・中立・防御</strong>に分けました。標本が小さい（n=5）ため、雰囲気を読む参考としてご覧ください。はじめて見る用語は下の<a class=\"pulse-term\" href=\"#easy-picture\">やさしい図解</a>で一行ずつ説明しています。",
 "stamp1": "基準 2026-12-30 07:00 KST",
 "stamp2": "X 公開投稿サンプル n=5",
 "stamp3": "投資助言ではありません",
 "gauge_k": "今日の市場温度",
 "gauge_verdict": "<span class=\"hl\">中立・防御が各40%</span> — $48,000にしがみつき、FOMC議事録を前に様子見",
 "gauge_n": "標本 n=5 · 2026-12-29〜30",
 "gauge_aria": "市場の見方温度計：楽観1件20%、中立2件40%、防御2件40% — 中立と防御が40%で同率",
 "gauge_read": "夜間に<strong>$49,240</strong>まで反発したビットコインは日中ずっと売られて<strong>$47,710</strong>まで下がり（月曜安値<strong>$47,646</strong>のすぐ上）、07:00 KST時点で約<strong>$48,000</strong>です。楽観（20%）は「<strong>週足が$46,428を下回って終わったことは一度もなく、この形が続けば$60,000の可能性が高まる</strong>」という週間見通しに、中立（40%）は「<strong>200週線をこれほど下回る割安は2022年の弱気相場のときだけ、過去の底も数か月かかった</strong>」というグラスノードの点検と「<strong>夜間の$49,240反発は崩れ、ETFが買っても価格が上がらない</strong>」というデイリーブリーフに、防御（40%）は「<strong>反発が例年より強くても7回中6回は3か月以内に安値を再確認、$47,500〜49,700のボックス</strong>」という週間点検と「<strong>XWIN指数37/100（やや下落）</strong>」に立っています。",
 "l_opt": "楽観",
 "l_neu": "中立",
 "l_def": "防御",
 "l_opt_n": "1件",
 "l_neu_n": "2件",
 "l_def_n": "2件",
 "why_h": "今日なぜ上がった・下がった",
 "why_p": "上がった材料 · 戻された材料 · 需給 — 3枚でまとめました。",
 "up_badge": "↑ 上がった理由",
 "up_k": "ETF3日連続の純流入 · 夜間$49,240へ反発",
 "up_num": "+$449.3M",
 "up_p": "夜間に<strong>$49,240</strong>まで反発し、日中売られても月曜安値<strong>$47,646</strong>は割らず<strong>$47,710</strong>で止まりました（07:00 KST約<strong>$48,000</strong>）。米国の<a class=\"pulse-term\" href=\"#pulseGlossary\">現物ETF</a>は12/28（月）<strong>+$147.8M</strong>（IBIT +$78.1M・FBTC +$67.6M）で3営業日連続の純流入、3日合計<strong>+$449.3M</strong>・直近5営業日<strong>+$155.4M</strong>です。12/28の<a class=\"pulse-term\" href=\"#pulseGlossary\">取引所純流出</a>は<strong>19,565 BTC</strong>、バイナンスへの100 BTC以上の<a class=\"pulse-term\" href=\"#pulseGlossary\">クジラ入金</a>の7日平均は12/8の<strong>6,700 BTC</strong>から12/28は<strong>1,900 BTC</strong>へ<strong>72%</strong>減りました。ビットコインは1日<strong>1,005,818件</strong>（初の100万件超）を処理し、XWINは「Coinbaseの現物買いが下落時の売りを吸収し始めた」と見ています。",
 "down_badge": "↓ 戻された理由",
 "down_k": "10年債5.1%・マウントゴックス・FOMC警戒 — $49,240から$47,710へ",
 "down_num": "$47,710",
 "down_p": "12/29のニューヨークで米10年債利回りは一時<strong>5.10%</strong>まで上がり<strong>5.06%</strong>で終了しました（12/4以来の高さ）。7年債入札は<strong>4.985%</strong>と低調で、ドル指数は<strong>106.8</strong>と2025年3月以来の高さです。S&amp;P 500は<strong>−0.34%</strong>で<a class=\"pulse-term\" href=\"#pulseGlossary\">デスクロス</a>（50日線が200日線を下回る）、ナスダック<strong>−0.61%</strong>、フィラデルフィア半導体<strong>−1.94%</strong>とリスク資産が押されました。マウントゴックス関連ウォレットが<strong>34,358 BTC</strong>（約<strong>$1.66B</strong>）を8つの新アドレスへ移したことも重しで、1/1施行のAIチップ輸出規制と<strong>12/31 04:00 KSTのFOMC議事録</strong>（1月+25bp利上げ確率<strong>84%</strong>）を前に様子見です。<a class=\"pulse-term\" href=\"#pulseGlossary\">恐怖貪欲指数</a>は<strong>12（極度の恐怖）</strong>で<strong>47日連続</strong>の極度の恐怖 — 2018年以来3番目に長い記録です。抵抗は<strong>$48,300〜48,800</strong>→<strong>$49,150〜49,550</strong>、支持は<strong>$47,650〜47,700</strong>→<strong>$47,050〜47,400</strong>です。",
 "flow_badge": "⇄ 需給ポイント",
 "flow_k": "直近の清算の70%が上側のショート · ETFは3日連続買いでも30日−$1.97B",
 "flow_num": "$543.6M",
 "flow_p": "直近の<a class=\"pulse-term\" href=\"#pulseGlossary\">清算マップ</a>の<strong>70%</strong>が価格の上のショート（<strong>$543.6M</strong>）、下のロングは<strong>$236.0M</strong>です（最大ロング$47,383・最大ショート$48,778）。$48,300を抜けると$48,800までショートの強制買い戻しが出やすい形です。先物の<a class=\"pulse-term\" href=\"#pulseGlossary\">未決済建玉</a>は約<strong>718,410 BTC</strong>（$34.49B、24時間−0.96%・7日−6.9%）に減り、<a class=\"pulse-term\" href=\"#pulseGlossary\">ファンディングレート</a>は<strong>+0.0041%</strong>/8時間です。ETFは3営業日連続<strong>+$449.3M</strong>ですが30日では<strong>−$1.97B</strong>、2026年累計は約<strong>−$7.4B</strong>（約133,500 BTC）です。ストラテジーは12/21〜27にビットコインを0個購入しました（10月以来の購入なしの週、855,000 BTC保有）。直近90日のクジラ入金平均価格<strong>$60.8k</strong>と個人<strong>$65.2k</strong>の<strong>7%</strong>差は2020・2022年にだけ出たシグナルです（12/28キューバ攻撃の反応日にも約5,000 BTCのクジラ入金）。<a class=\"pulse-term\" href=\"#pulseGlossary\">実現価格</a>（平均取得単価）は<strong>$49,410</strong>、長期保有者の平均単価は<strong>$46,311</strong>で、価格はまだその下です。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日のやさしい図解",
 "easy_p": "難しい数字はいったん脇に置いて、<strong>図1枚＋やさしい言葉</strong>で先に見ます。",
 "easy_badge": "図の基準 2026-12-30 07:00 KST",
 "infog": {
  "kicker": "やさしいビットコイン図解",
  "title": "5万ドルを守れず — $48,000にしがみつき、今日見る3つの数字",
  "sub": "年末の薄い板の中で$48,000線に耐えるビットコイン — 今日を3つの数字で整理しました。",
  "b1_h": "1. 価格: $49,240 → $47,710 → 今は約$48,000",
  "b1_note": "07:00 KST時点で約$48,000 — 夜間に$49,240まで反発し、$47,710まで下がったが月曜安値$47,646はまだ守っています。",
  "lad_high_e": "↑ 天井（夜間の反発高値）",
  "lad_high_v": "$49,240",
  "lad_now_e": "● 今（07:00 KST）",
  "lad_now_v": "約$48,000",
  "lad_low_e": "↓ 底（12/29安値・月曜$47,646の上）",
  "lad_low_v": "$47,710",
  "b1_aria": "天井 $49,240 · 今 約$48,000 · 底 $47,710",
  "b1_key": "ポイント: $48,300〜48,800を取り戻せば$49,150〜49,550が見え、$47,646を下回って引けると$47,050〜47,400→安値更新挑戦が開きます。",
  "b2_h": "2. 需給: 直近の清算の70%が上側のショート",
  "b2_note": "直近の清算レベルの70%が価格の上のショート（$543.6M）、下のロングは$236.0M。最大ロング$47,383・最大ショート$48,778。",
  "m_have": "上側ショート $543.6M (70%)",
  "m_gap": "下側ロング $236.0M",
  "m_have_w": "70%",
  "m_gap_w": "30%",
  "m_aria": "清算マップ: 上側ショート $543.6M(70%)、下側ロング $236.0M(30%) — 上側がずっと大きい",
  "cap_left": "↑ ショート清算（上 $48,778 · $48,300〜48,800）",
  "cap_right": "↓ ロング清算（下 $47,383 · $47,646）",
  "b3_h": "3. イベント: 12/31 04:00 FOMC議事録 · ETF3日連続買い",
  "b3_note": "ETFは12/28に+$147.8Mで3営業日連続の純流入（3日+$449.3M）。ただ30日では−$1.97B、2026年累計は−$7.4Bです。",
  "d_plus_e": "12/28 1日ETF（IBIT +$78.1M · FBTC +$67.6M）",
  "d_plus_v": "+$147.8M",
  "d_minus_e": "30日ETF純流出（3日合計 +$449.3M）",
  "d_minus_v": "−$1.97B",
  "d_aria": "12月28日の1日ETF +$147.8M · 30日累計 −$1.97B",
  "b4_h": "だから今は、こう見ればいい",
  "c1_t": "上: $48,300〜48,800 → $49,150〜49,550",
  "c1_d": "夜間高値$49,240を取り戻し$50,400の上で引ければ$52,000が開きます。",
  "c2_t": "下: $47,646 → $47,050〜47,400 → $40,800再試し",
  "c2_d": "$47,646を下回って引くとクリスマス後の安値更新挑戦です。$47,500を失うと$46,300、最悪12/5安値$40,800の再試しも開きます。",
  "c3_t": "次の予定: 12/31 04:00 KST FOMC議事録 · 1/1 AIチップ規制施行",
  "c3_d": "市場は1月+25bp利上げを84%の確率で見ています。議事録がタカ派なら金利・ドルが再び跳ねる可能性があります。",
  "foot": "やさしい図解 · 投資助言ではありません · 2026-12-30 07:00 KST基準"
 },
 "figcap": "図1. 5万ドルを守れなかった日の点検 — 今は約<strong>$48,000</strong>、夜間高値<strong>$49,240</strong>・安値<strong>$47,710</strong>・清算マップのショート<strong>$543.6M</strong> vs ロング<strong>$236.0M</strong>・ETF3日<strong>+$449.3M</strong>。数値は2026-12-30 07:00 KST基準です。",
 "sum_k": "3秒まとめ",
 "sum1_b": "夜間$49,240 → $47,710 → 今は約$48,000。月曜安値$47,646はまだ守った。",
 "sum1_s": "$48,300〜48,800を取り戻せば$49,150〜49,550、$47,646を下回って引ければ$47,050〜47,400→安値更新挑戦が開く。",
 "sum2_b": "直近の清算の70%が上側のショート（$543.6M）、下側のロングは$236.0M。",
 "sum2_s": "OI 718,410 BTC（7日−6.9%）、ファンディング +0.0041%/8h、ETF3日連続+$449.3M・30日−$1.97B・2026年−$7.4B。",
 "sum3_b": "恐怖貪欲12（47日連続の極度の恐怖）、10年債5.06%、マウントゴックス34,358 BTC、12/31 04:00 FOMC議事録。",
 "sum3_s": "S&amp;P 500デスクロス、ドル指数106.8、1/1 AIチップ規制施行、1月+25bp利上げ確率84%。",
 "gloss_title": "難しい用語を一行でやさしく",
 "gloss": [
  [
   "現物ETF",
   "証券口座で買うビットコイン商品。純流入＝お金が入る、純流出＝お金が出る"
  ],
  [
   "取引所純流出",
   "取引所から出たコインが入ったコインより多いこと。売ろうとする供給が減ったサインとして読みます"
  ],
  [
   "未決済建玉（先物・オプション）",
   "まだ決済されていない先物・オプション契約の総量。大きいほど価格が大きく揺れます"
  ],
  [
   "清算マップ",
   "レバレッジで買った人が強制的に売られたり買い戻されたりする価格帯の地図。価格はそこに磁石のように引かれます"
  ],
  [
   "ファンディングレート",
   "先物でロングとショートがやり取りする手数料。プラスならロング（上昇を見込む側）が払う"
  ],
  [
   "実現価格",
   "全ビットコインの平均購入価格。今の価格がその上なら大半が利益、下なら損失の領域"
  ],
  [
   "クジラ入金",
   "大きな財布（100 BTC以上）が取引所へコインを移すこと。増えると売り物が増える可能性"
  ],
  [
   "デスクロス",
   "50日平均線が200日平均線を下回ること。弱気サインとされますが的中率はまちまち"
  ],
  [
   "恐怖貪欲指数 (12)",
   "0〜100の市場心理温度。12は「極度の恐怖」でとても怖がっている状態"
  ],
  [
   "FOMC議事録",
   "米中央銀行（Fed）の金利会合の記録。政策金利の方向を測る手がかりになります"
  ],
  [
   "短期保有者 (STH)",
   "最近ビットコインを買った人たち。損が出ると早く売り、反発のたびに売る傾向があります"
  ],
  [
   "実現時価総額",
   "コインが最後に動いた価格で評価した全体の価値。減ると市場に入っている「原価」が小さくなったという意味"
  ]
 ],
 "views_h": "人物・機関の見方 5",
 "views_p": "2026-12-29〜30のX公開投稿の要旨 — 各カードの<strong>X原文を見る</strong>から直接確認してください。",
 "views_badge": "n=5 サンプル",
 "plain": "やさしく言うと",
 "src": "Xの原文を見る ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "楽観 · 週間見通し",
   "date": "2026-12-29",
   "handle": "@Trader1PA",
   "role": "",
   "summary": "$BTCの週間見通しです。何度も下へ押し込もうとしましたが、ビットコインは週足終値を$46,428の下で一度も付けていません。この週足の形が続く限り、$60,000へ向かう動きがますます現実味を帯びると見ています。",
   "plain": "週足が$46,428の下で一度も引けたことがないのは、その水準で買おうとする力が強いという意味です。この線が守られれば$60,000まで行けるという楽観的なチャート解釈です。"
  },
  {
   "cls": "neu",
   "tag": "中立 · オンチェーン点検",
   "date": "2026-12-30",
   "handle": "@glassnode",
   "role": "",
   "summary": "グラスノードのオンチェーン点検です。ビットコインは「サイクル底の領域」に深く入り、価格は200週移動平均線（約$69,000）を大きく下回っています。ビットコインの歴史でこれほど深い割安は2022年の弱気相場のときだけでした。ただ、過去のこうした底も形成までに数か月かかったと付け加えています。",
   "plain": "歴史的に見てもかなり安いというデータです。ただ底は一日で来るものではなく、ふつう数か月耐える必要があったので、今すぐの反発を期待するのは早いという慎重なコメントです。"
  },
  {
   "cls": "neu",
   "tag": "中立 · デイリーブリーフ",
   "date": "2026-12-30",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "夜間に$49,240まで上がった後、日中ずっと売られて$47,900付近（月曜比−1.5%）です。マウントゴックス関連のウォレットが34,358 BTC（約$1.66B）を8つの新アドレスに移しましたが、まだ売却や取引所入金の兆候はありません。米10年債が5.1%まで上がり12月のFOMC議事録を前に重しとなり、Coinbaseの出来高は普段の半分にも届きません。ETFは12/28に+$147.8Mで3日連続、3日合計+$449Mの流入ですが価格を押し上げられていません。ストラテジーは先週0個購入（10月以来初）で止まり、これまで買い手だった先物側も今日は売りに加わり、未決済建玉は約720k BTCで横ばいです。直近の清算の70%が上側のショート（$543.6M・最大$48,778）、下のロングは$236.0M（最大$47,383）です。実現価格約$49.5kの下、恐怖貪欲12。抵抗$48,300〜48,800→$49,150〜49,550、支持$47,650〜47,700→$47,050〜47,400。$47,646を下回って引くとクリスマス後の安値更新です。",
   "plain": "反発は$49,240で終わり、再び$47,900へ押されました。ETFが買っても金利とマウントゴックスの重しで価格が上がらない相場だというブリーフです。"
  },
  {
   "cls": "def",
   "tag": "防御 · 週間点検",
   "date": "2026-12-29",
   "handle": "@Munts001",
   "role": "",
   "summary": "12/29の点検です。ビットコインは12/5安値（$40,788）より約18.2%上の$48,191で、今回の反発は例年より強いです。グラスノードが2018年以降の7回の大きな暴落と比べており、2026年12月は例年の経路より上にありますが、7回中6回は3か月以内に最初の安値の下へ戻りました。ETFは12/28 +$147.8M・3営業日+$449.3Mですが30日は−$1.97B、平均保有者の取得単価は$49,410・長期保有者は$46,311で価格はまだその下です。清算推定は$47,000〜47,500のロング約$369M vs $50,300〜51,700のショート約$928M。基本は$47,500〜49,700のボックス往来で、$50,400の上で日足引けなら$52,000、$47,500を下回れば$46,300→12/5安値$40,800の再試しリスクが開きます。次の関門は12/31 04:00 KSTのFOMC議事録です。",
   "plain": "反発が例年より強くても、過去は3か月以内に安値を再び見た例が多めです。だから今すぐ方向を決めるより$47,500〜49,700の往来と見る慎重な見方です。"
  },
  {
   "cls": "def",
   "tag": "防御 · 機関指数",
   "date": "2026-12-30",
   "handle": "@xwincapital",
   "role": "",
   "summary": "XWINキャピタル指数（12/30 04:00 JST基準）は37/100で、前日35（暫定）より2ポイント上がったものの、依然「やや下落」（20〜39）の圏内です。「BTCの現物需要と売りを吸収する構造に改善の兆し」があるものの、年間の資本流出・高金利・ETHの低迷でトレンド転換ではないと見ています。BTC $48,088（−1.06%）、12/28の現物ETF +$147.8Mで3営業日連続（+$449.3M）、直近5営業日+$155.4Mです。一方、2026年のETFは約133,500 BTCの純流出、実現時価総額$994.57B（年初比−11.3%）、見かけの需要は30日+762,958 BTCでも年間−513,176 BTCです。バイナンスのクジラ入金7日平均は12/8 6,700 BTC→12/28 1,900 BTC（−72%）、短期保有者の損失玉の入金も12/5 30,370 BTC→12/28 7,400 BTC（−76%）へ減りました。未決済建玉$34.49B（−0.96%）・718,410 BTC（7日−6.9%）、ファンディング+0.0041%/8時間です。",
   "plain": "37点、まだ「やや下落」ですが、ETF流入と現物買いで売りを吸収する力がついてきたという慎重な評価です。"
  }
 ],
 "cross_h": "短期の見方はノイズ、判断は長期指標と一緒に",
 "cross_lead": "今日のXの見方は<strong>楽観20% · 中立40% · 防御40%</strong>で、中立と防御が拮抗しています。BT Cycleの長期指標3種で今の位置をクロスチェックしてください。",
 "cross_cards": [
  [
   "/ja/bottom.html",
   "底値予測",
   "底値類似度スコア",
   "長期指標で見る底値への近さ →"
  ],
  [
   "/ja/peak.html",
   "天井予測",
   "過熱スコア",
   "長期指標で見る過熱度合い →"
  ],
  [
   "/ja/halving.html",
   "半減期",
   "半減期ポジション",
   "4年サイクルでの今の位置 →"
  ]
 ],
 "operator_note": "<strong>運営者メモ</strong> — 短期のノイズはうるさいものの、実際の売買判断は長期指標（底値・過熱）と一緒にクロスチェックしてください。",
 "faq_h": "よくある質問",
 "faq": [
  [
   "市場パルスの楽観・中立・防御の割合はどう計算しましたか？",
   "2026-12-29〜30のX（ツイッター）に公開された市場方向に関する投稿5件を標本に、楽観1件（20%）、中立・様子見2件（40%）、慎重・防御2件（40%）に分類しました。標本が5件（n=5）だけで統計的な代表性はなく、市場の雰囲気を読む参考指標です。"
  ],
  [
   "今日ビットコインが上がったり下がったりした理由は何ですか？",
   "夜間に$49,240まで反発した後、12/29安値$47,710（月曜安値$47,646のすぐ上）まで下がり、12/30 07:00 KST時点で約$48,000です。反発の根拠はETF3営業日連続の純流入（+$449.3M）・取引所純流出19,565 BTC・クジラ入金圧力72%減、下落の根拠は米10年債5.1%・S&amp;P 500デスクロス・マウントゴックス34,358 BTC・恐怖貪欲指数12・12/31 04:00 KSTのFOMC議事録警戒です。抵抗は$48,300〜48,800と$49,150〜49,550、支持は$47,650〜47,700と$47,050〜47,400です。"
  ],
  [
   "市場パルスだけを見て売買を判断してもいいですか？",
   "いいえ。市場パルスは短期的な見方とニュース材料を整理した参考資料です。実際の判断はBT Cycleの長期指標である底値類似度（bottom.html）、過熱スコア（peak.html）、半減期の位置（halving.html）と合わせてクロスチェックしてください。このページは投資助言ではありません。"
  ],
  [
   "引用した数値と発言の原文はどこで確認できますか？",
   "各視点カードの「X原文を見る」ボタンから該当するX投稿へ直接移動できます。数値は2026-12-30 07:00 KST時点の公開投稿に表示された値で、以降の価格・需給指標は変わる場合があります。"
  ]
 ],
 "faq3_html": "いいえ。市場パルスは短期の見方とニュース材料をまとめた参考資料です。実際の判断はBT Cycleの長期指標である<a href=\"/ja/bottom.html\">底値類似度</a>、<a href=\"/ja/peak.html\">過熱スコア</a>、<a href=\"/ja/halving.html\">半減期ポジション</a>と一緒にクロスチェックしてください。このページは投資助言ではありません。",
 "disc_title": "投資上の注意 · 出典表示",
 "disc": "このページは2026-12-29〜30にX（ツイッター）で公開された投稿5件を要約した情報提供資料であり、投資助言・売買の推奨ではありません。標本n=5は統計的な代表性がありません。各視点カードの<strong>X原文を見る</strong>リンクから原文と文脈を直接確認してください。引用した数値は元投稿に表示された値が基準で、以降変わる場合があります。暗号資産は元本全額を失う可能性がある高リスク資産です。<a href=\"/ja/about.html#disclaimer\">全体の免責事項</a>",
 "foot_brand": "ビットコインのサイクルを数字で読むための無料ツールとガイド。買いシグナルではなく、ご自身で判断するための計算機です。",
 "foot_tools_h": "ツール",
 "foot_tools": [
  [
   "/ja/",
   "サイクルダッシュボード"
  ],
  [
   "/ja/pulse.html",
   "今日の市場パルス"
  ],
  [
   "/ja/bottom.html",
   "底値ダッシュボード"
  ],
  [
   "/ja/peak.html",
   "天井予測"
  ],
  [
   "/ja/cashflow.html",
   "キャッシュフロー計算機（FIRE）"
  ],
  [
   "/ja/why-bitcoin.html",
   "ビットコイン入門"
  ],
  [
   "/ja/strategies.html",
   "戦略比較とバックテスト"
  ],
  [
   "/ja/wallets.html",
   "ウォレット比較"
  ],
  [
   "/ja/halving.html",
   "半減期とサイクル"
  ],
  [
   "/ja/altcoins.html",
   "アルトコイン TOP30"
  ]
 ],
 "foot_site_h": "サイト",
 "foot_site": [
  [
   "/ja/guides/",
   "ガイド"
  ],
  [
   "/ja/about.html",
   "このサイトとデータ出典"
  ],
  [
   "/contact.html",
   "お問い合わせ"
  ]
 ],
 "foot_privacy": [
  "/ja/privacy.html",
  "プライバシーポリシー"
 ],
 "foot_terms": [
  "/ja/terms.html",
  "利用規約"
 ],
 "foot_disc": "情報提供のみを目的としており、投資勧誘ではありません。表示価格は遅延したり不正確な場合があります。© <span data-year>2026</span> BT Cycle. 無断転載を禁じます。",
 "foot_bottom_l": "市場パルスの出典: 2026-12-29〜30のX公開投稿5件（各カードの原文リンク） · 標本 n=5",
 "foot_links": [
  [
   "/ja/privacy.html",
   "プライバシー"
  ],
  [
   "/ja/terms.html",
   "利用規約"
  ],
  [
   "/ja/about.html",
   "運営者"
  ],
  [
   "/ja/about.html#verification",
   "方法論"
  ],
  [
   "/ja/about.html#sources",
   "データ出典"
  ],
  [
   "/ja/about.html#disclaimer",
   "免責事項"
  ]
 ]
}

T["es"] = {
 "title": "¿Por qué se movió Bitcoin hoy? Pulso del mercado de un vistazo | BT Cycle",
 "desc": "Por qué subió o bajó Bitcoin hoy y cómo está el ánimo de los inversores — cada mañana en una imagen y 3 líneas. Optimista 20% · Neutral 40% · Defensivo 40%.",
 "keywords": "pulso del mercado bitcoin, sentimiento bitcoin, por qué se movió bitcoin hoy, opiniones X twitter, temperatura del mercado bitcoin, actas del FOMC, Mt. Gox, rendimiento del bono a 10 años, cruce de la muerte, ETF al contado, mapa de liquidaciones, índice miedo y codicia, depósitos de ballenas",
 "author": "Chiyong Kim | Operador de BT Cycle",
 "tw_title": "Pulso del mercado de Bitcoin: ¿por qué se movió hoy? | BT Cycle",
 "tw_desc": "Motivos de la subida y bajada de Bitcoin y el sentimiento de los inversores, explicados sin tecnicismos en una imagen y 3 líneas.",
 "art_headline": "Por qué se movió Bitcoin hoy — pulso de mercado con 5 opiniones de X (2026-12-30)",
 "art_desc": "Instantánea del sentimiento que reparte 5 opiniones públicas de X (Twitter) del 29–30 de diciembre de 2026 en optimistas, neutrales y defensivas, con la temperatura del mercado, las razones del movimiento y los flujos.",
 "art_about": "sentimiento del mercado de Bitcoin",
 "bc2": "Pulso del mercado",
 "skip": "Saltar al contenido",
 "menu_open": "Abrir menú",
 "nav_aria": "Menú principal",
 "lang_aria": "Idioma",
 "nav": [
  [
   "/es/",
   "Panel"
  ],
  [
   "/es/pulse.html",
   "Pulso"
  ],
  [
   "/es/bottom.html",
   "Suelo"
  ],
  [
   "/es/peak.html",
   "Techo"
  ],
  [
   "/es/halving.html",
   "Halving"
  ],
  [
   "/es/wallets.html",
   "Billeteras"
  ],
  [
   "/es/altcoins.html",
   "Altcoins"
  ],
  [
   "/es/cashflow.html",
   "Flujo de caja"
  ],
  [
   "/es/why-bitcoin.html",
   "Por qué Bitcoin"
  ],
  [
   "/es/guides/",
   "Guías"
  ],
  [
   "/es/about.html",
   "Acerca de"
  ],
  [
   "/contact.html",
   "Contacto"
  ]
 ],
 "eyebrow": "Bitcoin Market Pulse · 2026-12-30",
 "h1": "Bitcoin hoy: <span class=\"hl\">¿por qué</span> se movió?",
 "lead": "Reunimos 5 opiniones públicas de mercado publicadas en X (Twitter) del 29 al 30 de diciembre de 2026 y las dividimos en <strong>optimistas, neutrales y defensivas</strong>. La muestra es pequeña (n=5), así que léelo solo como referencia del ánimo. Los términos poco familiares están explicados en una línea en la <a class=\"pulse-term\" href=\"#easy-picture\">guía visual</a> de abajo.",
 "stamp1": "A fecha de 2026-12-30 07:00 KST",
 "stamp2": "Publicaciones públicas en X, muestra n=5",
 "stamp3": "No es asesoramiento de inversión",
 "gauge_k": "Temperatura del mercado de hoy",
 "gauge_verdict": "<span class=\"hl\">Neutral · Defensivo 40% cada uno</span> — agarrándose a $48,000, a la espera de las actas del FOMC",
 "gauge_n": "Muestra n=5 · 29–30 dic. 2026",
 "gauge_aria": "Termómetro de miradas: optimista 1 publicación 20%, neutral 2 publicaciones 40%, defensivo 2 publicaciones 40% — neutral y defensivo empatan al 40%",
 "gauge_read": "Bitcoin rebotó de madrugada hasta <strong>$49,240</strong>, luego cayó todo el día hasta <strong>$47,710</strong> — justo por encima del mínimo del lunes de <strong>$47,646</strong> — y ronda los <strong>$48,000</strong> a las 07:00 KST. Optimista (20%) se apoya en la visión semanal de que <strong>ninguna vela semanal ha cerrado nunca por debajo de $46,428 y, mientras aguante, un movimiento hacia $60,000 es cada vez más probable</strong>; Neutral (40%) en la revisión de Glassnode de que <strong>un descuento tan profundo bajo la media de 200 semanas solo se vio en el mercado bajista de 2022 y los suelos anteriores aún tardaron meses</strong> y en el informe diario de que <strong>el rebote nocturno a $49,240 falló y los ETF compran sin levantar el precio</strong>; Defensivo (40%) en la revisión semanal de que <strong>aunque el rebote sea más fuerte de lo habitual, 6 de 7 caídas anteriores volvieron a probar el mínimo en tres meses — caja de $47,500–49,700</strong> — y en el <strong>índice XWIN en 37/100 (leve caída)</strong>.",
 "l_opt": "Optimista",
 "l_neu": "Neutral",
 "l_def": "Defensivo",
 "l_opt_n": "1 publicación",
 "l_neu_n": "2 publicaciones",
 "l_def_n": "2 publicaciones",
 "why_h": "Por qué subió y bajó hoy",
 "why_p": "Lo que lo subió · lo que lo devolvió · el flujo — en tres tarjetas.",
 "up_badge": "↑ Por qué subió",
 "up_k": "3 días seguidos de entradas en ETF · rebote nocturno a $49,240",
 "up_num": "+$449.3M",
 "up_p": "Bitcoin rebotó de madrugada a <strong>$49,240</strong> y, tras vender todo el día, no rompió el mínimo del lunes de <strong>$47,646</strong> y se detuvo en <strong>$47,710</strong> (unos <strong>$48,000</strong> a las 07:00 KST). Los <a class=\"pulse-term\" href=\"#pulseGlossary\">ETF al contado</a> de EE. UU. recibieron <strong>+$147.8M</strong> el lunes 28 de diciembre (IBIT +$78.1M, FBTC +$67.6M), tercer día seguido de entrada, <strong>+$449.3M</strong> en tres sesiones y <strong>+$155.4M</strong> en las últimas cinco. La <a class=\"pulse-term\" href=\"#pulseGlossary\">salida neta de bolsas</a> del 28 de diciembre fue de <strong>19,565 BTC</strong>, y la media de 7 días de <a class=\"pulse-term\" href=\"#pulseGlossary\">depósitos de ballenas</a> (100+ BTC) a Binance bajó un <strong>72%</strong>, de <strong>6,700 BTC</strong> el 8 de diciembre a <strong>1,900 BTC</strong> el 28. Bitcoin procesó <strong>1,005,818</strong> transacciones en un día — el primero por encima del millón — y XWIN señala que la compra al contado en Coinbase empieza a absorber las ventas.",
 "down_badge": "↓ Por qué se devolvió",
 "down_k": "Bono a 10 años en 5.1% · Mt. Gox · espera al FOMC — de $49,240 a $47,710",
 "down_num": "$47,710",
 "down_p": "En Nueva York del 29 de diciembre, el bono estadounidense a 10 años tocó <strong>5.10%</strong> y cerró en <strong>5.06%</strong> (máximo desde el 4 de diciembre). Una subasta débil a 7 años al <strong>4.985%</strong> y un índice del dólar en <strong>106.8</strong>, máximo desde marzo de 2025, añadieron presión. El S&amp;P 500 cayó <strong>−0.34%</strong> con un <a class=\"pulse-term\" href=\"#pulseGlossary\">cruce de la muerte</a> (media de 50 días por debajo de la de 200), el Nasdaq <strong>−0.61%</strong> y el índice de semiconductores de Filadelfia <strong>−1.94%</strong>. Que las billeteras de Mt. Gox movieran <strong>34,358 BTC</strong> (unos <strong>$1.66B</strong>) a ocho direcciones nuevas es otro peso, y el mercado espera las restricciones a la exportación de chips de IA vigentes desde el 1 de enero y las <strong>actas del FOMC a las 04:00 KST del 31 de diciembre</strong> (se descuenta un 84% de probabilidad de subida de +25bp en enero). El <a class=\"pulse-term\" href=\"#pulseGlossary\">índice Miedo y Codicia</a> está en <strong>12 (miedo extremo)</strong> — <strong>47 días seguidos</strong> de miedo extremo, la tercera racha más larga desde 2018. Resistencia: <strong>$48,300–48,800</strong>, luego <strong>$49,150–49,550</strong>; soporte: <strong>$47,650–47,700</strong>, luego <strong>$47,050–47,400</strong>.",
 "flow_badge": "⇄ Punto de flujo",
 "flow_k": "70% de las liquidaciones cercanas son cortos arriba · ETF compran 3 días vs −$1.97B en 30 días",
 "flow_num": "$543.6M",
 "flow_p": "El <strong>70%</strong> de los niveles cercanos del <a class=\"pulse-term\" href=\"#pulseGlossary\">mapa de liquidaciones</a> son cortos por encima del precio (<strong>$543.6M</strong>), frente a <strong>$236.0M</strong> de largos por debajo (mayor largo $47,383, mayor corto $48,778) — un quiebre sobre $48,300 podría forzar un short squeeze hasta $48,800. El <a class=\"pulse-term\" href=\"#pulseGlossary\">interés abierto</a> de futuros es de unos <strong>718,410 BTC</strong> ($34.49B, −0.96% en 24h, −6.9% en 7 días) y la <a class=\"pulse-term\" href=\"#pulseGlossary\">tasa de financiación</a> es <strong>+0.0041%</strong> cada 8h. Los ETF recibieron <strong>+$449.3M</strong> en tres sesiones seguidas, pero acumulan <strong>−$1.97B</strong> en 30 días y unos <strong>−$7.4B</strong> (unos 133,500 BTC) en 2026. Strategy compró cero BTC del 21 al 27 de diciembre (su primera semana sin compras desde octubre; tiene 855,000 BTC). La brecha del <strong>7%</strong> entre el precio medio de depósito de ballenas a 90 días de <strong>$60.8k</strong> y el de minoristas de <strong>$65.2k</strong> solo apareció en 2020 y 2022 (el 28 de diciembre, día de reacción al ataque a Cuba, también llegaron unos 5,000 BTC de ballenas). El <a class=\"pulse-term\" href=\"#pulseGlossary\">precio realizado</a> (coste medio de los tenedores) es <strong>$49,410</strong> y el de los tenedores de largo plazo <strong>$46,311</strong> — el precio sigue por debajo de ambos.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "La guía fácil en imágenes de hoy",
 "easy_p": "Deje los números difíciles por un momento y mire primero <strong>una imagen + palabras sencillas</strong>.",
 "easy_badge": "Gráfico a fecha de 2026-12-30 07:00 KST",
 "infog": {
  "kicker": "Bitcoin en palabras simples",
  "title": "Perdió los $50,000 — agarrándose a $48,000, tres números para hoy",
  "sub": "Bitcoin aguanta la línea de $48,000 con poca liquidez de fin de año — hoy en tres números simples.",
  "b1_h": "1. Precio: $49,240 → $47,710 → ahora unos $48,000",
  "b1_note": "Hacia las 07:00 KST ronda los $48,000 — tras rebotar de madrugada a $49,240 y caer a $47,710, todavía defiende el mínimo del lunes de $47,646.",
  "lad_high_e": "↑ Techo (máximo del rebote nocturno)",
  "lad_high_v": "$49,240",
  "lad_now_e": "● Ahora (07:00 KST)",
  "lad_now_v": "unos $48,000",
  "lad_low_e": "↓ Suelo (mínimo del 29 dic · sobre el $47,646 del lunes)",
  "lad_low_v": "$47,710",
  "b1_aria": "Techo $49,240 · ahora unos $48,000 · suelo $47,710",
  "b1_key": "Clave: recuperar $48,300–48,800 pone a la vista $49,150–49,550; un cierre bajo $47,646 abre $47,050–47,400 y luego un nuevo mínimo.",
  "b2_h": "2. Flujos: el 70% de las liquidaciones cercanas son cortos arriba",
  "b2_note": "El 70% de los niveles cercanos de liquidación son cortos sobre el precio ($543.6M), frente a $236.0M de largos abajo. Mayor largo $47,383 · mayor corto $48,778.",
  "m_have": "Cortos arriba $543.6M (70%)",
  "m_gap": "Largos abajo $236.0M",
  "m_have_w": "70%",
  "m_gap_w": "30%",
  "m_aria": "Mapa de liquidaciones: $543.6M en cortos arriba (70%), $236.0M en largos abajo (30%) — el grupo de arriba es mucho mayor",
  "cap_left": "↑ Liquidación de cortos (arriba $48,778 · $48,300–48,800)",
  "cap_right": "↓ Liquidación de largos (abajo $47,383 · $47,646)",
  "b3_h": "3. Eventos: actas del FOMC 31 dic 04:00 KST · 3 días seguidos de compras de ETF",
  "b3_note": "Los ETF recibieron +$147.8M el 28 dic, tercer día seguido (+$449.3M en tres días). Pero a 30 días son −$1.97B y en 2026 acumulan −$7.4B.",
  "d_plus_e": "ETF del 28 dic (IBIT +$78.1M · FBTC +$67.6M)",
  "d_plus_v": "+$147.8M",
  "d_minus_e": "Salida neta de ETF a 30 días (3 días +$449.3M)",
  "d_minus_v": "−$1.97B",
  "d_aria": "ETF del 28 de diciembre +$147.8M · acumulado a 30 días −$1.97B",
  "b4_h": "Así que así se lee ahora",
  "c1_t": "Arriba: $48,300–48,800 → $49,150–49,550",
  "c1_d": "Recuperar el máximo nocturno de $49,240 y cerrar sobre $50,400 abre $52,000.",
  "c2_t": "Abajo: $47,646 → $47,050–47,400 → nueva prueba de $40,800",
  "c2_d": "Un cierre bajo $47,646 invita a un nuevo mínimo tras la Navidad. Perder $47,500 lleva a $46,300 — en el peor caso, a probar el mínimo del 5 dic de $40,800.",
  "c3_t": "Próximo: actas del FOMC 31 dic 04:00 KST · restricciones de chips de IA desde el 1 ene",
  "c3_d": "El mercado ve un 84% de probabilidad de subida de +25bp en enero. Unas actas agresivas podrían volver a elevar tasas y dólar.",
  "foot": "Guía visual · No es asesoramiento de inversión · A fecha de 2026-12-30 07:00 KST"
 },
 "figcap": "Figura 1. El día que Bitcoin perdió los $50K — ahora unos <strong>$48,000</strong>, máximo nocturno <strong>$49,240</strong> · mínimo <strong>$47,710</strong> · mapa de liquidaciones cortos <strong>$543.6M</strong> vs largos <strong>$236.0M</strong> · ETF 3 días <strong>+$449.3M</strong>. Datos a 2026-12-30 07:00 KST.",
 "sum_k": "Resumen en 3 segundos",
 "sum1_b": "De madrugada $49,240 → $47,710 → ahora unos $48,000. El mínimo del lunes de $47,646 aún aguanta.",
 "sum1_s": "Recuperar $48,300–48,800 abre $49,150–49,550; un cierre bajo $47,646 abre $47,050–47,400 y luego un nuevo mínimo.",
 "sum2_b": "El 70% de las liquidaciones cercanas son cortos arriba ($543.6M); largos abajo $236.0M.",
 "sum2_s": "OI 718,410 BTC (−6.9% en 7 días), financiación +0.0041%/8h, ETF 3 días seguidos +$449.3M · 30 días −$1.97B · 2026 −$7.4B.",
 "sum3_b": "Miedo y Codicia 12 (47 días seguidos de miedo extremo), bono a 10 años 5.06%, Mt. Gox 34,358 BTC, actas del FOMC 31 dic 04:00 KST.",
 "sum3_s": "Cruce de la muerte del S&amp;P 500, índice del dólar 106.8, chips de IA desde el 1 ene, 84% de probabilidad de +25pb en enero.",
 "gloss_title": "Términos difíciles, en una línea fácil",
 "gloss": [
  [
   "ETF al contado",
   "Un producto de Bitcoin que compras en una cuenta de bolsa. Entrada neta = entra dinero, salida neta = sale dinero"
  ],
  [
   "Salida neta de bolsas",
   "Cuando salen de las bolsas más monedas de las que entran. Se lee como que la oferta en venta se reduce"
  ],
  [
   "Interés abierto (futuros y opciones)",
   "El total de contratos de futuros y opciones aún sin cerrar. Más grande = movimientos de precio más amplios"
  ],
  [
   "Mapa de liquidaciones",
   "Un mapa de los precios donde los apalancados son forzados a vender o recomprar. El precio tiende a ser atraído ahí"
  ],
  [
   "Tasa de financiación",
   "La comisión que largos y cortos se intercambian en futuros. Positiva = los largos (los alcistas) pagan"
  ],
  [
   "Precio realizado",
   "El precio medio de compra de todo el Bitcoin. Por encima, la mayoría gana; por debajo, pierde"
  ],
  [
   "Depósitos de ballenas",
   "Carteras grandes (100+ BTC) moviendo monedas a las bolsas. Más volumen puede significar más oferta en venta"
  ],
  [
   "Cruce de la muerte",
   "La media de 50 días cayendo por debajo de la de 200 días. Suele leerse como señal bajista, aunque su acierto varía"
  ],
  [
   "Miedo y Codicia (12)",
   "Un termómetro de 0 a 100 del ánimo del mercado. 12 es ‘miedo extremo’ — muchísimo miedo"
  ],
  [
   "Actas del FOMC",
   "El registro de la reunión de tasas del banco central de EE. UU. Una pista de hacia dónde van las tasas"
  ],
  [
   "Tenedor a corto plazo (STH)",
   "Quienes compraron hace poco. Suelen vender rápido si pierden y vender en cada rebote"
  ],
  [
   "Capitalización realizada",
   "Todo el mercado valorado al precio al que se movió cada moneda — si baja, baja el ‘coste’ que hay en el mercado"
  ]
 ],
 "views_h": "5 miradas de personas e instituciones",
 "views_p": "Puntos clave de publicaciones públicas de X del 29–30 dic 2026 — abre <strong>Ver original en X</strong> en cada tarjeta para comprobarlo.",
 "views_badge": "Muestra n=5",
 "plain": "En palabras simples",
 "src": "Ver original en X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimista · Perspectiva semanal",
   "date": "2026-12-29",
   "handle": "@Trader1PA",
   "role": "",
   "summary": "Perspectiva semanal de $BTC. A pesar de varios intentos de empujarlo más abajo, Bitcoin no ha cerrado ninguna vela semanal por debajo de $46,428. Mientras esta estructura semanal se mantenga, veo cada vez más probable un movimiento hacia $60,000.",
   "plain": "Que ninguna vela semanal haya cerrado bajo $46,428 indica que hay compradores fuertes en ese nivel. Si la línea aguanta, esta lectura de gráfico ve camino hasta $60,000."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Revisión on-chain",
   "date": "2026-12-30",
   "handle": "@glassnode",
   "role": "",
   "summary": "Revisión on-chain de Glassnode. Bitcoin está en lo más profundo del ‘territorio de suelo de ciclo’ y cotiza muy por debajo de su media móvil de 200 semanas (unos $69,000). En la historia de Bitcoin, un descuento tan profundo solo apareció en el mercado bajista de 2022 — pero los suelos anteriores a esta profundidad también tardaron meses en formarse.",
   "plain": "Los datos dicen que está muy barato en términos históricos. Pero los suelos suelen tardar meses, no un día: un comentario prudente que pide no esperar ya un rebote rápido."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Informe diario",
   "date": "2026-12-30",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "De madrugada rebotó a $49,240 y luego vendió todo el día hasta cerca de $47,900 (−1.5% frente al lunes). Billeteras ligadas a Mt. Gox movieron 34,358 BTC (unos $1.66B) a ocho direcciones nuevas, sin señal aún de venta ni de depósito en bolsas. El bono a 10 años de EE. UU. llegó a 5.1% antes de las actas del FOMC de diciembre, y el volumen de Coinbase está por debajo de la mitad de lo normal. Los ETF al contado recibieron +$147.8M el 28 dic, tercer día seguido y $449M en tres — entra dinero pero no levanta el precio. Strategy compró cero la semana pasada (primera semana sin compras desde octubre) y los futuros, que hasta ahora compraban las caídas, hoy se sumaron a vender, dejando el interés abierto plano en unos 720k BTC. El 70% de los niveles cercanos de liquidación son cortos arriba ($543.6M, mayor $48,778) frente a $236.0M de largos abajo (mayor $47,383). El precio está bajo el precio realizado cercano a $49.5k y Miedo y Codicia en 12. Resistencia $48,300–48,800 y luego $49,150–49,550; soporte $47,650–47,700 y luego $47,050–47,400. Un cierre bajo $47,646 sería un nuevo mínimo tras la Navidad.",
   "plain": "El rebote terminó en $49,240 y volvió a caer a $47,900. Los ETF compran, pero las tasas y los nervios por Mt. Gox mantienen el precio abajo."
  },
  {
   "cls": "def",
   "tag": "Defensiva · Revisión semanal",
   "date": "2026-12-29",
   "handle": "@Munts001",
   "role": "",
   "summary": "Revisión del 29 dic: Bitcoin está en $48,191, un 18.2% por encima de su mínimo del 5 dic de $40,788 — un rebote más fuerte de lo habitual. Glassnode lo comparó con siete grandes caídas desde 2018: diciembre de 2026 está por encima de su trayectoria típica, pero 6 de las 7 cerraron por debajo de su primer mínimo en tres meses. Los ETF recibieron +$147.8M el 28 dic y +$449.3M en tres sesiones, pero acumulan −$1.97B en 30 días; el coste medio de los tenedores es $49,410 y el de los de largo plazo $46,311, ambos sobre el precio. Estimaciones de liquidación: unos $369M de largos en $47,000–47,500 frente a unos $928M de cortos en $50,300–51,700. El escenario base es lateral entre $47,500 y $49,700; un cierre diario sobre $50,400 abre $52,000, y bajo $47,500 arriesga $46,300 y volver a probar el mínimo del 5 dic de $40,800. La próxima prueba son las actas del FOMC a las 04:00 KST del 31 de diciembre.",
   "plain": "El rebote es más fuerte de lo habitual, pero la mayoría de las caídas pasadas volvieron al mínimo en tres meses. Por eso, más que apostar por una dirección, esta visión prudente espera lateralidad entre $47,500 y $49,700."
  },
  {
   "cls": "def",
   "tag": "Defensiva · Índice institucional",
   "date": "2026-12-30",
   "handle": "@xwincapital",
   "role": "",
   "summary": "El índice XWIN Capital (30 dic, base 04:00 JST) está en 37/100, dos puntos más que 35 (provisional) del día anterior, todavía en la banda de ‘leve caída’ (20–39). Ve ‘señales de mejora en la demanda al contado de BTC y en su capacidad de absorber ventas’, pero no un cambio de tendencia por las salidas de capital anuales, las tasas altas y la debilidad de ETH. BTC $48,088 (−1.06%); ETF al contado de EE. UU. +$147.8M el 28 dic, tercer día seguido (+$449.3M) y +$155.4M en cinco días. Pero el flujo de ETF de 2026 es de unos −133,500 BTC, la capitalización realizada es $994.57B (−11.3% en el año) y la demanda aparente es +762,958 BTC a 30 días pero −513,176 BTC en el año. Los depósitos de ballenas en Binance, media de 7 días, bajaron de 6,700 BTC el 8 dic a 1,900 BTC el 28 dic (−72%), y los de tenedores de corto plazo en pérdida de 30,370 BTC el 5 dic a 7,400 BTC el 28 (−76%). Interés abierto $34.49B (−0.96%), 718,410 BTC (−6.9% en 7 días); financiación +0.0041%/8h.",
   "plain": "Un 37 prudente: todavía leve caída, pero las entradas de ETF y la compra al contado empiezan a absorber las ventas."
  }
 ],
 "cross_h": "La mirada de corto plazo es ruido; juzgue con los indicadores de largo plazo",
 "cross_lead": "Las miradas de X de hoy son <strong>optimista 20% · neutral 40% · defensivo 40%</strong> — neutral y defensivo empatan. Compruebe dónde estamos con los tres indicadores de largo plazo de BT Cycle.",
 "cross_cards": [
  [
   "/es/bottom.html",
   "Suelo",
   "Puntuación de similitud con el suelo",
   "Cercanía al suelo según indicadores de largo plazo →"
  ],
  [
   "/es/peak.html",
   "Techo",
   "Puntuación de sobrecalentamiento",
   "Grado de sobrecalentamiento a largo plazo →"
  ],
  [
   "/es/halving.html",
   "Halving",
   "Posición del halving",
   "Dónde estamos en el ciclo de 4 años →"
  ]
 ],
 "operator_note": "<strong>Nota del operador</strong> — El ruido de corto plazo es fuerte, pero cruce las decisiones reales con los indicadores de largo plazo (suelo · sobrecalentamiento).",
 "faq_h": "Preguntas frecuentes",
 "faq": [
  [
   "¿Cómo se calculan los porcentajes optimista, neutral y defensivo?",
   "Tomamos como muestra 5 publicaciones públicas sobre la dirección del mercado en X (Twitter) del 29–30 de diciembre de 2026 y las clasificamos en optimista 1 (20%), neutral·expectante 2 (40%), cautelosa·defensiva 2 (40%). Con solo 5 publicaciones (n=5) no hay representatividad estadística; es un indicador de referencia para leer el ánimo del mercado."
  ],
  [
   "¿Por qué subió o bajó Bitcoin hoy?",
   "Bitcoin rebotó de madrugada a $49,240 y luego cayó hasta un mínimo del 29 dic de $47,710 — justo por encima del mínimo del lunes de $47,646 — y a las 07:00 KST del 30 de diciembre ronda los $48,000. Lo que apoya: tres días seguidos de entradas en ETF al contado (+$449.3M), una salida neta de bolsas de 19,565 BTC y una caída del 72% en la presión de depósitos de ballenas. Lo que presiona: bono a 10 años de EE. UU. en 5.1%, cruce de la muerte del S&amp;P 500, los 34,358 BTC de Mt. Gox, Miedo y Codicia en 12 y las actas del FOMC a las 04:00 KST del 31 de diciembre. Resistencia $48,300–48,800 y $49,150–49,550; soporte $47,650–47,700 y $47,050–47,400."
  ],
  [
   "¿Puedo decidir mis operaciones solo con el pulso del mercado?",
   "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — similitud de suelo (bottom.html), puntuación de sobrecalentamiento (peak.html) y posición del halving (halving.html). Esta página no es asesoramiento de inversión."
  ],
  [
   "¿Dónde puedo comprobar las cifras y declaraciones originales?",
   "El botón ‘Ver original en X’ de cada tarjeta lleva directamente a la publicación. Las cifras son las mostradas en publicaciones públicas a fecha de 2026-12-30 07:00 KST; precios y flujos pueden cambiar después."
  ]
 ],
 "faq3_html": "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — <a href=\"/es/bottom.html\">similitud con el suelo</a>, <a href=\"/es/peak.html\">puntuación de sobrecalentamiento</a>, <a href=\"/es/halving.html\">posición del halving</a> — y esta página no es asesoramiento de inversión.",
 "disc_title": "Aviso al inversor · Fuentes",
 "disc": "Esta página es información que resume 5 publicaciones públicas en X (Twitter) del 29–30 de diciembre de 2026 y no es asesoramiento de inversión ni recomendación de compra o venta. Una muestra de n=5 no tiene representatividad estadística. Abre el enlace <strong>Ver original en X</strong> de cada tarjeta para comprobar el texto y el contexto. Las cifras citadas son las de las publicaciones originales y pueden cambiar. Los criptoactivos son de alto riesgo y puedes perder todo el principal. <a href=\"/es/about.html#disclaimer\">Aviso completo</a>",
 "foot_brand": "Herramientas y guías gratuitas para leer el ciclo de Bitcoin en cifras. No es una señal de compra: es una calculadora para que decidas tú.",
 "foot_tools_h": "Herramientas",
 "foot_tools": [
  [
   "/es/",
   "Panel del ciclo"
  ],
  [
   "/es/pulse.html",
   "Pulso del mercado de hoy"
  ],
  [
   "/es/bottom.html",
   "Panel de suelo"
  ],
  [
   "/es/peak.html",
   "Predictor de techo"
  ],
  [
   "/es/cashflow.html",
   "Calculadora de flujo de caja (FIRE)"
  ],
  [
   "/es/why-bitcoin.html",
   "Por qué Bitcoin"
  ],
  [
   "/es/strategies.html",
   "Estrategias y backtest"
  ],
  [
   "/es/wallets.html",
   "Comparación de billeteras"
  ],
  [
   "/es/halving.html",
   "Halving y ciclo"
  ],
  [
   "/es/altcoins.html",
   "Top 30 altcoins"
  ]
 ],
 "foot_site_h": "Sitio",
 "foot_site": [
  [
   "/es/guides/",
   "Guías"
  ],
  [
   "/es/about.html",
   "Acerca de y fuentes de datos"
  ],
  [
   "/contact.html",
   "Contacto"
  ]
 ],
 "foot_privacy": [
  "/es/privacy.html",
  "Política de privacidad"
 ],
 "foot_terms": [
  "/es/terms.html",
  "Términos de uso"
 ],
 "foot_disc": "Solo información; no es asesoramiento de inversión. Los precios pueden ir con retraso o ser inexactos. © <span data-year>2026</span> BT Cycle. Todos los derechos reservados.",
 "foot_bottom_l": "Fuentes del pulso: 5 publicaciones públicas de X del 29–30 dic 2026 (enlace original en cada tarjeta) · muestra n=5",
 "foot_links": [
  [
   "/es/privacy.html",
   "Privacidad"
  ],
  [
   "/es/terms.html",
   "Términos"
  ],
  [
   "/es/about.html",
   "Operador"
  ],
  [
   "/es/about.html#verification",
   "Metodología"
  ],
  [
   "/es/about.html#sources",
   "Fuentes de datos"
  ],
  [
   "/es/about.html#disclaimer",
   "Aviso legal"
  ]
 ]
}

T["zh"] = {
 "title": "比特币今天为什么涨跌？一眼看懂市场情绪 | BT Cycle",
 "desc": "今天比特币为什么涨跌，以及投资者情绪，每天早上用一张图和3行话轻松讲清。乐观 20% · 中性 40% · 防御 40%。",
 "keywords": "比特币市场脉搏, 比特币情绪, 今天比特币为什么动了, X 推特观点, 比特币市场温度, FOMC会议纪要, Mt. Gox, 美国10年期国债收益率, 死亡交叉, 现货ETF, 清算地图, 恐惧贪婪指数, 鲸鱼充值",
 "author": "Chiyong Kim | BT Cycle 运营者",
 "tw_title": "比特币市场脉搏：今天为什么动了？ | BT Cycle",
 "tw_desc": "比特币涨跌原因与投资者情绪，不用难词，用一张图和 3 句话轻松看懂的每日简报。",
 "art_headline": "今天比特币为什么动了 — 从 5 条 X 观点看市场脉搏（2026-12-30）",
 "art_desc": "把 2026 年 12 月 29–30 日 X（推特）公开的 5 条观点分为乐观、中立和防御，并整理今日市场温度、涨跌原因和资金供求要点的市场情绪快照。",
 "art_about": "比特币市场情绪",
 "bc2": "市场脉搏",
 "skip": "跳至内容",
 "menu_open": "打开菜单",
 "nav_aria": "主菜单",
 "lang_aria": "语言",
 "nav": [
  [
   "/zh/",
   "仪表盘"
  ],
  [
   "/zh/pulse.html",
   "市场脉搏"
  ],
  [
   "/zh/bottom.html",
   "底部"
  ],
  [
   "/zh/peak.html",
   "顶部"
  ],
  [
   "/zh/halving.html",
   "减半"
  ],
  [
   "/zh/wallets.html",
   "钱包"
  ],
  [
   "/zh/altcoins.html",
   "山寨币"
  ],
  [
   "/zh/cashflow.html",
   "现金流"
  ],
  [
   "/zh/why-bitcoin.html",
   "为什么选择比特币"
  ],
  [
   "/zh/guides/",
   "指南"
  ],
  [
   "/zh/about.html",
   "关于"
  ],
  [
   "/contact.html",
   "联系我们"
  ]
 ],
 "eyebrow": "Bitcoin Market Pulse · 2026-12-30",
 "h1": "今天的比特币，<span class=\"hl\">为什么</span>动了？",
 "lead": "我们收集了 2026-12-29~30 在 X（推特）公开的 5 条市场观点，并分为<strong>乐观、中立、防御</strong>。样本很小（n=5），请只当作判断气氛的参考。不熟悉的术语在下方<a class=\"pulse-term\" href=\"#easy-picture\">图解指南</a>中逐条用一句话解释。",
 "stamp1": "截至 2026-12-30 07:00 KST",
 "stamp2": "X 公开帖样本 n=5",
 "stamp3": "不是投资建议",
 "gauge_k": "今日市场温度",
 "gauge_verdict": "<span class=\"hl\">中立·防御各 40%</span> — 勉强守住 $48,000，等待 FOMC 会议纪要",
 "gauge_n": "样本 n=5 · 2026-12-29~30",
 "gauge_aria": "市场观点温度计：乐观 1 条 20%，中性 2 条 40%，防御 2 条 40% — 中性和防御各 40% 持平",
 "gauge_read": "比特币夜间一度反弹至 <strong>$49,240</strong>，随后全天回落至 <strong>$47,710</strong>（仅略高于周一的 <strong>$47,646</strong> 低点），07:00 KST 在 <strong>$48,000</strong> 附近。乐观（20%）基于周线观点——<strong>周线从未收在 $46,428 下方，只要这一结构保持，涨向 $60,000 的可能性越来越大</strong>；中立（40%）基于 Glassnode 的检查——<strong>200 周均线下方如此深的折价只在 2022 年熊市出现过，过去的底部也仍需数月形成</strong>，以及日报——<strong>夜间 $49,240 的反弹失败，ETF 在买也推不动价格</strong>；防御（40%）基于周度检查——<strong>即使反弹强于往年，7 次中仍有 6 次在三个月内回测低点，$47,500–49,700 区间</strong>，以及 <strong>XWIN 指数 37/100（小幅下跌）</strong>。",
 "l_opt": "乐观",
 "l_neu": "中性",
 "l_def": "防御",
 "l_opt_n": "1 条",
 "l_neu_n": "2 条",
 "l_def_n": "2 条",
 "why_h": "今天为什么涨跌",
 "why_p": "上涨的理由 · 回落的理由 · 资金流向 — 用 3 张卡片说清。",
 "up_badge": "↑ 上涨的理由",
 "up_k": "ETF 连续 3 日净流入 · 夜间反弹至 $49,240",
 "up_num": "+$449.3M",
 "up_p": "夜间最高反弹到 <strong>$49,240</strong>，全天回落后仍未跌破周一低点 <strong>$47,646</strong>，停在 <strong>$47,710</strong>（07:00 KST 约 <strong>$48,000</strong>）。美国<a class=\"pulse-term\" href=\"#pulseGlossary\">现货 ETF</a> 12/28（周一）净流入 <strong>+$147.8M</strong>（IBIT +$78.1M、FBTC +$67.6M），连续 3 个交易日净流入，3 日合计 <strong>+$449.3M</strong>、近 5 个交易日 <strong>+$155.4M</strong>。12/28 <a class=\"pulse-term\" href=\"#pulseGlossary\">交易所净流出</a>为 <strong>19,565 BTC</strong>，币安 100 BTC 以上<a class=\"pulse-term\" href=\"#pulseGlossary\">鲸鱼充值</a>的 7 日均值从 12/8 的 <strong>6,700 BTC</strong> 降至 12/28 的 <strong>1,900 BTC</strong>，减少 <strong>72%</strong>。比特币一天处理了 <strong>1,005,818</strong> 笔交易（史上首次突破 100 万笔），XWIN 认为 Coinbase 现货买盘已开始吸收下跌时的卖盘。",
 "down_badge": "↓ 回落的理由",
 "down_k": "10 年期 5.1% · Mt. Gox · FOMC 观望 — 从 $49,240 到 $47,710",
 "down_num": "$47,710",
 "down_p": "12/29 纽约市场，美国 10 年期国债收益率盘中升至 <strong>5.10%</strong>，收于 <strong>5.06%</strong>（12/4 以来最高）。7 年期国债拍卖以 <strong>4.985%</strong> 表现疲弱，美元指数 <strong>106.8</strong> 为 2025 年 3 月以来最高。S&amp;P 500 跌 <strong>−0.34%</strong> 并出现<a class=\"pulse-term\" href=\"#pulseGlossary\">死亡交叉</a>（50 日均线下穿 200 日均线），纳斯达克 <strong>−0.61%</strong>，费城半导体 <strong>−1.94%</strong>，风险资产承压。Mt. Gox 相关钱包把 <strong>34,358 BTC</strong>（约 <strong>$1.66B</strong>）转到 8 个新地址也是压力，加上 1/1 起实施的 AI 芯片出口管制和 <strong>12/31 04:00 KST FOMC 会议纪要</strong>（市场计入 1 月加息 +25bp 概率 <strong>84%</strong>）前的观望。<a class=\"pulse-term\" href=\"#pulseGlossary\">恐惧贪婪指数</a>为 <strong>12（极度恐惧）</strong>，已<strong>连续 47 天</strong>极度恐惧——2018 年以来第三长。阻力 <strong>$48,300~48,800</strong> → <strong>$49,150~49,550</strong>，支撑 <strong>$47,650~47,700</strong> → <strong>$47,050~47,400</strong>。",
 "flow_badge": "⇄ 资金流要点",
 "flow_k": "近端清算 70% 是上方空头 · ETF 连续 3 日买入但 30 日 −$1.97B",
 "flow_num": "$543.6M",
 "flow_p": "近端<a class=\"pulse-term\" href=\"#pulseGlossary\">清算地图</a>中 <strong>70%</strong> 在价格上方空头（<strong>$543.6M</strong>），下方多头为 <strong>$236.0M</strong>（最大多头 $47,383、最大空头 $48,778）——突破 $48,300 可能触发到 $48,800 的空头强制回补。期货<a class=\"pulse-term\" href=\"#pulseGlossary\">未平仓合约</a>约 <strong>718,410 BTC</strong>（$34.49B，24 小时 −0.96%、7 日 −6.9%），<a class=\"pulse-term\" href=\"#pulseGlossary\">资金费率</a>为每 8 小时 <strong>+0.0041%</strong>。ETF 连续 3 个交易日 <strong>+$449.3M</strong>，但 30 日为 <strong>−$1.97B</strong>，2026 年累计约 <strong>−$7.4B</strong>（约 133,500 BTC）。Strategy 12/21~27 买入 0 个比特币（10 月以来首个未买入的一周，持有 855,000 BTC）。近 90 日鲸鱼充值均价 <strong>$60.8k</strong> 与散户 <strong>$65.2k</strong> 的 <strong>7%</strong> 差距只在 2020 和 2022 年出现（12/28 古巴袭击反应日也有约 5,000 BTC 鲸鱼充值）。<a class=\"pulse-term\" href=\"#pulseGlossary\">实现价格</a>（持有者平均成本）为 <strong>$49,410</strong>，长期持有者平均成本 <strong>$46,311</strong>，价格仍在其下方。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日轻松图解",
 "easy_p": "先把难懂的数字放一放，先用<strong>一张图 + 大白话</strong>来看。",
 "easy_badge": "图解截至 2026-12-30 07:00 KST",
 "infog": {
  "kicker": "通俗比特币图解",
  "title": "没能守住 5 万 — 紧贴 $48,000，今天看三个数字",
  "sub": "年末流动性稀薄中比特币在 $48,000 一线坚持 — 用三个数字看懂今天。",
  "b1_h": "1. 价格：$49,240 → $47,710 → 现在约 $48,000",
  "b1_note": "07:00 KST 约 $48,000 — 夜间反弹到 $49,240 后回落到 $47,710，周一低点 $47,646 仍然守住。",
  "lad_high_e": "↑ 顶部（夜间反弹高点）",
  "lad_high_v": "$49,240",
  "lad_now_e": "● 现在（07:00 KST）",
  "lad_now_v": "约 $48,000",
  "lad_low_e": "↓ 底部（12/29 低点 · 高于周一 $47,646）",
  "lad_low_v": "$47,710",
  "b1_aria": "顶部 $49,240 · 现在约 $48,000 · 底部 $47,710",
  "b1_key": "要点：收复 $48,300~48,800 可看 $49,150~49,550；收在 $47,646 下方则打开 $47,050~47,400 → 再创新低。",
  "b2_h": "2. 供需：近端清算 70% 是上方空头",
  "b2_note": "近端清算位 70% 在价格上方空头（$543.6M），下方多头 $236.0M。最大多头 $47,383 · 最大空头 $48,778。",
  "m_have": "上方空头 $543.6M（70%）",
  "m_gap": "下方多头 $236.0M",
  "m_have_w": "70%",
  "m_gap_w": "30%",
  "m_aria": "清算地图：上方空头 $543.6M（70%），下方多头 $236.0M（30%）— 上方大得多",
  "cap_left": "↑ 空头清算（上方 $48,778 · $48,300~48,800）",
  "cap_right": "↓ 多头清算（下方 $47,383 · $47,646）",
  "b3_h": "3. 事件：12/31 04:00 FOMC 会议纪要 · ETF 连续 3 日买入",
  "b3_note": "ETF 12/28 净流入 +$147.8M，连续 3 个交易日（3 日 +$449.3M）。但 30 日为 −$1.97B，2026 年累计 −$7.4B。",
  "d_plus_e": "12/28 单日 ETF（IBIT +$78.1M · FBTC +$67.6M）",
  "d_plus_v": "+$147.8M",
  "d_minus_e": "30 日 ETF 净流出（3 日合计 +$449.3M）",
  "d_minus_v": "−$1.97B",
  "d_aria": "12 月 28 日单日 ETF +$147.8M · 30 日累计 −$1.97B",
  "b4_h": "所以现在这样看",
  "c1_t": "上方：$48,300~48,800 → $49,150~49,550",
  "c1_d": "收复夜间高点 $49,240 并收在 $50,400 上方，$52,000 就打开了。",
  "c2_t": "下方：$47,646 → $47,050~47,400 → 回测 $40,800",
  "c2_d": "收在 $47,646 下方将挑战圣诞后新低。失守 $47,500 则看 $46,300，最坏情况下回测 12/5 低点 $40,800。",
  "c3_t": "后续：12/31 04:00 KST FOMC 会议纪要 · 1/1 AI 芯片管制生效",
  "c3_d": "市场计入 1 月加息 +25bp 概率 84%。若纪要偏鹰，利率和美元可能再次跳升。",
  "foot": "通俗图解 · 非投资建议 · 截至 2026-12-30 07:00 KST"
 },
 "figcap": "图 1. 没能守住 5 万的这一天 — 现在约 <strong>$48,000</strong>，夜间高点 <strong>$49,240</strong> · 低点 <strong>$47,710</strong> · 清算地图空头 <strong>$543.6M</strong> vs 多头 <strong>$236.0M</strong> · ETF 3 日 <strong>+$449.3M</strong>。数据截至 2026-12-30 07:00 KST。",
 "sum_k": "3 秒总结",
 "sum1_b": "夜间 $49,240 → $47,710 → 现在约 $48,000。周一低点 $47,646 仍然守住。",
 "sum1_s": "收复 $48,300~48,800 看 $49,150~49,550；收在 $47,646 下方则打开 $47,050~47,400 → 挑战新低。",
 "sum2_b": "近端清算 70% 是上方空头（$543.6M），下方多头 $236.0M。",
 "sum2_s": "OI 718,410 BTC（7 日 −6.9%），资金费率 +0.0041%/8h，ETF 连续 3 日 +$449.3M · 30 日 −$1.97B · 2026 年 −$7.4B。",
 "sum3_b": "恐惧贪婪 12（连续 47 天极度恐惧），10 年期 5.06%，Mt. Gox 34,358 BTC，12/31 04:00 FOMC 会议纪要。",
 "sum3_s": "S&amp;P 500 死亡交叉，美元指数 106.8，1/1 AI 芯片管制生效，1 月加息 +25bp 概率 84%。",
 "gloss_title": "难懂的术语，一句话讲清",
 "gloss": [
  [
   "现货 ETF",
   "在证券账户里买的比特币产品。净流入＝钱进来，净流出＝钱出去"
  ],
  [
   "交易所净流出",
   "从交易所转出的币多于转入的币。说明准备卖出的筹码在减少"
  ],
  [
   "未平仓合约（期货·期权）",
   "还没结算的期货·期权合约总量。越大价格波动越大"
  ],
  [
   "清算地图",
   "杠杆交易者被强制卖出或买回的价格带地图。价格像磁铁一样被吸过去"
  ],
  [
   "资金费率",
   "期货中多头和空头互相支付的费用。为正说明多头（看涨的一方）在付钱"
  ],
  [
   "实现价格",
   "全部比特币的平均买入价。价格在其上方多数人盈利，下方则是亏损区"
  ],
  [
   "鲸鱼充值",
   "大钱包（100 BTC 以上）把币转到交易所。变多可能意味着卖压增加"
  ],
  [
   "死亡交叉",
   "50 日均线跌到 200 日均线下方。通常视为看跌信号，但准确率时高时低"
  ],
  [
   "恐惧贪婪指数（12）",
   "0~100 的市场情绪温度。12 是“极度恐惧”，非常害怕的状态"
  ],
  [
   "FOMC 会议纪要",
   "美国央行（Fed）利率会议的记录。判断基准利率方向的线索"
  ],
  [
   "短期持有者（STH）",
   "最近才买入比特币的人。亏损时容易快速卖出，反弹时也倾向卖出"
  ],
  [
   "实现市值",
   "按每枚币最后移动时的价格计算的全市场价值。缩水说明留在市场里的“成本”变小了"
  ]
 ],
 "views_h": "人物与机构的 5 个观点",
 "views_p": "2026-12-29~30 X 公开帖子要点 — 点击每张卡片的<strong>查看 X 原文</strong>直接核实。",
 "views_badge": "n=5 样本",
 "plain": "简单来说",
 "src": "查看 X 原文 ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "乐观 · 周线展望",
   "date": "2026-12-29",
   "handle": "@Trader1PA",
   "role": "",
   "summary": "$BTC 周线展望。尽管多次试图继续下压，比特币从未有一根周线收在 $46,428 下方。只要这一周线结构保持，我认为涨向 $60,000 的可能性越来越大。",
   "plain": "周线从未收在 $46,428 下方，说明那个价位有买盘承接。只要这条线守住，这是一种看到 $60,000 的乐观图表解读。"
  },
  {
   "cls": "neu",
   "tag": "中立 · 链上检查",
   "date": "2026-12-30",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnode 链上检查。比特币深处于“周期底部区域”，价格远低于 200 周移动均线（约 $69,000）。在比特币历史上，如此深的折价只在 2022 年熊市出现过——但过去这种深度的底部也花了数月才形成。",
   "plain": "数据显示从历史看已经非常便宜。但底部通常要熬几个月而不是一天——这是提醒现在还不必期待快速反弹的谨慎评论。"
  },
  {
   "cls": "neu",
   "tag": "中立 · 每日简报",
   "date": "2026-12-30",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "夜间一度反弹至 $49,240，随后全天回落至 $47,900 附近（较周一下跌 −1.5%）。Mt. Gox 相关钱包把 34,358 BTC（约 $1.66B）转到 8 个新地址，但目前没有卖出或转入交易所的迹象。美国 10 年期收益率升至 5.1%，在 12 月 FOMC 会议纪要前形成压力，Coinbase 成交量不到平时的一半。ETF 12/28 净流入 +$147.8M，连续 3 日、3 日合计 +$449M，但没能推高价格。Strategy 上周买入 0 个（10 月以来首次停手），此前一直在买跌的期货方今天也加入卖出，未平仓合约持平在约 720k BTC。近端清算 70% 是上方空头（$543.6M，最大 $48,778），下方多头 $236.0M（最大 $47,383）。价格在约 $49.5k 的实现价格下方，恐惧贪婪 12。阻力 $48,300~48,800 → $49,150~49,550，支撑 $47,650~47,700 → $47,050~47,400。收在 $47,646 下方就是圣诞后新低。",
   "plain": "反弹在 $49,240 止步，又回落到 $47,900。ETF 在买，但利率和 Mt. Gox 压力让价格涨不动——这就是今天的简报。"
  },
  {
   "cls": "def",
   "tag": "防御 · 周度检查",
   "date": "2026-12-29",
   "handle": "@Munts001",
   "role": "",
   "summary": "12/29 检查。比特币 $48,191，比 12/5 低点（$40,788）高约 18.2%，这次反弹比往年更强。Glassnode 与 2018 年以来 7 次大跌对比：2026 年 12 月高于往年的典型路径，但 7 次中有 6 次在三个月内跌回首个低点下方。ETF 12/28 +$147.8M、3 个交易日 +$449.3M，但 30 日 −$1.97B；平均持有者成本 $49,410、长期持有者 $46,311，价格仍在两者下方。清算估计：$47,000~47,500 多头约 $369M vs $50,300~51,700 空头约 $928M。基准情形是 $47,500~49,700 区间震荡；日线收在 $50,400 上方看 $52,000，跌破 $47,500 则看 $46,300 → 有回测 12/5 低点 $40,800 的风险。下一个关口是 12/31 04:00 KST FOMC 会议纪要。",
   "plain": "反弹虽比往年强，但过去多数都在三个月内回看低点。所以与其现在定方向，不如看成 $47,500~49,700 的震荡——这是谨慎的看法。"
  },
  {
   "cls": "def",
   "tag": "防御 · 机构指数",
   "date": "2026-12-30",
   "handle": "@xwincapital",
   "role": "",
   "summary": "XWIN 资本指数（12/30 04:00 JST 基准）为 37/100，比前一日 35（暂定）上升 2 点，但仍处于“小幅下跌”（20~39）区间。认为“BTC 现货需求和吸收卖盘的结构有改善迹象”，但因全年资本流出、高利率和 ETH 疲弱，尚未转为趋势反转。BTC $48,088（−1.06%），12/28 现货 ETF +$147.8M 连续 3 个交易日（+$449.3M），近 5 个交易日 +$155.4M。但 2026 年 ETF 净流出约 133,500 BTC，实现市值 $994.57B（年初以来 −11.3%），表观需求 30 日 +762,958 BTC 但全年 −513,176 BTC。币安鲸鱼充值 7 日均值从 12/8 的 6,700 BTC 降至 12/28 的 1,900 BTC（−72%），短期持有者亏损筹码充入也从 12/5 的 30,370 BTC 降至 12/28 的 7,400 BTC（−76%）。未平仓合约 $34.49B（−0.96%）·718,410 BTC（7 日 −6.9%），资金费率 +0.0041%/8 小时。",
   "plain": "37 分，仍是“小幅下跌”，但 ETF 流入和现货买盘开始形成吸收卖盘的力量——这是谨慎的评价。"
  }
 ],
 "cross_h": "短期观点是噪音，判断要和长期指标一起看",
 "cross_lead": "今天的 X 观点是<strong>乐观 20% · 中性 40% · 防御 40%</strong>，中性与防御持平。用 BT Cycle 的 3 个长期指标交叉确认现在的位置。",
 "cross_cards": [
  [
   "/zh/bottom.html",
   "底部预测",
   "底部相似度分数",
   "长期指标看的底部接近度 →"
  ],
  [
   "/zh/peak.html",
   "顶部预测",
   "过热分数",
   "长期指标看的过热程度 →"
  ],
  [
   "/zh/halving.html",
   "减半",
   "减半位置",
   "在 4 年周期中的位置 →"
  ]
 ],
 "operator_note": "<strong>运营者笔记</strong> — 短期噪音很吵，但真实的买卖判断请和长期指标（底部·过热）一起交叉确认。",
 "faq_h": "常见问题",
 "faq": [
  [
   "市场脉搏的乐观·中立·防御比例怎么算？",
   "以 2026-12-29~30 在 X（推特）公开的 5 条市场方向相关帖子为样本，分为乐观 1 条（20%）、中立·观望 2 条（40%）、谨慎·防御 2 条（40%）。样本只有 5 条（n=5），没有统计代表性，只作判断市场气氛的参考指标。"
  ],
  [
   "今天比特币涨跌的原因是什么？",
   "夜间反弹到 $49,240 后回落至 12/29 低点 $47,710（仅高于周一低点 $47,646），12/30 07:00 KST 约 $48,000。支撑反弹的是 ETF 连续 3 个交易日净流入（+$449.3M）、交易所净流出 19,565 BTC、鲸鱼充值压力下降 72%；造成回落的是美国 10 年期 5.1%、S&amp;P 500 死亡交叉、Mt. Gox 34,358 BTC、恐惧贪婪指数 12、12/31 04:00 KST FOMC 会议纪要前的观望。阻力 $48,300~48,800 和 $49,150~49,550，支撑 $47,650~47,700 和 $47,050~47,400。"
  ],
  [
   "只看市场脉搏就能决定买卖吗？",
   "不行。市场脉搏是整理短期观点和新闻材料的参考资料。实际判断请结合 BT Cycle 的长期指标——低点相似度（bottom.html）、过热分数（peak.html）和减半位置（halving.html）一起交叉确认。本页不是投资建议。"
  ],
  [
   "引用的数字和发言的原文在哪里可以看到？",
   "每张观点卡片的“查看 X 原文”按钮可直接跳转到对应帖子。数字为 2026-12-30 07:00 KST 公开帖子所示，之后价格和资金数据可能变化。"
  ]
 ],
 "faq3_html": "不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——<a href=\"/zh/bottom.html\">底部相似度</a>、<a href=\"/zh/peak.html\">过热分数</a>、<a href=\"/zh/halving.html\">减半位置</a>——一起交叉确认，本页不是投资建议。",
 "disc_title": "投资提示 · 来源声明",
 "disc": "本页是 2026-12-29~30 在 X（推特）公开的 5 条帖子的摘要信息，不构成投资建议或买卖推荐。样本 n=5 没有统计代表性。请通过每张卡片的<strong>查看 X 原文</strong>链接核实原文和语境。引用数字以原帖所示为准，之后可能变化。加密资产是高风险资产，可能损失全部本金。<a href=\"/zh/about.html#disclaimer\">完整免责声明</a>",
 "foot_brand": "用于阅读比特币周期数字的免费工具和指南。不是购买信号 - 一个计算器，以便您可以自己决定。",
 "foot_tools_h": "工具",
 "foot_tools": [
  [
   "/zh/",
   "周期仪表盘"
  ],
  [
   "/zh/pulse.html",
   "今日市场脉搏"
  ],
  [
   "/zh/bottom.html",
   "底部仪表盘"
  ],
  [
   "/zh/peak.html",
   "峰值预测器"
  ],
  [
   "/zh/cashflow.html",
   "现金流计算器（FIRE）"
  ],
  [
   "/zh/why-bitcoin.html",
   "为什么选择比特币"
  ],
  [
   "/zh/strategies.html",
   "策略与回测"
  ],
  [
   "/zh/wallets.html",
   "钱包对比"
  ],
  [
   "/zh/halving.html",
   "减半&amp;周期"
  ],
  [
   "/zh/altcoins.html",
   "山寨币前 30 名"
  ]
 ],
 "foot_site_h": "站点",
 "foot_site": [
  [
   "/zh/guides/",
   "指南"
  ],
  [
   "/zh/about.html",
   "关于和数据来源"
  ],
  [
   "/contact.html",
   "联系我们"
  ]
 ],
 "foot_privacy": [
  "/zh/privacy.html",
  "隐私政策"
 ],
 "foot_terms": [
  "/zh/terms.html",
  "使用条款"
 ],
 "foot_disc": "仅供参考；不是投资建议。价格可能会延迟或不准确。 © <span data-year>2026</span> BT Cycle。版权所有。",
 "foot_bottom_l": "市场脉搏来源：2026-12-29~30 X 公开帖子 5 条（各卡片原文链接）· 样本 n=5",
 "foot_links": [
  [
   "/zh/privacy.html",
   "隐私"
  ],
  [
   "/zh/terms.html",
   "使用条款"
  ],
  [
   "/zh/about.html",
   "运营者"
  ],
  [
   "/zh/about.html#verification",
   "方法论"
  ],
  [
   "/zh/about.html#sources",
   "数据来源"
  ],
  [
   "/zh/about.html#disclaimer",
   "免责声明"
  ]
 ]
}

# ---------------------------------------------------------------------------
# 공통 조각
# ---------------------------------------------------------------------------
def lang_switch(active):
    out = []
    for code in ("ko", "en", "de", "ja", "es", "zh"):
        if code == "ko":
            href = BASE + "/pulse.html"
        else:
            href = f"{BASE}/{code}/pulse.html"
        name, short = LANG_LABEL[code]
        cur = ' aria-current="true" class="is-active"' if code == active else ""
        out.append(f'<a href="{href}" hreflang="{HREFLANG[code]}" lang="{HREFLANG[code]}" aria-label="{name}"{cur}>{short}</a>')
    return "".join(out)


def hreflang_links():
    out = [f'<link rel="alternate" hreflang="ko" href="{BASE}/pulse.html">']
    for code in LANGS:
        out.append(f'<link rel="alternate" hreflang="{HREFLANG[code]}" href="{BASE}/{code}/pulse.html">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}/pulse.html">')
    return "\n".join(out)


def jsonld(code, d):
    url = f"{BASE}/{code}/pulse.html"
    faq = []
    for q, a in d["faq"]:
        faq.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        })
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": f"{BASE}/{code}/#website",
                "url": f"{BASE}/{code}/",
                "name": "BT Cycle",
                "inLanguage": LANG_ATTR[code],
                "description": d["art_about"],
            },
            {
                "@type": "Article",
                "@id": url + "#article",
                "headline": d["art_headline"],
                "description": d["art_desc"],
                "inLanguage": LANG_ATTR[code],
                "datePublished": "2026-12-30",
                "dateModified": "2026-12-30",
                "author": {
                    "@type": "Person",
                    "@id": f"{BASE}/#person",
                    "name": "Chiyong Kim",
                    "alternateName": "김치용",
                    "url": f"{BASE}/{code}/about.html",
                    "jobTitle": "BT Cycle operator",
                },
                "publisher": {"@type": "Organization", "name": "BT Cycle", "url": f"{BASE}/"},
                "mainEntityOfPage": url,
                "isPartOf": {"@id": f"{BASE}/{code}/#website"},
                "about": {"@type": "Thing", "name": d["art_about"]},
            },
            {
                "@type": "BreadcrumbList",
                "@id": url + "#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "BT Cycle", "item": f"{BASE}/{code}/"},
                    {"@type": "ListItem", "position": 2, "name": d["bc2"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "@id": url + "#faq",
                "inLanguage": LANG_ATTR[code],
                "mainEntity": faq,
            },
        ],
    }
    return json.dumps(graph, ensure_ascii=False, indent=2)


def infographic(info):
    """순수 HTML/CSS '5만 달러를 못 지켰다 — $48,000 턱걸이, 오늘 볼 숫자 세 가지' 인포그래픽 (6개국어 공통 구조, 2026-12-30)."""
    return f'''<div class="pulse-infog">
            <div class="pulse-infog-top">
              <span class="pulse-infog-kicker">{info["kicker"]}</span>
              <strong class="pulse-infog-title">{info["title"]}</strong>
              <p class="pulse-infog-sub">{info["sub"]}</p>
            </div>

            <div class="pulse-infog-box">
              <h3 class="pulse-infog-h">{info["b1_h"]}</h3>
              <p class="pulse-infog-note">{info["b1_note"]}</p>
              <div class="pulse-infog-ladder" role="img" aria-label="{info["b1_aria"]}">
                <span class="is-high"><em>{info["lad_high_e"]}</em><b>{info["lad_high_v"]}</b></span>
                <span class="is-now"><em>{info["lad_now_e"]}</em><b>{info["lad_now_v"]}</b></span>
                <span class="is-low"><em>{info["lad_low_e"]}</em><b>{info["lad_low_v"]}</b></span>
              </div>
              <p class="pulse-infog-key">{info["b1_key"]}</p>
            </div>

            <div class="pulse-infog-box">
              <h3 class="pulse-infog-h">{info["b2_h"]}</h3>
              <p class="pulse-infog-note">{info["b2_note"]}</p>
              <div class="pulse-infog-meter" role="img" aria-label="{info["m_aria"]}">
                <span class="is-have" style="width:{info.get("m_have_w", "61%")}">{info["m_have"]}</span>
                <span class="is-gap" style="width:{info.get("m_gap_w", "39%")}">{info["m_gap"]}</span>
              </div>
              <div class="pulse-infog-bar-cap">
                <span class="is-call">{info["cap_left"]}</span>
                <span class="is-put">{info["cap_right"]}</span>
              </div>
            </div>

            <div class="pulse-infog-box">
              <h3 class="pulse-infog-h">{info["b3_h"]}</h3>
              <p class="pulse-infog-note">{info["b3_note"]}</p>
              <div class="pulse-infog-diff" role="img" aria-label="{info["d_aria"]}">
                <span class="is-plus"><em>{info["d_plus_e"]}</em><b>{info["d_plus_v"]}</b></span>
                <span class="is-minus"><em>{info["d_minus_e"]}</em><b>{info["d_minus_v"]}</b></span>
              </div>
            </div>

            <div class="pulse-infog-box">
              <h3 class="pulse-infog-h">{info["b4_h"]}</h3>
              <ol class="pulse-infog-checks">
                <li class="is-1"><b>1</b><div><strong>{info["c1_t"]}</strong><span>{info["c1_d"]}</span></div></li>
                <li class="is-2"><b>2</b><div><strong>{info["c2_t"]}</strong><span>{info["c2_d"]}</span></div></li>
                <li class="is-3"><b>3</b><div><strong>{info["c3_t"]}</strong><span>{info["c3_d"]}</span></div></li>
              </ol>
            </div>

            <p class="pulse-infog-foot">{info["foot"]}</p>
          </div>'''


def build_page(code):
    d = T[code]
    url = f"{BASE}/{code}/pulse.html"
    nav_items = []
    for href, label in d["nav"]:
        cur = ' aria-current="page"' if href.endswith("/pulse.html") else ""
        nav_items.append(f'      <a href="{href}"{cur}>{label}</a>')
    _cls = [v["cls"] for v in d["views"]]
    _pct = {k: round(_cls.count(k) * 100 / len(_cls)) for k in ("opt", "neu", "def")}
    nav_html = "\n".join(nav_items)

    gloss_html = "\n".join(
        f'''              <div class="pulse-gloss-item">
                <dt>{dt}</dt>
                <dd>{dd}</dd>
              </div>''' for dt, dd in d["gloss"])

    view_html = []
    for vi, v in enumerate(d["views"]):
        v = dict(v, url=X_URLS[vi])
        role = f'\n          <span class="pulse-role">{v["role"]}</span>' if v["role"] else ""
        view_html.append(f'''        <article class="pulse-view is-{v["cls"]}">
          <div class="pulse-view-head">
            <span class="pulse-tag is-{v["cls"]}">{v["tag"]}</span>
            <span class="pulse-date">{v["date"]}</span>
          </div>
          <h3 class="pulse-handle">{v["handle"]}</h3>{role}
          <p class="pulse-summary">
            {v["summary"]}
          </p>
          <p class="pulse-plain"><b>{d["plain"]}</b>{v["plain"]}</p>
          <a class="btn btn-sm pulse-src" href="{v["url"]}" target="_blank" rel="noopener noreferrer">{d["src"]}</a>
        </article>''')
    views_html = "\n\n".join(view_html)

    cross_cards = "\n".join(f'''          <a class="pulse-tool" href="{href}">
            <span class="pulse-tool-k">{k}</span>
            <strong>{s}</strong>
            <span class="pulse-tool-d">{desc}</span>
          </a>''' for href, k, s, desc in d["cross_cards"])

    faq_items = []
    for i, (q, a) in enumerate(d["faq"]):
        ans = d["faq3_html"] if i == 2 else a
        faq_items.append(f'''        <article class="faq-item">
          <h3>{q}</h3>
          <p>{ans}</p>
        </article>''')
    faq_html = "\n".join(faq_items)

    foot_tools = "\n".join(f'          <li><a href="{h}">{l}</a></li>' for h, l in d["foot_tools"])
    foot_site = "\n".join(f'          <li><a href="{h}">{l}</a></li>' for h, l in d["foot_site"])
    foot_links = " · ".join(f'<a href="{h}">{l}</a>' for h, l in d["foot_links"])
    join_links = f'<a href="{d["foot_privacy"][0]}">{d["foot_privacy"][1]}</a> · <a href="{d["foot_terms"][0]}">{d["foot_terms"][1]}</a>'

    html = f'''<!DOCTYPE html>
<html lang="{LANG_ATTR[code]}">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-57Q9JVQK"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="google-adsense-account" content="ca-pub-5269886012356494">
<meta name="google-site-verification" content="JKORv9r5mbYk0DsGjeopg1cc8YV_ilF0mCA6feWlz6Q" />
<meta name="bitmedia-site-verification" content="1abe45c7192899b8968239951df7eb4e" />
<meta name="naver-site-verification" content="15ef0366ad24c88346e36aec59587d436caeef8c" />
<title>{d["title"]}</title>
<meta name="description" content="{d["desc"]}">
<meta name="keywords" content="{d["keywords"]}">
<meta name="author" content="{d["author"]}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
{hreflang_links()}
<meta property="og:type" content="article">
<meta property="og:site_name" content="BT Cycle">
<meta property="og:title" content="{d["title"]}">
<meta property="og:description" content="{d["desc"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/img/og-cover.png">
<meta property="og:locale" content="{OG_LOCALE[code]}">
<meta property="article:published_time" content="2026-12-30T07:00:00+09:00">
<meta property="article:modified_time" content="2026-12-30T07:00:00+09:00">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{d["tw_title"]}">
<meta name="twitter:description" content="{d["tw_desc"]}">
<meta name="twitter:image" content="{BASE}/assets/img/og-cover.png">

<meta name="theme-color" content="#080b12">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/assets/img/favicon-64.png" sizes="64x64" type="image/png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/img/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="BitCycle">
<meta name="format-detection" content="telephone=no">
<link rel="manifest" href="/manifest.json">
<link rel="stylesheet" href="/assets/css/style.css">

<script type="application/ld+json">
{jsonld(code, d)}
</script>
<!-- Vercel Web Analytics -->
<script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
<script defer src="/_vercel/insights/script.js"></script>
</head>
<body class="pulse-page">
<a class="skip-link" href="#main">{d["skip"]}</a>

<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/{code}/">
      <span class="brand-mark" aria-hidden="true">₿</span>
      BT Cycle <span class="brand-sub">BTCYCLE</span>
    </a>
    <button class="nav-toggle" aria-label="{d["menu_open"]}" aria-expanded="false" aria-controls="siteNav">☰</button>
    <nav class="site-nav" id="siteNav" aria-label="{d["nav_aria"]}">
{nav_html}
    </nav>
    <div class="lang-switch" aria-label="{d["lang_aria"]}">{lang_switch(code)}</div>
  </div>
</header>

<main id="main">
  <!-- ============================ 히어로 ============================ -->
  <section class="hero">
    <div class="wrap">
      <span class="eyebrow">{d["eyebrow"]}</span>
      <h1>{d["h1"]}</h1>
      <p class="hero-lead">
        {d["lead"]}
      </p>
      <div class="pulse-stamp">
        <span class="badge badge-btc">{d["stamp1"]}</span>
        <span class="badge">{d["stamp2"]}</span>
        <span class="badge">{d["stamp3"]}</span>
      </div>

      <!-- 오늘의 시장 온도 — 낙관 / 중립 / 방어 게이지 -->
      <section class="pulse-gauge-card card" aria-labelledby="pulseGaugeTitle">
        <div class="pulse-gauge-head">
          <div>
            <span class="pulse-gauge-k">{d["gauge_k"]}</span>
            <h2 class="pulse-gauge-verdict" id="pulseGaugeTitle">{d["gauge_verdict"]}</h2>
          </div>
          <span class="pulse-gauge-n">{d["gauge_n"]}</span>
        </div>

        <div class="pulse-gauge" role="img" aria-label="{d["gauge_aria"]}">
          <div class="pulse-gauge-track" aria-hidden="true">
            <span class="pulse-seg is-opt" style="width:{_pct["opt"]}%"><b>{_pct["opt"]}%</b></span>
            <span class="pulse-seg is-neu" style="width:{_pct["neu"]}%"><b>{_pct["neu"]}%</b></span>
            <span class="pulse-seg is-def" style="width:{_pct["def"]}%"><b>{_pct["def"]}%</b></span>
          </div>
          <ul class="pulse-legend">
            <li class="is-opt">
              <span class="pulse-legend-k"><i aria-hidden="true"></i>{d["l_opt"]}</span>
              <strong>{_pct["opt"]}%<em>{d["l_opt_n"]}</em></strong>
            </li>
            <li class="is-neu">
              <span class="pulse-legend-k"><i aria-hidden="true"></i>{d["l_neu"]}</span>
              <strong>{_pct["neu"]}%<em>{d["l_neu_n"]}</em></strong>
            </li>
            <li class="is-def">
              <span class="pulse-legend-k"><i aria-hidden="true"></i>{d["l_def"]}</span>
              <strong>{_pct["def"]}%<em>{d["l_def_n"]}</em></strong>
            </li>
          </ul>
        </div>

        <p class="pulse-gauge-read">
          {d["gauge_read"]}
        </p>
      </section>
    </div>
  </section>

  <!-- ============================ 오늘 왜 오르내렸나 ============================ -->
  <section class="section-sm" aria-labelledby="whyTitle">
    <div class="wrap">
      <div class="section-head">
        <div>
          <h2 id="whyTitle">{d["why_h"]}</h2>
          <p>{d["why_p"]}</p>
        </div>
      </div>

      <div class="pulse-why-grid">
        <article class="pulse-why is-up">
          <div class="pulse-why-head">
            <span class="pulse-why-badge">{d["up_badge"]}</span>
            <span class="pulse-why-k">{d["up_k"]}</span>
          </div>
          <div class="pulse-why-num">{d["up_num"]}</div>
          <p>
            {d["up_p"]}
          </p>
        </article>

        <article class="pulse-why is-down">
          <div class="pulse-why-head">
            <span class="pulse-why-badge">{d["down_badge"]}</span>
            <span class="pulse-why-k">{d["down_k"]}</span>
          </div>
          <div class="pulse-why-num">{d["down_num"]}</div>
          <p>
            {d["down_p"]}
          </p>
        </article>

        <article class="pulse-why is-flow">
          <div class="pulse-why-head">
            <span class="pulse-why-badge">{d["flow_badge"]}</span>
            <span class="pulse-why-k">{d["flow_k"]}</span>
          </div>
          <div class="pulse-why-num">{d["flow_num"]}</div>
          <p>
            {d["flow_p"]}
          </p>
        </article>
      </div>
    </div>
  </section>

  <!-- ============================ 오늘의 쉬운 그림 해설 ============================ -->
  <section class="section-sm" aria-labelledby="easyTitle" id="easy-picture">
    <div class="wrap">
      <div class="section-head">
        <div>
          <span class="eyebrow">{d["easy_eyebrow"]}</span>
          <h2 id="easyTitle">{d["easy_h"]}</h2>
          <p>{d["easy_p"]}</p>
        </div>
        <span class="badge badge-btc">{d["easy_badge"]}</span>
      </div>

      <div class="pulse-easy-grid">
        <figure class="pulse-figure pulse-figure-html card is-infog">
          {infographic(d["infog"])}
          <figcaption>{d["figcap"]}</figcaption>
        </figure>

        <div class="pulse-easy-side">
          <div class="pulse-easy-summary card">
            <span class="pulse-easy-summary-k">{d["sum_k"]}</span>
            <ol class="pulse-easy-list">
              <li>
                <b>{d["sum1_b"]}</b>
                <span>{d["sum1_s"]}</span>
              </li>
              <li>
                <b>{d["sum2_b"]}</b>
                <span>{d["sum2_s"]}</span>
              </li>
              <li>
                <b>{d["sum3_b"]}</b>
                <span>{d["sum3_s"]}</span>
              </li>
            </ol>
          </div>

          <div class="pulse-glossary" id="pulseGlossary" aria-labelledby="glossaryTitle">
            <h3 id="glossaryTitle" class="pulse-glossary-title">{d["gloss_title"]}</h3>
            <dl class="pulse-gloss-list">
{gloss_html}
            </dl>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ============================ 인물·기관 시선 5 ============================ -->
  <section class="section-sm" aria-labelledby="viewsTitle">
    <div class="wrap">
      <div class="section-head">
        <div>
          <h2 id="viewsTitle">{d["views_h"]}</h2>
          <p>{d["views_p"]}</p>
        </div>
        <span class="badge">{d["views_badge"]}</span>
      </div>

      <div class="pulse-view-grid">
{views_html}
      </div>
    </div>
  </section>

  <!-- ============================ 장기 지표와 교차 확인 ============================ -->
  <section class="section-sm" aria-labelledby="crossTitle">
    <div class="wrap">
      <div class="card pulse-cross">
        <span class="eyebrow">Cross Check</span>
        <h2 id="crossTitle">{d["cross_h"]}</h2>
        <p class="pulse-cross-lead">
          {d["cross_lead"]}
        </p>

        <div class="pulse-cross-grid">
{cross_cards}
        </div>

        <p class="pulse-operator-note">
          {d["operator_note"]}
        </p>
      </div>
    </div>
  </section>

  <!-- ============================ FAQ ============================ -->
  <section class="section-sm" aria-labelledby="faqTitle">
    <div class="wrap">
      <div class="section-head">
        <div>
          <h2 id="faqTitle">{d["faq_h"]}</h2>
        </div>
      </div>
      <div class="faq-block">
{faq_html}
      </div>

      <div class="ad-slot" aria-hidden="true"></div>

      <div class="disclaimer-box">
        <strong>{d["disc_title"]}</strong> — {d["disc"]}
      </div>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="/{code}/">
          <span class="brand-mark" aria-hidden="true">₿</span>
          BT Cycle <span class="brand-sub">BTCYCLE</span>
        </a>
        <p>{d["foot_brand"]}</p>
      </div>
      <div class="footer-col">
        <h4>{d["foot_tools_h"]}</h4>
        <ul>
{foot_tools}
        </ul>
      </div>
      <div class="footer-col">
        <h4>{d["foot_site_h"]}</h4>
        <ul>
{foot_site}
          <li><a href="mailto:contact@bitcyclelab.com">contact@bitcyclelab.com</a></li>
          <li>{join_links}</li>
        </ul>
      </div>
    </div>
    <p class="footer-disclaimer">
      {d["foot_disc"]}
    </p>
    <div class="footer-bottom">
      <span>{d["foot_bottom_l"]}</span>
      <span>{foot_links}</span>
    </div>
  </div>
</footer>

<script src="/assets/js/common.js?v=20261224a" defer></script>
<script src="/assets/js/analytics.js?v=20261217b" defer></script>
<script src="/assets/js/mobile-nav.js?v=20261229a" defer></script>
</body>
</html>
'''
    return html


def main():
    for code in LANGS:
        path = os.path.join(ROOT, code, "pulse.html")
        html = build_page(code)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        print(f"wrote {os.path.relpath(path, ROOT)} ({len(html.encode('utf-8')):,} bytes)")


if __name__ == "__main__":
    main()
