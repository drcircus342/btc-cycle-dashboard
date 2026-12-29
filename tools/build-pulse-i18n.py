#!/usr/bin/env python3
"""시장 펄스(pulse.html) 5개 외국어판 생성기 (en·de·ja·es·zh) — 2026-12-29 갱신.

한국어 pulse.html(기준 2026-12-29 07:30 KST)의 구조·수치·X 원문 URL 5건·
기준 시각·면책 고지를 그대로 옮기고, '오늘의 쉬운 그림 해설'(5만 달러를 다시 내줬다 — 오늘 볼 숫자 세 가지)은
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
    "https://x.com/RyptoCrypto/status/2137647241762680966",
    "https://x.com/glassnode/status/2137591367421546958",
    "https://x.com/PatrickBTCNews/status/2137647754755129652",
    "https://x.com/Munts001/status/2137488539638231284",
    "https://x.com/xwincapital/status/2137658583710048487",
]

# ---------------------------------------------------------------------------
# 언어별 문구
# ---------------------------------------------------------------------------
T = {}

T["en"] = {
 "title": "Why did Bitcoin move today? Market pulse at a glance | BT Cycle",
 "desc": "Today's reasons Bitcoin rose or fell, and investor sentiment — explained in one picture and 3 lines every morning. Optimistic 20% · Neutral 40% · Defensive 40%.",
 "keywords": "bitcoin market pulse, bitcoin sentiment, why did bitcoin move today, X twitter views, bitcoin market temperature, Cuba strike, AI chip export curbs, $50,000, Mt. Gox, mining difficulty, spot ETF net outflow, FOMC minutes, liquidation clusters, fear and greed index",
 "author": "Chiyong Kim | BT Cycle operator",
 "tw_title": "Bitcoin Market Pulse: why Bitcoin moved today | BT Cycle",
 "tw_desc": "Bitcoin's rise and fall reasons and investor sentiment, explained without jargon in one picture and 3 lines every morning.",
 "art_headline": "Why Bitcoin moved today — market pulse from 5 X views (2026-12-29)",
 "art_desc": "A market-sentiment snapshot that splits 5 public X (Twitter) views from Dec 28–29, 2026 into optimistic, neutral and defensive, with today's market temperature, reasons for the move and flow points.",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-29",
 "h1": "Today’s Bitcoin: <span class=\"hl\">why</span> did it move?",
 "lead": "We gathered 5 public market views posted on X (Twitter) on Dec 28–29, 2026 and split them into <strong>optimistic, neutral and defensive</strong>. The sample is small (n=5), so please read it only as a reference for the mood. Unfamiliar terms are explained in one line in the <a class=\"pulse-term\" href=\"#easy-picture\">easy picture guide</a> below.",
 "stamp1": "As of 2026-12-29 07:30 KST",
 "stamp2": "X public posts sample n=5",
 "stamp3": "Not investment advice",
 "gauge_k": "Today’s market temperature",
 "gauge_verdict": "<span class=\"hl\">Neutral · Defensive 40% each</span> — $50K given back, still 'wait for confirmation'",
 "gauge_n": "Sample n=5 · Dec 28–29, 2026",
 "gauge_aria": "Market view thermometer: optimistic 1 post 20%, neutral 2 posts 40%, defensive 2 posts 40% — neutral and defensive tied at 40%",
 "gauge_read": "The <strong>$50,000</strong> reclaimed at Christmas lasted three hours. It touched <strong>$50,352</strong> on Sunday, then slid to <strong>$47,646</strong> overnight on the US strike on Cuba and the US AI-chip export curbs bill, and sits near <strong>$48,640</strong> around 06:00 KST. Optimistic (20%) rests on a cycle analysis — by the post-2015 clock the bear market has run its full course and a 2027 rally is due; Neutral (40%) on Glassnode’s check — <strong>the Christmas bounce was led by spot and perpetual takers and ETF outflows paused, but network activity is at a series low</strong> — and on the daily brief that it fell to <strong>$47,646</strong> and sits near <strong>$48,640</strong>; Defensive (40%) on the weekly outlook — <strong>two shocks, Mt. Gox moving 34,358 BTC, wait for confirmation (WAIT)</strong> — and on the <strong>XWIN index at 35/100 (mild decline)</strong>.",
 "l_opt": "Optimistic",
 "l_neu": "Neutral",
 "l_def": "Defensive",
 "l_opt_n": "1 post",
 "l_neu_n": "2 posts",
 "l_def_n": "2 posts",
 "why_h": "Why it rose and fell today",
 "why_p": "The reasons it rose, the reasons it gave back, and flows — in three cards.",
 "up_badge": "↑ Why it rose",
 "up_k": "Bounce from the $47,646 Cuba-strike low",
 "up_num": "$48,640",
 "up_p": "About 30 minutes after reports of the US strike on Cuba at 2:08 AM ET on Mon Dec 28, Bitcoin fell to <strong>$47,646</strong>, then recovered to near $48,300 and trades around <strong class=\"nowrap\">$48,640</strong> at 06:00 KST. Long liquidations were only about <strong>328 BTC</strong> for the size of the drop, and <a class=\"pulse-term\" href=\"#pulseGlossary\">exchange net outflow</a> on Dec 27 (UTC) was <strong class=\"nowrap\">3,405.5 BTC</strong>, easing selling pressure. The Dec 24 <a class=\"pulse-term\" href=\"#pulseGlossary\">spot ETF</a> print of <strong class=\"nowrap\">+$281.7M</strong> and Glassnode’s note that spot and perpetual takers led the Christmas rebound were support as well.",
 "down_badge": "↓ Why it gave back",
 "down_k": "Cuba strike + AI-chip curbs — $50K broke in three hours",
 "down_num": "$47,646",
 "down_p": "Bitcoin broke above <strong>$50,000</strong> on Sunday (high <strong class=\"nowrap\">$50,352</strong>) but lost the level three hours later, and overnight slid to <strong class=\"nowrap\">$47,646</strong> on news of the US strike on Cuba — <strong class=\"nowrap\">−6%</strong> from the Christmas high of <strong class=\"nowrap\">$50,681</strong>. As President Trump let a bill tightening AI-chip exports to China become law without his signature, with the curbs starting Friday, the Nasdaq fell <strong class=\"nowrap\">−0.8%</strong> and the crypto market lost about <strong class=\"nowrap\">$43B</strong> in a day. Thin holiday books — pre-Christmas spot volume was <strong class=\"nowrap\">18%</strong> below normal — deepened the drop, and the <a class=\"pulse-term\" href=\"#pulseGlossary\">Fear &amp; Greed</a> index is <strong>13 (extreme fear)</strong>. A 10-year Treasury yield of 5.02–5.03%, a dollar index of 106.40 (+0.25%) and November <a class=\"pulse-term\" href=\"#pulseGlossary\">core PCE</a> at +3.4% weighed on risk assets too. Resistance sits at <strong>$48,900–49,140</strong>, then <strong>$50,000–50,350</strong>.",
 "flow_badge": "⇄ Flow point",
 "flow_k": "First annual ETF outflow in 2026 · Mt. Gox 34,358 BTC · FOMC minutes Dec 31",
 "flow_num": "−$7.4B",
 "flow_p": "US <a class=\"pulse-term\" href=\"#pulseGlossary\">spot ETFs</a> are at <strong class=\"nowrap\">−$7.4B</strong> through Dec 24 in 2026, all but confirming the first annual net outflow (2024 +$35.2B, 2025 +$21.3B). The last print was <strong class=\"nowrap\">+$281.7M</strong> on Dec 24 (IBIT +$135.7M, FBTC +$140.8M); the last five confirmed sessions total just <strong class=\"nowrap\">+$20.2M</strong>, and the Dec 28 (Mon) figure was not yet out at the cutoff. Strategy, the biggest corporate buyer, bought zero BTC on Dec 21–27 and spent <strong class=\"nowrap\">$242.6M</strong> buying back its own preferred stock (holds 855,000 BTC). Mt. Gox wallets moved <strong class=\"nowrap\">34,358 BTC</strong> (about $1.66B) after six months; no exchange deposits are confirmed yet. Total futures <a class=\"pulse-term\" href=\"#pulseGlossary\">open interest</a> is about <strong class=\"nowrap\">720k BTC</strong>, <strong class=\"nowrap\">−2.8%</strong> in 24h (790k on Christmas). The biggest <a class=\"pulse-term\" href=\"#pulseGlossary\">liquidation clusters</a> are balanced: longs below at <strong>$47.5K–47.75K</strong> ($2.53B est.) against shorts above at <strong>$49K–49.25K</strong> ($2.02B est.). Next gates: <strong>FOMC minutes at 04:00 KST on Dec 31</strong> and the AI-chip export curbs starting Friday.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Today’s easy picture guide",
 "easy_p": "Put the hard numbers down for a moment and look first at <strong>one picture + plain words</strong>.",
 "easy_badge": "Picture as of 2026-12-29 07:30 KST",
 "infog": {
  "kicker": "Bitcoin in plain words",
  "title": "Gave back $50,000 — three numbers to watch today",
  "sub": "Bitcoin handed back the $50,000 it reclaimed at Christmas — here is where it stands in three simple numbers.",
  "b1_h": "1. Price: $50,352 → $47,646 → about $48,640 now",
  "b1_note": "Around 06:00 KST it trades near $48,640 (−3.1% vs Sunday) after a Sunday high of $50,352 and an overnight low of $47,646.",
  "lad_high_e": "↑ Ceiling (Sunday high)",
  "lad_high_v": "$50,352",
  "lad_now_e": "● Now (06:00 KST)",
  "lad_now_v": "about $48,640",
  "lad_low_e": "↓ Floor (Cuba-strike low)",
  "lad_low_v": "$47,646",
  "b1_aria": "Ceiling $50,352 · now about $48,640 · floor $47,646",
  "b1_key": "Key point: reclaim $48,900–49,140 and $50,000–50,350 comes into view; lose $48,000–48,150 and $47,350–47,650, then $47,500, open up.",
  "b2_h": "2. Flows: long liquidations below are thicker than shorts above",
  "b2_note": "Biggest liquidation clusters: longs below at $47.5K–47.75K ($2.53B est.) vs shorts above at $49K–49.25K ($2.02B est.). Exchange net outflow on Dec 27 (UTC) was 3,405.5 BTC.",
  "m_have": "Shorts above $2.02B",
  "m_gap": "Longs below $2.53B",
  "m_have_w": "44.4%",
  "m_gap_w": "55.6%",
  "m_aria": "Liquidation clusters: $2.02B in shorts above and $2.53B in longs below — longs slightly larger",
  "cap_left": "↑ Short liquidations (above $49K–49.25K)",
  "cap_right": "↓ Long liquidations (below $47.5K–47.75K)",
  "b3_h": "3. Events: Strategy pauses buying, Mt. Gox moves 34,358 BTC",
  "b3_note": "Strategy bought 0 BTC on Dec 21–27 and spent $242.6M repurchasing preferred stock (holds 855,000 BTC). Mt. Gox moved 34,358 BTC after six months; no exchange deposits yet.",
  "d_plus_e": "Dec 24 one-day ETF (IBIT +$135.7M · FBTC +$140.8M)",
  "d_plus_v": "+$281.7M",
  "d_minus_e": "2026 cumulative ETF net flow (Farside)",
  "d_minus_v": "−$7.4B",
  "d_aria": "Dec 24 one-day ETF +$281.7M · 2026 cumulative −$7.4B",
  "b4_h": "So here's how to read it now",
  "c1_t": "Up: $48,900–49,140 → $50,000–50,350",
  "c1_d": "Reclaim the Sunday high of $50,352 and close above $50,400, and $52,000–55,500 opens up.",
  "c2_t": "Down: $48,000–48,150 → $47,500 → $46,441",
  "c2_d": "Below $47,500, the path is $46,441 → $44,425. A thick buyer shelf of about 1.08M BTC sits at $46.7K–48.0K.",
  "c3_t": "Next: FOMC minutes 04:00 KST Dec 31 · AI-chip curbs start Friday",
  "c3_d": "Watch the 100-month average near $50,100 at Thursday's year-end close; the Dec 28 ETF print and the minutes’ tone are the first tests.",
  "foot": "Plain-language infographic · Not investment advice · As of 2026-12-29 07:30 KST"
 },
 "figcap": "Figure 1. The day Bitcoin gave back $50K — about <strong>$48,640</strong> now, Sunday high <strong>$50,352</strong> · low <strong>$47,646</strong> · liquidation clusters <strong>$2.02B vs $2.53B</strong> · 2026 ETFs <strong>−$7.4B</strong>. Figures as of 2026-12-29 07:30 KST.",
 "sum_k": "3-second summary",
 "sum1_b": "Christmas $50,352 → $47,646 on the Cuba strike → about $48,640 now.",
 "sum1_s": "Reclaim $48,900–49,140 and $50,000–50,350 comes into view; lose $48,000–48,150 and $47,350–47,650, then $47,500, open up.",
 "sum2_b": "Liquidation clusters: longs below $2.53B vs shorts above $2.02B — the downside is thicker.",
 "sum2_s": "Futures open interest 720k BTC (−2.8%), exchange net outflow 3,405.5 BTC, spot taker delta −3,558.8 BTC.",
 "sum3_b": "Strategy pauses buying, Mt. Gox moves 34,358 BTC, 2026 ETFs −$7.4B.",
 "sum3_s": "Fear &amp; Greed 13 (extreme fear), mining difficulty −5.94% (2026 −14.6%, first annual decline), FOMC minutes 04:00 KST Dec 31.",
 "gloss_title": "Hard terms, one line each",
 "gloss": [
  [
   "Exchange net outflow",
   "When more coins leave exchanges than enter. Read as a sign that the supply for sale is shrinking"
  ],
  [
   "Short-term holder (STH)",
   "People who bought recently. They tend to sell fast when in a loss and sell into rallies"
  ],
  [
   "Open interest (futures & options)",
   "The total of futures and options contracts not yet closed. Bigger means larger price swings"
  ],
  [
   "Realized price",
   "The average purchase price of all Bitcoin. Above it most holders are in profit, below it in loss"
  ],
  [
   "Realized cap",
   "The whole market valued at the price each coin last moved — when it shrinks, the ‘cost’ sitting in the market shrinks too"
  ],
  [
   "Active addresses",
   "The number of Bitcoin wallets that transacted in a day. Low means real use is fading"
  ],
  [
   "Liquidation cluster",
   "Where leveraged traders get forced to sell or buy back. Price tends to be pulled toward it"
  ],
  [
   "Spot ETF",
   "A Bitcoin product you buy in a brokerage account. Net inflow = money coming in, net outflow = money leaving"
  ],
  [
   "Fear &amp; Greed (13)",
   "A 0–100 gauge of market mood. 13 is ‘extreme fear’ — very scared"
  ],
  [
   "Mining difficulty",
   "How hard it is to mine Bitcoin. When it falls, miners’ margins improve"
  ],
  [
   "Core PCE",
   "US inflation excluding food and energy. It shows underlying price pressure"
  ],
  [
   "FOMC minutes",
   "The record of the US central bank’s rate meeting. A clue to where rates are headed"
  ]
 ],
 "views_h": "5 views from people and institutions",
 "views_p": "Key points from public X posts of Dec 28–29, 2026 — open <strong>View original on X</strong> on each card to check directly.",
 "views_badge": "n=5 sample",
 "plain": "In plain words",
 "src": "View original on X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistic · Cycle theory",
   "date": "2026-12-29",
   "handle": "@RyptoCrypto",
   "role": "",
   "summary": "Across cycles since 2015, bottoms came roughly 510–540 days before the halving and tops 525–546 days after it. After the April 2024 halving the peak arrived on day 534; a bull run lasted about 1,060 days from low to peak and a bear about a year. On that clock, this bear has run its full course. What froze the turn, in this view, was the quantum-computing scare — the last shakeout. The author adds a caveat: cycles are a handful of cases, not a law, and this bottom is not confirmed yet.",
   "plain": "By the old cycle ‘timetable’, the bottom is due and 2027 should be up. But that is history repeating, not a guarantee."
  },
  {
   "cls": "neu",
   "tag": "Neutral · On-chain brief",
   "date": "2026-12-29",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnode’s BTC Market Pulse summary (Dec 28): Bitcoin touched <strong>$50,000</strong> at Christmas and trades near <strong>$48,000</strong> on Monday. The rebound was led by aggressive spot and perpetual buyers (takers), and spot ETF outflows paused. But network activity is at the lowest level of the series and capital keeps leaving.",
   "plain": "Price rose at Christmas, but actual usage and money are fading — a check that says we still need to see whether the bounce is real."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Daily brief",
   "date": "2026-12-29",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "Sunday’s $50,000 breakout lasted three hours: it touched $50,352, lost the level in the afternoon and was back near $48,300 by midnight. Overnight, about 30 minutes after reports of the US strike on Cuba, it fell to $47,646 — 6% below the Christmas high of $50,681. As Trump let the AI-chip export curbs bill become law without his signature, with curbs starting Friday, the Nasdaq fell 0.8% and crypto lost about $43B in a day. Holiday books were thin — pre-Christmas spot volume was 18% below normal. It now trades near $48,640 (−3.1% vs Sunday) and Fear &amp; Greed is 13 (extreme fear). Strategy bought zero BTC last week and spent $242.6M buying back preferred stock (holds 855,000 BTC). Futures open interest is about 720k BTC, −2.8% in 24h (790k on Christmas); liquidation clusters sit at $48,140 for longs below and $48,964 and $49,138 for shorts above. Resistance $48,900–49,140 then $50,000–50,350; support $48,000–48,150 then $47,350–47,650; watch the 100-month average near $50,100 at Thursday’s year-end close.",
   "plain": "The Christmas bounce ended in three hours, and two shocks — the Cuba strike and chip curbs — took it to about $48,600. Even the biggest corporate buyer sat out last week."
  },
  {
   "cls": "def",
   "tag": "Defensive · Weekly outlook",
   "date": "2026-12-28",
   "handle": "@Munts001",
   "role": "",
   "summary": "The Dec 28 weekly outlook: Bitcoin failed to hold $50,000 twice and trades at $48,337. (1) The Cuba strike took it to $47,646 (about 328 BTC of long liquidations) before a bounce; (2) Mt. Gox wallets moved 34,358 BTC (about $1.66B), 24,052 BTC split into four ~6,000 BTC wallets, with no exchange deposits yet so no sale is confirmed. On Glassnode data, price sits just below the average holder cost of $49,525; long-term holder support is $46,441 and a thick buyer shelf sits at $46.7K–48.0K (about 1.08M BTC). Recent buyers’ cost is $57,119 — underwater — and they sell rallies. Liquidation clusters are nearly balanced: the biggest long trap at $47.5K–47.75K ($2.53B est.) and the biggest short trap at $49K–49.25K ($2.02B est.). Fear &amp; Greed is 13. Expect chopping between $47,500 and $49,700 ahead of Wednesday’s FOMC minutes (2:00 PM ET). Lose $47,500 → $46,441 → $44,425; a daily close above $50,400 with ETF inflows → $52,000–55,500. Verdict: WAIT for confirmation.",
   "plain": "Rather than guess direction, wait in the $47,500–$49,700 range until it confirms — a cautious view."
  },
  {
   "cls": "def",
   "tag": "Defensive · Institutional index",
   "date": "2026-12-29",
   "handle": "@xwincapital",
   "role": "",
   "summary": "The XWIN Capital Index (Dec 29, 04:00 KST basis, provisional) is 35/100 — the ‘mild decline’ band (20–39). The Dec 27 (UTC) exchange net outflow of 3,405.5 BTC is support, but spot orders over the last 24h lean to selling (spot taker delta −3,558.8 BTC). Realized cap fell −6.6% over 30 days (the biggest drop since 2020) and active addresses are 580,600 (−10.4%, the lowest in the series since 2020): network use and capital value are both shrinking. Fear &amp; Greed is 13 (previous 16); total futures open interest fell to $35.25B (−2.21%), with spot selling and position cuts side by side. ETFs printed +$281.7M on Dec 24 (IBIT +$135.7M, FBTC +$140.8M) but the last five confirmed sessions total only +$20.2M, and Dec 28 was not yet out at the cutoff. Strategy made no purchase on Dec 21–27 and spent about $243M on preferred buybacks. The 10-year yield at 5.02–5.03% and the dollar index at 106.40 (+0.25%) add pressure. One improvement: supply in profit rose from 42.4% to 51.0%.",
   "plain": "A cautious 35-point grade: price bounced, but spot buying is weak and network use is shrinking, so it is too early to relax."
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
   "We sampled the 5 public posts about market direction on X (Twitter) from Dec 28–29, 2026, and classified them as optimistic 1 (20%), neutral·watching 2 (40%), cautious·defensive 2 (40%). With only 5 posts (n=5), there is no statistical representativeness; it is a reference indicator for reading the market mood."
  ],
  [
   "Why did Bitcoin rise or fall today?",
   "The $50,000 reclaimed at Christmas broke in three hours, and overnight the US strike on Cuba (a $47,646 low, −6% from the $50,681 Christmas high) collided with the US AI-chip export curbs bill (Nasdaq −0.8%, crypto market cap down about $43B in a day). The bounce came from the $47,646 low: long liquidations were only about 328 BTC, exchange net outflow on Dec 27 (UTC) was 3,405.5 BTC, and the Dec 24 spot ETF print was +$281.7M. Fear &amp; Greed is 13 (extreme fear), 2026 ETFs are −$7.4B cumulatively, resistance is $48,900–49,140 and $50,000–50,350, and support is $48,000–48,150 and $47,350–47,650."
  ],
  [
   "Can I decide to trade based on the market pulse alone?",
   "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — bottom similarity (bottom.html), overheat score (peak.html) and halving position (halving.html). This page is not investment advice."
  ],
  [
   "Where can I check the original figures and statements?",
   "The ‘View original on X’ button on each view card takes you straight to the post. Figures are as shown in posts public as of 2026-12-29 07:30 KST; prices and flow data may change afterwards."
  ]
 ],
 "faq3_html": "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — <a href=\"/en/bottom.html\">bottom similarity</a>, <a href=\"/en/peak.html\">overheat score</a> and <a href=\"/en/halving.html\">halving position</a>. This page is not investment advice.",
 "disc_title": "Investor notice · Sources",
 "disc": "This page is information summarising 5 posts publicly available on X (Twitter) on Dec 28–29, 2026 and is not investment advice nor a recommendation to buy or sell. A sample of n=5 has no statistical representativeness. Open the <strong>View original on X</strong> link on each view card to check the original text and context. Quoted figures are as shown in the original posts and may change afterwards. Crypto assets are high-risk and you can lose your entire principal. <a href=\"/en/about.html#disclaimer\">Full disclaimer</a>",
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
 "foot_bottom_l": "Market pulse sources: 5 public X posts of Dec 28–29, 2026 (original link on each card) · sample n=5",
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
 "keywords": "bitcoin marktpuls, bitcoin stimmung, warum bewegte sich bitcoin heute, X twitter stimmen, krypto markttemperatur, Kuba Angriff, KI-Chip Exportbeschränkungen, $50,000, Mt. Gox, Mining-Schwierigkeit, Spot-ETF Nettoabfluss, FOMC-Protokoll, Liquidationscluster, fear and greed index",
 "author": "Chiyong Kim | Betreiber von BT Cycle",
 "tw_title": "Bitcoin-Marktpuls: Warum Bitcoin heute bewegte | BT Cycle",
 "tw_desc": "Gründe für Bitcoins Anstieg und Rückfall und die Anlegerstimmung, ohne Fachjargon in einem Bild und 3 Zeilen erklärt.",
 "art_headline": "Warum sich Bitcoin heute bewegte — Marktpuls aus 5 X-Stimmen (2026-12-29)",
 "art_desc": "Momentaufnahme der Marktstimmung: 5 öffentliche X(Twitter)-Stimmen vom 28.–29.12.2026, geteilt in optimistisch, neutral und defensiv, mit heutiger Markttemperatur, Beweggründen und Flusspunkten.",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-29",
 "h1": "Bitcoin heute: <span class=\"hl\">Warum</span> bewegte er sich?",
 "lead": "Wir haben 5 öffentliche Marktstimmen gesammelt, die am 28.–29.12.2026 auf X (Twitter) gepostet wurden, und in <strong>optimistisch, neutral und defensiv</strong> geteilt. Die Stichprobe ist klein (n=5) — bitte nur als Stimmungsindikator lesen. Unbekannte Begriffe werden unten im <a class=\"pulse-term\" href=\"#easy-picture\">Bildratgeber</a> in einer Zeile erklärt.",
 "stamp1": "Stand 2026-12-29 07:30 KST",
 "stamp2": "Öffentliche X-Posts, Stichprobe n=5",
 "stamp3": "Keine Anlageberatung",
 "gauge_k": "Heutige Markttemperatur",
 "gauge_verdict": "<span class=\"hl\">Neutral · Defensiv je 40%</span> — $50K abgegeben, weiter „Bestätigung abwarten“",
 "gauge_n": "Stichprobe n=5 · 28.–29.12.2026",
 "gauge_aria": "Stimmungs-Thermometer: optimistisch 1 Post 20%, neutral 2 Posts 40%, defensiv 2 Posts 40% — neutral und defensiv gleichauf bei 40%",
 "gauge_read": "Die zum Weihnachtsfest zurückeroberten <strong>$50,000</strong> hielten nur drei Stunden. Sonntags ging es bis <strong>$50,352</strong>, dann über Nacht auf <strong>$47,646</strong> — wegen des US-Angriffs auf Kuba und des US-Gesetzes zu KI-Chip-Exportbeschränkungen; gegen 06:00 KST steht Bitcoin bei rund <strong>$48,640</strong>. Optimistisch (20%) stützt sich auf eine Zyklus-Analyse — nach der Uhr seit 2015 hat der Bärenmarkt seine Dauer erfüllt und 2027 steht eine Rally an; Neutral (40%) auf Glassnodes Check — <strong>die Weihnachtserholung wurde von Spot- und Perpetual-Takern getragen, ETF-Abflüsse pausierten, doch die Netzwerkaktivität liegt auf Serientief</strong> — und auf das Tages-Briefing mit <strong>$47,646</strong> und <strong>$48,640</strong>; Defensiv (40%) auf den Wochenausblick — <strong>zwei Schocks, Mt. Gox bewegt 34,358 BTC, warten auf Bestätigung (WAIT)</strong> — und auf den <strong>XWIN-Index 35/100 (milder Rückgang)</strong>.",
 "l_opt": "Optimistisch",
 "l_neu": "Neutral",
 "l_def": "Defensiv",
 "l_opt_n": "1 Post",
 "l_neu_n": "2 Posts",
 "l_def_n": "2 Posts",
 "why_h": "Warum stieg und fiel es heute",
 "why_p": "Gründe für den Anstieg · Gründe für den Rückzug · Kapitalfluss — in drei Karten.",
 "up_badge": "↑ Grund für den Anstieg",
 "up_k": "Erholung vom Kuba-Tief bei $47,646",
 "up_num": "$48,640",
 "up_p": "Etwa 30 Minuten nach Meldungen über den US-Angriff auf Kuba um 2:08 AM ET am Mo, 28.12., fiel Bitcoin auf <strong>$47,646</strong>, erholte sich auf rund $48,300 und steht gegen 06:00 KST bei etwa <strong class=\"nowrap\">$48,640</strong>. Long-Liquidationen waren mit rund <strong>328 BTC</strong> für die Fallhöhe gering, und der <a class=\"pulse-term\" href=\"#pulseGlossary\">Börsen-Nettoabfluss</a> am 27.12. (UTC) betrug <strong class=\"nowrap\">3,405.5 BTC</strong> — der Verkaufsdruck ließ nach. Auch der <a class=\"pulse-term\" href=\"#pulseGlossary\">Spot-ETF</a>-Wert vom 24.12. von <strong class=\"nowrap\">+$281.7M</strong> und Glassnodes Hinweis, dass Spot- und Perpetual-Taker die Weihnachtserholung trugen, stützten.",
 "down_badge": "↓ Grund für den Rückzug",
 "down_k": "Kuba-Angriff + KI-Chip-Regeln — $50K nach drei Stunden weg",
 "down_num": "$47,646",
 "down_p": "Bitcoin durchbrach am Sonntag <strong>$50,000</strong> (Hoch <strong class=\"nowrap\">$50,352</strong>), verlor das Niveau drei Stunden später und fiel über Nacht mit der Meldung vom US-Angriff auf Kuba auf <strong class=\"nowrap\">$47,646</strong> — <strong class=\"nowrap\">−6%</strong> unter dem Weihnachtshoch von <strong class=\"nowrap\">$50,681</strong>. Weil Präsident Trump ein Gesetz zu schärferen KI-Chip-Exporten nach China ohne Unterschrift in Kraft treten lässt (Start Freitag), fiel die Nasdaq um <strong class=\"nowrap\">−0.8%</strong> und der Krypto-Markt verlor an einem Tag rund <strong class=\"nowrap\">$43B</strong>. Dünne Feiertagsbücher — das Spot-Volumen vor Weihnachten lag <strong class=\"nowrap\">18%</strong> unter normal — verstärkten den Fall; der <a class=\"pulse-term\" href=\"#pulseGlossary\">Fear &amp; Greed</a>-Index steht bei <strong>13 (extreme Angst)</strong>. Auch 10-Jahres-Rendite 5.02–5.03%, Dollar-Index 106.40 (+0.25%) und November-<a class=\"pulse-term\" href=\"#pulseGlossary\">Kern-PCE</a> +3.4% belasteten Risikoanlagen. Widerstand: <strong>$48,900–49,140</strong>, darüber <strong>$50,000–50,350</strong>.",
 "flow_badge": "⇄ Kapitalfluss",
 "flow_k": "Erster ETF-Jahresabfluss 2026 · Mt. Gox 34,358 BTC · FOMC-Protokoll 31.12.",
 "flow_num": "−$7.4B",
 "flow_p": "US-<a class=\"pulse-term\" href=\"#pulseGlossary\">Spot-ETFs</a> stehen 2026 bis 24.12. bei <strong class=\"nowrap\">−$7.4B</strong> — der erste Jahresabfluss ist so gut wie sicher (2024 +$35.2B, 2025 +$21.3B). Der letzte Wert war <strong class=\"nowrap\">+$281.7M</strong> am 24.12. (IBIT +$135.7M, FBTC +$140.8M); die letzten fünf bestätigten Handelstage summierten sich nur auf <strong class=\"nowrap\">+$20.2M</strong>, der Wert für Mo, 28.12., lag zum Stand noch nicht vor. Strategy, der größte Firmenkäufer, kaufte am 21.–27.12. null BTC und gab <strong class=\"nowrap\">$242.6M</strong> für den Rückkauf eigener Vorzugsaktien aus (Bestand 855,000 BTC). Mt.-Gox-Wallets bewegten nach sechs Monaten <strong class=\"nowrap\">34,358 BTC</strong> (rund $1.66B); Börseneinzahlungen sind noch nicht bestätigt. Das gesamte Futures-<a class=\"pulse-term\" href=\"#pulseGlossary\">Open Interest</a> liegt bei rund <strong class=\"nowrap\">720k BTC</strong>, <strong class=\"nowrap\">−2.8%</strong> in 24h (790k an Weihnachten). Die größten <a class=\"pulse-term\" href=\"#pulseGlossary\">Liquidationscluster</a> sind ausgeglichen: Longs darunter bei <strong>$47.5K–47.75K</strong> ($2.53B geschätzt) gegen Shorts darüber bei <strong>$49K–49.25K</strong> ($2.02B geschätzt). Nächste Hürden: <strong>FOMC-Protokoll am 31.12. um 04:00 KST</strong> und die KI-Chip-Regeln ab Freitag.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Heutige Bild-Erklärung — ganz einfach",
 "easy_p": "Die schwierigen Zahlen kurz beiseitelegen und zuerst <strong>ein Bild + einfache Worte</strong> ansehen.",
 "easy_badge": "Bildstand 2026-12-29 07:30 KST",
 "infog": {
  "kicker": "Bitcoin einfach erklärt",
  "title": "Die $50,000 wieder abgegeben — drei Zahlen für heute",
  "sub": "Bitcoin hat die Weihnachts-$50,000 wieder hergegeben — hier die Lage in drei einfachen Zahlen.",
  "b1_h": "1. Kurs: $50,352 → $47,646 → jetzt rund $48,640",
  "b1_note": "Gegen 06:00 KST rund $48,640 (−3.1% ggü. Sonntag) nach Sonntagshoch $50,352 und Nachttief $47,646.",
  "lad_high_e": "↑ Decke (Sonntagshoch)",
  "lad_high_v": "$50,352",
  "lad_now_e": "● Jetzt (06:00 KST)",
  "lad_now_v": "rund $48,640",
  "lad_low_e": "↓ Boden (Kuba-Angriff-Tief)",
  "lad_low_v": "$47,646",
  "b1_aria": "Decke $50,352 · jetzt rund $48,640 · Boden $47,646",
  "b1_key": "Kernpunkt: $48,900–49,140 zurückerobern → $50,000–50,350 rückt ins Bild; $48,000–48,150 verlieren → $47,350–47,650, dann $47,500 öffnen sich.",
  "b2_h": "2. Flüsse: Long-Liquidationen unten dicker als Shorts oben",
  "b2_note": "Größte Liquidationscluster: Longs unten bei $47.5K–47.75K ($2.53B geschätzt) vs. Shorts oben bei $49K–49.25K ($2.02B geschätzt). Börsen-Nettoabfluss am 27.12. (UTC): 3,405.5 BTC.",
  "m_have": "Shorts oben $2.02B",
  "m_gap": "Longs unten $2.53B",
  "m_have_w": "44.4%",
  "m_gap_w": "55.6%",
  "m_aria": "Liquidationscluster: $2.02B Shorts oben, $2.53B Longs unten — Longs etwas größer",
  "cap_left": "↑ Short-Liquidationen (über $49K–49.25K)",
  "cap_right": "↓ Long-Liquidationen (unter $47.5K–47.75K)",
  "b3_h": "3. Ereignisse: Strategy pausiert, Mt. Gox bewegt 34,358 BTC",
  "b3_note": "Strategy kaufte am 21.–27.12. 0 BTC und gab $242.6M für Vorzugsaktien-Rückkäufe aus (Bestand 855,000 BTC). Mt. Gox bewegte 34,358 BTC nach sechs Monaten; keine Börseneinzahlung.",
  "d_plus_e": "ETF am 24.12., ein Tag (IBIT +$135.7M · FBTC +$140.8M)",
  "d_plus_v": "+$281.7M",
  "d_minus_e": "Kumulierter ETF-Nettoabfluss 2026 (Farside)",
  "d_minus_v": "−$7.4B",
  "d_aria": "ETF am 24.12. +$281.7M · 2026 kumuliert −$7.4B",
  "b4_h": "So lässt es sich jetzt lesen",
  "c1_t": "Oben: $48,900–49,140 → $50,000–50,350",
  "c1_d": "Sonntagshoch $50,352 zurückerobern und über $50,400 schließen → $52,000–55,500 öffnet sich.",
  "c2_t": "Unten: $48,000–48,150 → $47,500 → $46,441",
  "c2_d": "Unter $47,500 geht es $46,441 → $44,425. Bei $46.7K–48.0K liegt eine Kaufwand von rund 1.08M BTC.",
  "c3_t": "Nächstes: FOMC-Protokoll 31.12. 04:00 KST · KI-Chip-Regeln ab Freitag",
  "c3_d": "Beim Jahresschluss am Donnerstag zählt der 100-Monats-Schnitt nahe $50,100; ETF-Wert vom 28.12. und Ton des Protokolls sind die ersten Tests.",
  "foot": "Bildratgeber · Keine Anlageberatung · Stand 2026-12-29 07:30 KST"
 },
 "figcap": "Abbildung 1. Der Tag, an dem Bitcoin die $50K abgab — jetzt rund <strong>$48,640</strong>, Sonntagshoch <strong>$50,352</strong> · Tief <strong>$47,646</strong> · Liquidationscluster <strong>$2.02B vs $2.53B</strong> · 2026 ETFs <strong>−$7.4B</strong>. Stand 2026-12-29 07:30 KST.",
 "sum_k": "3-Sekunden-Zusammenfassung",
 "sum1_b": "Weihnachten $50,352 → $47,646 nach dem Kuba-Angriff → jetzt rund $48,640.",
 "sum1_s": "$48,900–49,140 zurückerobern → $50,000–50,350; $48,000–48,150 verlieren → $47,350–47,650 → $47,500 öffnen sich.",
 "sum2_b": "Liquidationscluster: Longs unten $2.53B vs. Shorts oben $2.02B — unten dicker.",
 "sum2_s": "Futures-Open-Interest 720k BTC (−2.8%), Börsen-Nettoabfluss 3,405.5 BTC, Spot-Taker-Delta −3,558.8 BTC.",
 "sum3_b": "Strategy pausiert, Mt. Gox bewegt 34,358 BTC, 2026 ETFs −$7.4B.",
 "sum3_s": "Fear &amp; Greed 13 (extreme Angst), Mining-Schwierigkeit −5.94% (2026 −14.6%, erster Jahresrückgang), FOMC-Protokoll 31.12. 04:00 KST.",
 "gloss_title": "Schwierige Begriffe, in einer Zeile einfach",
 "gloss": [
  [
   "Börsen-Nettoabfluss",
   "Wenn mehr Coins von Börsen abgehen als hinkommen. Gilt als Zeichen, dass das Angebot zum Verkauf schrumpft"
  ],
  [
   "Kurzfrist-Halter (STH)",
   "Wer kürzlich gekauft hat. Verkauft bei Verlust schnell und in Erholungen"
  ],
  [
   "Open Interest (Futures & Optionen)",
   "Summe aller noch offenen Futures- und Optionskontrakte. Mehr davon heißt stärkere Kursschwankungen"
  ],
  [
   "Realisierter Preis",
   "Der durchschnittliche Kaufpreis aller Bitcoin. Darüber sind die meisten im Gewinn, darunter im Verlust"
  ],
  [
   "Realisierte Marktkapitalisierung",
   "Der gesamte Markt bewertet zum Preis, zu dem jeder Coin zuletzt bewegt wurde — schrumpft sie, sinken die ‘Kosten’ im Markt"
  ],
  [
   "Aktive Adressen",
   "Zahl der Bitcoin-Wallets mit Transaktion an einem Tag. Wenige bedeuten nachlassende echte Nutzung"
  ],
  [
   "Liquidationscluster",
   "Kurszonen, in denen gehebelte Trader zwangsweise verkaufen oder zurückkaufen müssen. Der Kurs wird dorthin gezogen"
  ],
  [
   "Spot-ETF",
   "Ein Bitcoin-Produkt über das Wertpapierkonto. Nettozufluss = Geld kommt, Nettoabfluss = Geld geht"
  ],
  [
   "Fear &amp; Greed (13)",
   "0–100 für die Marktstimmung. 13 ist ‘extreme Angst’ — große Furcht"
  ],
  [
   "Mining-Schwierigkeit",
   "Wie schwer Bitcoin zu schürfen ist. Fällt sie, verbessern sich die Margen der Miner"
  ],
  [
   "Kern-PCE",
   "US-Inflation ohne Energie und Lebensmittel. Zeigt den zugrunde liegenden Preisdruck"
  ],
  [
   "FOMC-Protokoll",
   "Niederschrift der Zinssitzung der US-Notenbank. Ein Hinweis auf die Richtung der Zinsen"
  ]
 ],
 "views_h": "5 Stimmen von Personen und Institutionen",
 "views_p": "Kernpunkte öffentlicher X-Posts vom 28.–29.12.2026 — öffnen Sie <strong>Original auf X ansehen</strong> auf jeder Karte, um direkt nachzulesen.",
 "views_badge": "n=5 Stichprobe",
 "plain": "Einfach gesagt",
 "src": "Original auf X ansehen ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistisch · Zyklustheorie",
   "date": "2026-12-29",
   "handle": "@RyptoCrypto",
   "role": "",
   "summary": "Über die Zyklen seit 2015 lagen Tiefs rund 510–540 Tage vor dem Halving, Hochs 525–546 Tage danach. Nach dem Halving im April 2024 kam der Höchststand an Tag 534; ein Bullenmarkt dauerte vom Tief bis zum Hoch rund 1,060 Tage, ein Bärenmarkt etwa ein Jahr. Nach dieser Uhr hat der aktuelle Bärenmarkt seine Dauer erfüllt. Dass es noch nicht losgeht, erklärt der Autor mit der Angst vor Quantencomputern, die den Umschwung einfror — der letzte Shakeout. Einschränkung: Zyklen sind wenige Fälle, kein Gesetz, und dieses Tief ist noch nicht bestätigt.",
   "plain": "Nach dem alten Zyklus-‘Fahrplan’ ist der Boden fällig und 2027 dürfte es aufwärts gehen. Aber das ist Geschichtswiederholung, keine Garantie."
  },
  {
   "cls": "neu",
   "tag": "Neutral · On-Chain-Briefing",
   "date": "2026-12-29",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnodes BTC-Market-Pulse-Zusammenfassung (28.12.): Bitcoin berührte an Weihnachten <strong>$50,000</strong> und handelt am Montag nahe <strong>$48,000</strong>. Getragen wurde die Erholung von aggressiven Spot- und Perpetual-Käufern (Taker), und die Spot-ETF-Abflüsse pausierten. Doch die Netzwerkaktivität liegt auf dem Tief der Serie und Kapital fließt weiter ab.",
   "plain": "Der Kurs stieg an Weihnachten, doch echte Nutzung und Geld schrumpfen — also erst prüfen, ob die Erholung echt ist."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Tages-Briefing",
   "date": "2026-12-29",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "Der $50,000-Ausbruch am Sonntag hielt nur drei Stunden: Hoch $50,352, am Nachmittag das Niveau verloren, gegen Mitternacht zurück bei rund $48,300. Über Nacht, rund 30 Minuten nach Berichten über den US-Angriff auf Kuba, fiel Bitcoin auf $47,646 — 6% unter dem Weihnachtshoch von $50,681. Weil Trump das Gesetz zu KI-Chip-Exportbeschränkungen ohne Unterschrift in Kraft treten lässt (ab Freitag), fiel die Nasdaq um 0.8% und Krypto verlor an einem Tag rund $43B. Dünne Feiertagsbücher — Spot-Volumen vor Weihnachten 18% unter normal. Jetzt rund $48,640 (−3.1% ggü. Sonntag), Fear &amp; Greed 13 (extreme Angst). Strategy kaufte letzte Woche null BTC und gab $242.6M für Vorzugsaktien-Rückkäufe aus (Bestand 855,000 BTC). Futures-Open-Interest rund 720k BTC, −2.8% in 24h (790k an Weihnachten); Liquidationscluster: Longs unten bei $48,140, Shorts oben bei $48,964 und $49,138. Widerstand $48,900–49,140 dann $50,000–50,350; Unterstützung $48,000–48,150 dann $47,350–47,650; beim Jahresschluss am Donnerstag zählt der 100-Monats-Schnitt nahe $50,100.",
   "plain": "Die Weihnachtserholung endete nach drei Stunden, und zwei Schocks — Kuba-Angriff und Chip-Regeln — drückten auf rund $48,600. Auch der größte Firmenkäufer machte letzte Woche Pause."
  },
  {
   "cls": "def",
   "tag": "Defensiv · Wochenausblick",
   "date": "2026-12-28",
   "handle": "@Munts001",
   "role": "",
   "summary": "Wochenausblick vom 28.12.: Bitcoin hat $50,000 zweimal nicht gehalten und handelt bei $48,337. (1) Der Kuba-Angriff drückte auf $47,646 (rund 328 BTC Long-Liquidationen), dann Erholung; (2) Mt.-Gox-Wallets bewegten 34,358 BTC (rund $1.66B), 24,052 BTC auf vier Wallets mit je rund 6,000 BTC verteilt, keine Börseneinzahlung bestätigt — kein Verkauf belegt. Laut Glassnode liegt der Kurs knapp unter dem durchschnittlichen Einstand der Halter ($49,525); Unterstützung der Langfrist-Halter $46,441, eine dicke Kaufwand bei $46.7K–48.0K (rund 1.08M BTC). Der Einstand jüngerer Käufer ist $57,119 — im Verlust, sie verkaufen in Erholungen. Liquidationscluster fast ausgeglichen: größte Long-Falle $47.5K–47.75K ($2.53B geschätzt), größte Short-Falle $49K–49.25K ($2.02B geschätzt). Fear &amp; Greed 13. Bis zum FOMC-Protokoll am Mittwoch (2:00 PM ET) Seitwärts zwischen $47,500 und $49,700 erwartet. Unter $47,500 → $46,441 → $44,425; Tagesschluss über $50,400 mit ETF-Zuflüssen → $52,000–55,500. Fazit: WAIT auf Bestätigung.",
   "plain": "Statt die Richtung zu raten, im Bereich $47,500–$49,700 warten, bis es bestätigt ist — eine vorsichtige Sicht."
  },
  {
   "cls": "def",
   "tag": "Defensiv · Institutsindex",
   "date": "2026-12-29",
   "handle": "@xwincapital",
   "role": "",
   "summary": "Der XWIN Capital Index (Stand 29.12. 04:00 KST, vorläufig) liegt bei 35/100 — Band ‘milder Rückgang’ (20–39). Der Börsen-Nettoabfluss am 27.12. (UTC) von 3,405.5 BTC stützt, doch Spot-Orders der letzten 24h tendieren zum Verkauf (Spot-Taker-Delta −3,558.8 BTC). Realisierte Marktkapitalisierung −6.6% auf 30 Tage (größter Rückgang seit 2020), aktive Adressen 580,600 (−10.4%, Serientief seit 2020): Nutzung und Kapitalwert schrumpfen zugleich. Fear &amp; Greed 13 (zuvor 16); Futures-Open-Interest fiel auf $35.25B (−2.21%) — Spotverkäufe und Positionsabbau zugleich. ETFs: +$281.7M am 24.12. (IBIT +$135.7M, FBTC +$140.8M), aber die letzten fünf bestätigten Handelstage nur +$20.2M; 28.12. lag zum Stand noch nicht vor. Strategy kaufte am 21.–27.12. nichts und gab rund $243M für Vorzugsaktien-Rückkäufe aus. 10-Jahres-Rendite 5.02–5.03%, Dollar-Index 106.40 (+0.25%) belasten zusätzlich. Eine Verbesserung: Anteil der Coins im Gewinn stieg von 42.4% auf 51.0%.",
   "plain": "Eine vorsichtige 35-Punkte-Note: Der Kurs erholte sich, aber Spotkäufe sind schwach und die Netzwerknutzung schrumpft — noch kein Grund zur Entwarnung."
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
   "Wie werden die Prozente optimistisch, neutral und defensiv berechnet?",
   "Wir haben die 5 öffentlichen Posts zur Marktrichtung auf X (Twitter) vom 28.–29.12.2026 als Stichprobe genommen und sie als optimistisch 1 (20%), neutral·abwartend 2 (40%), vorsichtig·defensiv 2 (40%) eingestuft. Bei nur 5 Posts (n=5) gibt es keine statistische Repräsentativität; es ist ein Referenzwert für die Stimmung."
  ],
  [
   "Warum stieg oder fiel Bitcoin heute?",
   "Der zu Weihnachten zurückeroberte Stand von $50,000 brach nach drei Stunden, und über Nacht trafen der US-Angriff auf Kuba (Tief $47,646, −6% unter dem Weihnachtshoch von $50,681) und das US-Gesetz zu KI-Chip-Exportbeschränkungen zusammen (Nasdaq −0.8%, Krypto-Marktkapitalisierung an einem Tag rund $43B tiefer). Die Erholung kam vom Tief bei $47,646: Long-Liquidationen nur rund 328 BTC, Börsen-Nettoabfluss am 27.12. (UTC) 3,405.5 BTC, Spot-ETF am 24.12. +$281.7M. Fear &amp; Greed 13 (extreme Angst), 2026 ETFs kumuliert −$7.4B, Widerstand $48,900–49,140 und $50,000–50,350, Unterstützung $48,000–48,150 und $47,350–47,650."
  ],
  [
   "Kann ich allein anhand des Marktpulses handeln?",
   "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist Referenzmaterial. Prüfen Sie Ihre eigentliche Entscheidung zusammen mit den Langfrist-Indikatoren von BT Cycle — Bodensimilarität (bottom.html), Überhitzungsscore (peak.html) und Halving-Position (halving.html). Diese Seite ist keine Anlageberatung."
  ],
  [
   "Wo kann ich die zitierten Zahlen und Aussagen im Original prüfen?",
   "Der Knopf ‘Original auf X ansehen’ auf jeder Karte führt direkt zum Beitrag. Die Zahlen sind der Stand öffentlicher Posts vom 2026-12-29 07:30 KST; Kurse und Flussdaten können sich danach ändern."
  ]
 ],
 "faq3_html": "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche Entscheidung mit den Langfrist-Indikatoren von BT Cycle — <a href=\"/de/bottom.html\">Bodenähnlichkeit</a>, <a href=\"/de/peak.html\">Überhitzungs-Score</a>, <a href=\"/de/halving.html\">Halving-Position</a> — gegenprüfen. Diese Seite ist keine Anlageberatung.",
 "disc_title": "Anlegerhinweis · Quellenangabe",
 "disc": "Diese Seite fasst 5 am 28.–29.12.2026 auf X (Twitter) öffentlich verfügbare Posts zusammen und ist keine Anlageberatung oder Kauf-/Verkaufsempfehlung. Eine Stichprobe von n=5 hat keine statistische Repräsentativität. Öffnen Sie den Link <strong>Original auf X ansehen</strong> auf jeder Karte, um Originaltext und Kontext zu prüfen. Zitierte Zahlen entsprechen den Originalposts und können sich ändern. Krypto-Assets sind hochriskant; ein Totalverlust ist möglich. <a href=\"/de/about.html#disclaimer\">Vollständiger Haftungsausschluss</a>",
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
 "foot_bottom_l": "Marktpuls-Quellen: 5 öffentliche X-Posts vom 28.–29.12.2026 (Original-Link auf jeder Karte) · Stichprobe n=5",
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
 "keywords": "ビットコイン市場パルス, ビットコイン心理, 今日のビットコイン 理由, X ツイッター 見方, ビットコイン市場温度, キューバ攻撃, 半導体輸出規制, 5万ドル, マウントゴックス, マイニング難易度, 現物ETF 純流出, FOMC議事要旨, 清算クラスター, 恐怖貪欲指数",
 "author": "Chiyong Kim | BT Cycle 運営者",
 "tw_title": "ビットコイン市場パルス：今日なぜ動いた？ | BT Cycle",
 "tw_desc": "ビットコイン上昇・下落の理由と投資家心理を、むずかしい言葉なしで図と3行でやさしく見る毎朝のブリーフィングです。",
 "art_headline": "今日のビットコインはなぜ動いたか — Xの見方5件から見る市場パルス（2026-12-29）",
 "art_desc": "2026-12-28~29にX（Twitter）で公開された見方5件を楽観・中立・防御に分け、今日の市場温度、動いた理由、資金フローのポイントをまとめた市場心理スナップショット。",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-29",
 "h1": "今日のビットコイン、<span class=\"hl\">なぜ</span>動いた？",
 "lead": "X（Twitter）に2026-12-28~29に公開された市場の見方5件を集め、<strong>楽観・中立・防御</strong>に分けました。サンプルが小さい（n=5）ので、雰囲気を読む参考としてご覧ください。初めて見る用語は下の<a class=\"pulse-term\" href=\"#easy-picture\">やさしい図解</a>で一行で説明しています。",
 "stamp1": "基準 2026-12-29 07:30 KST",
 "stamp2": "X 公開投稿サンプル n=5",
 "stamp3": "投資助言ではありません",
 "gauge_k": "今日の市場温度",
 "gauge_verdict": "<span class=\"hl\">中立・防御が各40%</span> — 5万ドルを手放し、依然「確認待ち」",
 "gauge_n": "サンプル n=5 · 2026-12-28~29",
 "gauge_aria": "市場の見方温度計：楽観1件20%、中立2件40%、防御2件40% — 中立と防御が40%で同率",
 "gauge_read": "クリスマスに取り戻した<strong>$50,000</strong>は3時間で終わりました。日曜に<strong>$50,352</strong>まで上がったあと、夜の米国のキューバ攻撃と米中のAIチップ輸出規制法案で<strong>$47,646</strong>まで下げ、06:00 KSTごろは約<strong>$48,640</strong>です。楽観（20%）は「<strong>2015年以降のサイクルから見れば弱気相場は期間を全うし、2027年の上昇を期待</strong>」というサイクル分析に、中立（40%）は「<strong>クリスマスの反発は現物・無期限先物のテイカー買いが主導し、ETFの純流出は止まったがネットワーク活動は観測最低</strong>」というグラスノードの点検と「<strong>キューバ攻撃・半導体規制で$47,646まで下げたあと$48,640</strong>」というデイリーブリーフィングに、防御（40%）は「<strong>二つのショック、マウントゴックス 34,358 BTCの移動、確認できるまで待て（WAIT）</strong>」という週間見通しと「<strong>XWIN指数 35/100（やや下落）</strong>」に立っています。",
 "l_opt": "楽観",
 "l_neu": "中立",
 "l_def": "防御",
 "l_opt_n": "1件",
 "l_neu_n": "2件",
 "l_def_n": "2件",
 "why_h": "今日なぜ上がった・下がった",
 "why_p": "上がった材料 · 戻された材料 · 需給 — 3枚でまとめました。",
 "up_badge": "↑ 上がった理由",
 "up_k": "キューバ攻撃の安値$47,646から反発",
 "up_num": "$48,640",
 "up_p": "12/28（月）米東部時間2:08のキューバ攻撃報道から約30分後、ビットコインは<strong>$47,646</strong>まで下げたあと$48,300付近に戻り、06:00 KSTごろは約<strong class=\"nowrap\">$48,640</strong>です。下げ幅に比べてロング清算は約<strong>328 BTC</strong>と少なく、12/27（UTC）の<a class=\"pulse-term\" href=\"#pulseGlossary\">取引所純流出</a>は<strong class=\"nowrap\">3,405.5 BTC</strong>で売り圧力が一服しました。12/24の<a class=\"pulse-term\" href=\"#pulseGlossary\">現物ETF</a> <strong class=\"nowrap\">+$281.7M</strong>や、グラスノードが「クリスマスの反発は現物・無期限先物のテイカー買いが主導した」と見た点も支えでした。",
 "down_badge": "↓ 戻された理由",
 "down_k": "キューバ攻撃＋AIチップ規制 — 3時間で崩れた$50K",
 "down_num": "$47,646",
 "down_p": "日曜に<strong>$50,000</strong>を突破（高値<strong class=\"nowrap\">$50,352</strong>）したビットコインは3時間で水準を失い、夜の米国のキューバ攻撃報道で<strong class=\"nowrap\">$47,646</strong>まで下げました（クリスマス高値<strong class=\"nowrap\">$50,681</strong>比<strong class=\"nowrap\">−6%</strong>）。トランプ大統領が中国向けAIチップ輸出規制法案に署名せずに成立させ、金曜から施行されることで、ナスダックは<strong class=\"nowrap\">−0.8%</strong>、暗号資産時価総額は1日で約<strong class=\"nowrap\">$43B</strong>減りました。クリスマス前の現物出来高が平常より<strong class=\"nowrap\">18%</strong>少なかった薄い板も下げを深め、<a class=\"pulse-term\" href=\"#pulseGlossary\">恐怖貪欲指数</a>は<strong>13（極度の恐怖）</strong>です。米10年債利回り5.02~5.03%、ドル指数106.40（+0.25%）、11月<a class=\"pulse-term\" href=\"#pulseGlossary\">コアPCE</a> +3.4%も重しでした。上は<strong>$48,900~49,140</strong>、その上<strong>$50,000~50,350</strong>が抵抗です。",
 "flow_badge": "⇄ 需給ポイント",
 "flow_k": "ETFは2026年初の純流出へ · マウントゴックス 34,358 BTC · 12/31 FOMC議事要旨",
 "flow_num": "−$7.4B",
 "flow_p": "2026年の米国<a class=\"pulse-term\" href=\"#pulseGlossary\">現物ETF</a>は12/24まで純流出<strong class=\"nowrap\">−$7.4B</strong>で、初の年間純流出が確実視されます（2024年 +$35.2B、2025年 +$21.3B）。直近の値は12/24の<strong class=\"nowrap\">+$281.7M</strong>（IBIT +$135.7M・FBTC +$140.8M）でしたが、確定した直近5営業日の合計は<strong class=\"nowrap\">+$20.2M</strong>にとどまり、12/28（月）の数値は基準時刻まで未集計です。最大の企業買い手ストラテジーは12/21~27にビットコインを0枚買い、<strong class=\"nowrap\">$242.6M</strong>を自社優先株の買い戻しに使いました（保有855,000 BTC）。マウントゴックスのウォレットは半年ぶりに<strong class=\"nowrap\">34,358 BTC</strong>（約$1.66B）を動かしましたが、取引所への入金はまだ確認されていません。先物の<a class=\"pulse-term\" href=\"#pulseGlossary\">未決済建玉</a>は約<strong class=\"nowrap\">720k BTC</strong>で24時間<strong class=\"nowrap\">−2.8%</strong>（クリスマスは790k）。最大の<a class=\"pulse-term\" href=\"#pulseGlossary\">清算クラスター</a>は下のロング<strong>$47.5K~47.75K</strong>（$2.53B推計）と上のショート<strong>$49K~49.25K</strong>（$2.02B推計）で拮抗しています。次の関門は<strong>12/31 04:00 KSTのFOMC議事要旨</strong>と金曜から始まるAIチップ輸出規制です。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日のやさしい図解",
 "easy_p": "難しい数字はいったん脇に置いて、<strong>図1枚＋やさしい言葉</strong>で先に見ます。",
 "easy_badge": "図の基準 2026-12-29 07:30 KST",
 "infog": {
  "kicker": "やさしいビットコイン図解",
  "title": "5万ドルを手放した — 今日見る3つの数字",
  "sub": "クリスマスに取り戻した$50,000を再び手放したビットコイン — 今日見る3つの数字で整理しました。",
  "b1_h": "1. 価格：$50,352 → $47,646 → いま約$48,640",
  "b1_note": "06:00 KSTごろ約$48,640（日曜比−3.1%）— 日曜の高値$50,352から夜に$47,646まで下げました。",
  "lad_high_e": "↑ 天井（日曜高値）",
  "lad_high_v": "$50,352",
  "lad_now_e": "● いま（06:00 KST）",
  "lad_now_v": "約$48,640",
  "lad_low_e": "↓ 底（キューバ攻撃の安値）",
  "lad_low_v": "$47,646",
  "b1_aria": "天井 $50,352 · いま約$48,640 · 底 $47,646",
  "b1_key": "ポイント：$48,900~49,140を取り戻せば$50,000~50,350が見え、$48,000~48,150を割ると$47,350~47,650 → $47,500が開きます。",
  "b2_h": "2. 需給：下のロング清算が上のショート清算より厚い",
  "b2_note": "最大の清算クラスターは下のロング$47.5K~47.75K（$2.53B推計）vs 上のショート$49K~49.25K（$2.02B推計）。12/27（UTC）の取引所純流出は3,405.5 BTC。",
  "m_have": "上ショート $2.02B",
  "m_gap": "下ロング $2.53B",
  "m_have_w": "44.4%",
  "m_gap_w": "55.6%",
  "m_aria": "清算クラスター：上ショート2.02Bドル、下ロング2.53Bドル — 下がやや大きい",
  "cap_left": "↑ ショート清算（上 $49K~49.25K）",
  "cap_right": "↓ ロング清算（下 $47.5K~47.75K）",
  "b3_h": "3. イベント：ストラテジー買い停止、マウントゴックス 34,358 BTC移動",
  "b3_note": "ストラテジーは12/21~27にビットコイン0枚を買い、$242.6Mを優先株の買い戻しに使いました（保有855,000 BTC）。マウントゴックスは34,358 BTCを半年ぶりに移動、取引所入金はまだありません。",
  "d_plus_e": "12/24 1日のETF（IBIT +$135.7M · FBTC +$140.8M）",
  "d_plus_v": "+$281.7M",
  "d_minus_e": "2026年累計ETF純流出（Farside）",
  "d_minus_v": "−$7.4B",
  "d_aria": "12月24日のETF +281.7Mドル · 2026年累計 −7.4Bドル",
  "b4_h": "だから今はこう見ればいい",
  "c1_t": "上：$48,900~49,140 → $50,000~50,350",
  "c1_d": "日曜高値$50,352を取り戻し$50,400上で引ければ$52,000~55,500が開きます。",
  "c2_t": "下：$48,000~48,150 → $47,500 → $46,441",
  "c2_d": "$47,500を割れば$46,441 → $44,425の順です。$46.7K~48.0Kには約1.08M BTCの買い壁があります。",
  "c3_t": "次の予定：12/31 04:00 KST FOMC議事要旨 · 金曜からAIチップ規制",
  "c3_d": "12/31（木）の年末終値では100か月平均線の約$50,100が注目点。12/28のETF数値と議事要旨の雰囲気が最初の試練です。",
  "foot": "やさしい図解 · 投資助言ではありません · 2026-12-29 07:30 KST基準"
 },
 "figcap": "図1. 5万ドルを手放した日の点検 — いま約<strong>$48,640</strong>、日曜高値<strong>$50,352</strong> · 安値<strong>$47,646</strong> · 清算クラスター<strong>$2.02B vs $2.53B</strong> · 2026 ETF <strong>−$7.4B</strong>。数値は2026-12-29 07:30 KST基準。",
 "sum_k": "3秒まとめ",
 "sum1_b": "クリスマス$50,352 → キューバ攻撃で$47,646 → いま約$48,640。",
 "sum1_s": "$48,900~49,140を取り戻せば$50,000~50,350、$48,000~48,150を割れば$47,350~47,650 → $47,500が開きます。",
 "sum2_b": "清算クラスターは下ロング$2.53B、上ショート$2.02Bで下が厚い。",
 "sum2_s": "先物未決済建玉720k BTC（−2.8%）、取引所純流出3,405.5 BTC、現物テイカーデルタ−3,558.8 BTC。",
 "sum3_b": "ストラテジー買い停止、マウントゴックス34,358 BTC移動、2026 ETF −$7.4B。",
 "sum3_s": "恐怖貪欲指数13（極度の恐怖）、マイニング難易度−5.94%（2026年−14.6%、初の年間下落）、FOMC議事要旨12/31 04:00 KST。",
 "gloss_title": "難しい用語を一行でやさしく",
 "gloss": [
  [
   "取引所純流出",
   "取引所から出たコインが入ったコインより多いこと。売りに出る供給が減ったサインとして読みます"
  ],
  [
   "短期保有者（STH）",
   "最近ビットコインを買った人たち。損失が出ると早く売り、反発のたびに売る傾向があります"
  ],
  [
   "未決済建玉（先物・オプション）",
   "まだ決済されていない先物・オプション契約の総量。大きいほど価格が大きく揺れます"
  ],
  [
   "実現価格",
   "全ビットコインの平均取得価格。今の価格がこれより上なら多くが利益、下なら損失圏"
  ],
  [
   "実現時価総額",
   "コインが最後に動いた価格で評価した市場全体の価値。縮むと市場に入っている「原価」が小さくなったという意味です"
  ],
  [
   "アクティブアドレス",
   "1日に取引したビットコインのウォレット数。少ないと実際の利用が減っているという意味です"
  ],
  [
   "清算クラスター",
   "レバレッジをかけた人が強制的に売られたり買い戻されたりする価格帯。価格はそこへ磁石のように引かれます"
  ],
  [
   "現物ETF",
   "証券口座で買うビットコイン商品。純流入＝お金が入る、純流出＝お金が出る"
  ],
  [
   "恐怖貪欲指数（13）",
   "0〜100の市場心理温度。13は「極度の恐怖」で、とても怖がっている状態"
  ],
  [
   "マイニング難易度",
   "ビットコインを掘る難しさ。下がるとマイナーの収益が改善します"
  ],
  [
   "コアPCE",
   "エネルギー・食料を除いた米国の物価指標。物価圧力を示します"
  ],
  [
   "FOMC議事要旨",
   "米中央銀行（Fed）の金利会議の記録。政策金利の方向を探る手がかりになります"
  ]
 ],
 "views_h": "人物・機関の見方 5",
 "views_p": "2026-12-28~29 X公開投稿の要旨 — 各カードの<strong>Xの原文を見る</strong>から直接確認してください。",
 "views_badge": "n=5 サンプル",
 "plain": "やさしく言うと",
 "src": "Xの原文を見る ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "楽観 · サイクル理論",
   "date": "2026-12-29",
   "handle": "@RyptoCrypto",
   "role": "",
   "summary": "2015年以降のサイクルでは、底は半減期の約510~540日前、天井は半減期の525~546日後に来ました。2024年4月の半減期後の天井は534日目で、上昇相場は底から天井まで約1,060日、弱気相場は1年ほどでした。この計算なら今回の弱気相場は期間を全うしたという主張です。まだ上がらない理由は、量子コンピュータへの恐怖がタイミングを凍らせたためで、それも最後の揺さぶりと見ています。ただしサイクルは数回の事例であって法則ではなく、今回の底もまだ確認されていないと自ら注記しています。",
   "plain": "過去サイクルの「時間表」から見れば底は出るときで、2027年の上昇を期待するという話です。ただ「歴史がそうだった」だけで、保証ではありません。"
  },
  {
   "cls": "neu",
   "tag": "中立 · オンチェーンブリーフィング",
   "date": "2026-12-29",
   "handle": "@glassnode",
   "role": "",
   "summary": "グラスノードのBTCマーケットパルス要約（12/28）です。ビットコインはクリスマスに<strong>$50,000</strong>を付けたあと、月曜は<strong>$48,000</strong>付近で取引されています。反発は現物と無期限先物の積極的な買い（テイカー）が主導し、現物ETFの純流出は止まりました。ただネットワーク活動は観測シリーズの最低水準で、資本は流出し続けています。",
   "plain": "価格はクリスマスに上がりましたが、実際の利用とお金はむしろ減っていて、「反発が本物か」をもう少し見るべきという点検です。"
  },
  {
   "cls": "neu",
   "tag": "中立 · デイリーブリーフィング",
   "date": "2026-12-29",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "日曜の$50,000突破は3時間で終わりました。日中$50,352まで上がったあと午後に水準を失い、真夜中ごろ$48,300付近に戻りました。夜、米国のキューバ攻撃報道から約30分後に$47,646まで下げ、クリスマス高値$50,681比−6%です。トランプ大統領が中国向けAIチップ輸出規制法案に署名せず成立させ、金曜から施行されることでナスダックは0.8%下落、暗号資産市場は1日で約$43Bを失いました。クリスマス前の現物出来高が平常より18%少ない薄い休日の板も下げを深めました。現在は約$48,640（日曜比−3.1%）、恐怖貪欲指数は13（極度の恐怖）です。ストラテジーは先週ビットコインを0枚買い、$242.6Mを自社優先株の買い戻しに使いました（保有855,000 BTC）。先物未決済建玉は約720k BTCで24時間−2.8%（クリスマス790k）、清算クラスターは下のロング$48,140、上のショート$48,964・$49,138です。抵抗$48,900~49,140 → $50,000~50,350、支持$48,000~48,150 → $47,350~47,650で、12/31（木）の年末終値では100か月平均線の約$50,100が注目点です。",
   "plain": "クリスマスの反発が3時間で終わり、キューバ攻撃と半導体規制の二つの悪材料で$48,600まで下げたというブリーフィングです。最大の企業買い手も先週は休みました。"
  },
  {
   "cls": "def",
   "tag": "防御 · 週間見通し",
   "date": "2026-12-28",
   "handle": "@Munts001",
   "role": "",
   "summary": "12/28の週間見通しです。ビットコインは$50,000を二度手放し$48,337で取引中です。①キューバ攻撃で$47,646まで下げ（ロング清算 約328 BTC）反発、②マウントゴックスのウォレットが34,358 BTC（約$1.66B）を移動しました。24,052 BTCは約6,000 BTCのウォレット4つに分かれ、取引所への入金はまだなく売りは確認されていません。グラスノードのオンチェーンでは、価格は保有者の平均取得価格（$49,525）をやや下回り、長期保有者の支持線は$46,441、厚い買い壁は$46.7K~48.0K（約1.08M BTC）です。最近の買い手の平均取得価格は$57,119で損失状態のため、反発のたびに売っています。清算クラスターは下のロングトラップ$47.5K~47.75K（$2.53B推計）と上のショートトラップ$49K~49.25K（$2.02B推計）が拮抗。恐怖貪欲指数は13です。水曜のFOMC議事要旨（米東部2:00 PM）までは$47,500~$49,700のレンジを想定し、$47,500を割れば$46,441 → $44,425、$50,400上で日足引けとETF流入なら$52,000~$55,500を見ます。結論は「確認できるまで待て（WAIT）」です。",
   "plain": "方向を当てるより、$47,500~$49,700の間で確認されるまで待つべきという慎重な見方です。"
  },
  {
   "cls": "def",
   "tag": "防御 · 機関指数",
   "date": "2026-12-29",
   "handle": "@xwincapital",
   "role": "",
   "summary": "XWINキャピタル指数（12/29 04:00 KST基準、暫定）は<strong>35/100</strong>で「やや下落」の帯（20~39）です。12/27（UTC）の取引所純流出3,405.5 BTCは支えですが、直近24時間の現物注文は売り優勢（現物テイカーデルタ−3,558.8 BTC）です。実現時価総額の月間変化率−6.6%（2020年以降最大の減少率）、アクティブアドレス580,600（−10.4%、2020年以降の観測シリーズ最低）で、ネットワーク利用と資本価値がともに縮んでいます。恐怖貪欲指数は13（前日16）、全体の先物未決済建玉は$35.25B（−2.21%）に減り、現物売りとポジション縮小が併存しました。ETFは12/24 +$281.7M（IBIT +$135.7M・FBTC +$140.8M）でしたが、確定した直近5営業日の合計は+$20.2Mにとどまり、12/28の数値は基準時刻まで未集計です。ストラテジーは12/21~27に追加購入がなく、約$243Mを優先株の買い戻しに使いました。米10年債5.02~5.03%、ドル指数106.40（+0.25%）も重しです。ただ利益状態の供給比率は42.4%→51.0%に改善しました。",
   "plain": "「価格は反発したが現物買いは弱く、ネットワーク利用も減っているのでまだ安心できない」という35点の慎重な評価です。"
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
   "市場パルスの楽観・中立・防御の比率はどう計算しましたか？",
   "2026-12-28~29にX（Twitter）で公開された市場方向に関する投稿5件をサンプルとし、楽観1件（20%）、中立・様子見2件（40%）、慎重・防御2件（40%）に分類しました。サンプルが5件（n=5）しかないため統計的な代表性はなく、市場の雰囲気を読む参考指標です。"
  ],
  [
   "今日ビットコインが上がったり下がったりした理由は？",
   "クリスマスに取り戻した$50,000突破が3時間で崩れ、夜の米国のキューバ攻撃（日中$47,646、クリスマス高値$50,681比−6%）と米中のAIチップ輸出規制法案（ナスダック−0.8%、暗号資産時価総額は1日で約$43B減）が重なりました。反発は$47,646の安値からで、ロング清算は約328 BTCと少なく、12/27（UTC）の取引所純流出は3,405.5 BTC、12/24の現物ETFは+$281.7Mでした。恐怖貪欲指数は13（極度の恐怖）、2026年ETF累計は−$7.4B、抵抗は$48,900~49,140と$50,000~50,350、支持は$48,000~48,150と$47,350~47,650です。"
  ],
  [
   "市場パルスだけを見て売買を判断してもいいですか？",
   "いいえ。市場パルスは短期的な見方とニュース材料を整理した参考資料です。実際の判断はBT Cycleの長期指標である底値類似度（bottom.html）、過熱スコア（peak.html）、半減期の位置（halving.html）と合わせてクロスチェックしてください。このページは投資助言ではありません。"
  ],
  [
   "引用した数値や発言の原文はどこで確認できますか？",
   "各見方カードの「Xの原文を見る」ボタンから該当のX投稿へ直接移動できます。数値は2026-12-29 07:30 KST時点の公開投稿に表示された値で、その後の価格・需給指標は変わり得ます。"
  ]
 ],
 "faq3_html": "いいえ。市場パルスは短期の見方とニュース材料をまとめた参考資料です。実際の判断はBT Cycleの長期指標である<a href=\"/ja/bottom.html\">底値類似度</a>、<a href=\"/ja/peak.html\">過熱スコア</a>、<a href=\"/ja/halving.html\">半減期ポジション</a>と一緒にクロスチェックしてください。このページは投資助言ではありません。",
 "disc_title": "投資上の注意 · 出典表示",
 "disc": "このページは2026-12-28~29にX（Twitter）で公開された5件の投稿を要約した情報提供資料であり、投資助言・売買の推奨ではありません。サンプルn=5には統計的な代表性がありません。各見方カードの<strong>Xの原文を見る</strong>リンクから原文と文脈を直接確認してください。引用した数値は元の投稿に表示された値基準で、その後変わり得ます。暗号資産は元本の全額を失う可能性がある高リスク資産です。<a href=\"/ja/about.html#disclaimer\">全文の免責事項</a>",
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
 "foot_bottom_l": "市場パルスの出典：2026-12-28~29 の X 公開投稿 5 件（各カードの原文リンク）· サンプル n=5",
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
 "keywords": "pulso del mercado bitcoin, sentimiento bitcoin, por qué se movió bitcoin hoy, miradas de X twitter, temperatura del mercado cripto, ataque a Cuba, restricciones a chips de IA, $50,000, Mt. Gox, dificultad de minería, flujo neto ETF spot, acta FOMC, clústeres de liquidación, índice de miedo y codicia",
 "author": "Chiyong Kim | Operador de BT Cycle",
 "tw_title": "Pulso del mercado de Bitcoin: ¿por qué se movió hoy? | BT Cycle",
 "tw_desc": "Motivos de la subida y bajada de Bitcoin y el sentimiento de los inversores, explicados sin tecnicismos en una imagen y 3 líneas.",
 "art_headline": "¿Por qué se movió Bitcoin hoy? — pulso del mercado con 5 miradas de X (2026-12-29)",
 "art_desc": "Instantánea del sentimiento del mercado: 5 miradas públicas de X (Twitter) del 28–29 de diciembre de 2026 divididas en optimista, neutral y defensivo, con la temperatura de hoy, los motivos del movimiento y los puntos de flujo.",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-29",
 "h1": "Bitcoin hoy: <span class=\"hl\">¿por qué</span> se movió?",
 "lead": "Reunimos 5 miradas de mercado publicadas en X (Twitter) el 28–29 de diciembre de 2026 y las dividimos en <strong>optimista, neutral y defensivo</strong>. La muestra es pequeña (n=5), así que léalo solo como referencia del ánimo. Los términos poco conocidos se explican en una línea en la <a class=\"pulse-term\" href=\"#easy-picture\">guía ilustrada</a> de abajo.",
 "stamp1": "Corte 2026-12-29 07:30 KST",
 "stamp2": "Publicaciones públicas en X, muestra n=5",
 "stamp3": "No es asesoramiento de inversión",
 "gauge_k": "Temperatura del mercado de hoy",
 "gauge_verdict": "<span class=\"hl\">Neutral · Defensivo 40% cada uno</span> — devolvió los $50K y sigue en 'esperar confirmación'",
 "gauge_n": "Muestra n=5 · 28–29 dic 2026",
 "gauge_aria": "Termómetro de miradas: optimista 1 publicación 20%, neutral 2 publicaciones 40%, defensivo 2 publicaciones 40% — neutral y defensivo empatan al 40%",
 "gauge_read": "Los <strong>$50,000</strong> recuperados en Navidad duraron solo tres horas. El domingo llegó a <strong>$50,352</strong>; de madrugada cayó a <strong>$47,646</strong> por el ataque de EE. UU. a Cuba y el proyecto de ley de restricciones a la exportación de chips de IA, y hacia las 06:00 KST ronda los <strong>$48,640</strong>. Optimista (20%) se apoya en un análisis de ciclo — según el reloj desde 2015 el mercado bajista ya cumplió su duración y toca un rebote en 2027; Neutral (40%) en la revisión de Glassnode — <strong>el rebote navideño lo lideraron tomadores de spot y perpetuos, las salidas de ETF se detuvieron, pero la actividad de red está en el mínimo de la serie</strong> — y en el resumen diario con <strong>$47,646</strong> y <strong>$48,640</strong>; Defensivo (40%) en el panorama semanal — <strong>dos golpes, Mt. Gox mueve 34,358 BTC, espere confirmación (WAIT)</strong> — y en el <strong>índice XWIN en 35/100 (caída leve)</strong>.",
 "l_opt": "Optimista",
 "l_neu": "Neutral",
 "l_def": "Defensivo",
 "l_opt_n": "1 publicación",
 "l_neu_n": "2 publicaciones",
 "l_def_n": "2 publicaciones",
 "why_h": "Por qué subió y bajó hoy",
 "why_p": "Lo que lo subió · lo que lo devolvió · el flujo — en tres tarjetas.",
 "up_badge": "↑ Por qué subió",
 "up_k": "Rebote desde el mínimo de $47,646 tras el ataque a Cuba",
 "up_num": "$48,640",
 "up_p": "Unos 30 minutos después de los reportes del ataque de EE. UU. a Cuba (2:08 AM ET del lunes 28), Bitcoin cayó a <strong>$47,646</strong>, volvió a cerca de $48,300 y hacia las 06:00 KST cotiza en torno a <strong class=\"nowrap\">$48,640</strong>. Para lo que cayó, las liquidaciones de largos fueron pocas — unos <strong>328 BTC</strong> —, y la <a class=\"pulse-term\" href=\"#pulseGlossary\">salida neta de exchanges</a> del 27 (UTC) fue de <strong class=\"nowrap\">3,405.5 BTC</strong>, aliviando la presión vendedora. La <a class=\"pulse-term\" href=\"#pulseGlossary\">ETF spot</a> del 24 con <strong class=\"nowrap\">+$281.7M</strong> y la lectura de Glassnode de que tomadores de spot y perpetuos lideraron el rebote navideño también sostuvieron.",
 "down_badge": "↓ Por qué se devolvió",
 "down_k": "Ataque a Cuba + restricciones a chips de IA — los $50K cayeron en tres horas",
 "down_num": "$47,646",
 "down_p": "Bitcoin rompió los <strong>$50,000</strong> el domingo (máximo <strong class=\"nowrap\">$50,352</strong>), perdió el nivel tres horas después y de madrugada cayó a <strong class=\"nowrap\">$47,646</strong> por el ataque de EE. UU. a Cuba — <strong class=\"nowrap\">−6%</strong> frente al máximo navideño de <strong class=\"nowrap\">$50,681</strong>. Trump dejó que la ley de restricciones a la exportación de chips de IA a China entrara en vigor sin firmarla, con aplicación desde el viernes: el Nasdaq cayó <strong class=\"nowrap\">−0.8%</strong> y el mercado cripto perdió unos <strong class=\"nowrap\">$43B</strong> en un día. Los libros finos de fin de año — el volumen spot antes de Navidad fue <strong class=\"nowrap\">18%</strong> inferior a lo normal — profundizaron la caída, y el índice <a class=\"pulse-term\" href=\"#pulseGlossary\">Miedo y Codicia</a> está en <strong>13 (miedo extremo)</strong>. El rendimiento del bono a 10 años en 5.02–5.03%, el índice del dólar en 106.40 (+0.25%) y el <a class=\"pulse-term\" href=\"#pulseGlossary\">PCE subyacente</a> de noviembre en +3.4% también pesaron. La resistencia está en <strong>$48,900–49,140</strong> y luego <strong>$50,000–50,350</strong>.",
 "flow_badge": "⇄ Punto de flujo",
 "flow_k": "Primera salida anual de ETF en 2026 · Mt. Gox 34,358 BTC · acta FOMC 31 dic",
 "flow_num": "−$7.4B",
 "flow_p": "Los <a class=\"pulse-term\" href=\"#pulseGlossary\">ETF spot</a> de EE. UU. llevan <strong class=\"nowrap\">−$7.4B</strong> hasta el 24 en 2026, casi confirmando la primera salida neta anual (2024 +$35.2B, 2025 +$21.3B). El último dato fue <strong class=\"nowrap\">+$281.7M</strong> el 24 (IBIT +$135.7M, FBTC +$140.8M); las últimas cinco sesiones confirmadas suman solo <strong class=\"nowrap\">+$20.2M</strong>, y el dato del lunes 28 no había salido al corte. Strategy, el mayor comprador corporativo, compró cero BTC del 21 al 27 y gastó <strong class=\"nowrap\">$242.6M</strong> en recomprar sus acciones preferentes (mantiene 855,000 BTC). Las billeteras de Mt. Gox movieron <strong class=\"nowrap\">34,358 BTC</strong> (unos $1.66B) tras seis meses; aún no hay depósitos en exchanges confirmados. El <a class=\"pulse-term\" href=\"#pulseGlossary\">interés abierto</a> total de futuros ronda <strong class=\"nowrap\">720k BTC</strong>, <strong class=\"nowrap\">−2.8%</strong> en 24h (790k en Navidad). Los mayores <a class=\"pulse-term\" href=\"#pulseGlossary\">clústeres de liquidación</a> están equilibrados: largos abajo en <strong>$47.5K–47.75K</strong> ($2.53B est.) frente a cortos arriba en <strong>$49K–49.25K</strong> ($2.02B est.). Próximas pruebas: el <strong>acta del FOMC a las 04:00 KST del 31 de diciembre</strong> y las restricciones a chips de IA desde el viernes.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "La guía fácil en imágenes de hoy",
 "easy_p": "Deje los números difíciles por un momento y mire primero <strong>una imagen + palabras sencillas</strong>.",
 "easy_badge": "Imagen con corte 2026-12-29 07:30 KST",
 "infog": {
  "kicker": "Bitcoin en palabras simples",
  "title": "Devolvió los $50,000 — tres números para hoy",
  "sub": "Bitcoin devolvió los $50,000 que recuperó en Navidad — aquí está su situación en tres números simples.",
  "b1_h": "1. Precio: $50,352 → $47,646 → ahora unos $48,640",
  "b1_note": "Hacia las 06:00 KST cotiza cerca de $48,640 (−3.1% frente al domingo), tras un máximo dominical de $50,352 y un mínimo nocturno de $47,646.",
  "lad_high_e": "↑ Techo (máximo del domingo)",
  "lad_high_v": "$50,352",
  "lad_now_e": "● Ahora (06:00 KST)",
  "lad_now_v": "unos $48,640",
  "lad_low_e": "↓ Suelo (mínimo tras el ataque a Cuba)",
  "lad_low_v": "$47,646",
  "b1_aria": "Techo $50,352 · ahora unos $48,640 · suelo $47,646",
  "b1_key": "Clave: si recupera $48,900–49,140 vuelve a la vista $50,000–50,350; si pierde $48,000–48,150 se abren $47,350–47,650 y luego $47,500.",
  "b2_h": "2. Flujos: las liquidaciones de largos abajo son más gruesas que los cortos arriba",
  "b2_note": "Mayores clústeres: largos abajo en $47.5K–47.75K ($2.53B est.) frente a cortos arriba en $49K–49.25K ($2.02B est.). Salida neta de exchanges del 27 (UTC): 3,405.5 BTC.",
  "m_have": "Cortos arriba $2.02B",
  "m_gap": "Largos abajo $2.53B",
  "m_have_w": "44.4%",
  "m_gap_w": "55.6%",
  "m_aria": "Clústeres: $2.02B en cortos arriba y $2.53B en largos abajo — los largos son algo mayores",
  "cap_left": "↑ Liquidación de cortos (arriba $49K–49.25K)",
  "cap_right": "↓ Liquidación de largos (abajo $47.5K–47.75K)",
  "b3_h": "3. Eventos: Strategy pausa compras, Mt. Gox mueve 34,358 BTC",
  "b3_note": "Strategy compró 0 BTC del 21 al 27 y gastó $242.6M en recomprar acciones preferentes (mantiene 855,000 BTC). Mt. Gox movió 34,358 BTC tras seis meses; sin depósitos en exchanges aún.",
  "d_plus_e": "ETF del 24, un día (IBIT +$135.7M · FBTC +$140.8M)",
  "d_plus_v": "+$281.7M",
  "d_minus_e": "Flujo neto acumulado de ETF 2026 (Farside)",
  "d_minus_v": "−$7.4B",
  "d_aria": "ETF del 24 +$281.7M · acumulado 2026 −$7.4B",
  "b4_h": "Así se lee ahora",
  "c1_t": "Arriba: $48,900–49,140 → $50,000–50,350",
  "c1_d": "Recuperar el máximo del domingo de $50,352 y cerrar sobre $50,400 abre $52,000–55,500.",
  "c2_t": "Abajo: $48,000–48,150 → $47,500 → $46,441",
  "c2_d": "Bajo $47,500 el camino es $46,441 → $44,425. En $46.7K–48.0K hay un muro comprador de unos 1.08M BTC.",
  "c3_t": "Próximo: acta FOMC 04:00 KST del 31 · restricciones a chips desde el viernes",
  "c3_d": "En el cierre anual del jueves mira la media de 100 meses cerca de $50,100; el dato de ETF del 28 y el tono del acta son la primera prueba.",
  "foot": "Guía ilustrada · No es asesoramiento de inversión · Corte 2026-12-29 07:30 KST"
 },
 "figcap": "Figura 1. El día en que Bitcoin devolvió los $50K — ahora unos <strong>$48,640</strong>, máximo del domingo <strong>$50,352</strong> · mínimo <strong>$47,646</strong> · clústeres <strong>$2.02B vs $2.53B</strong> · ETF 2026 <strong>−$7.4B</strong>. Cifras con corte 2026-12-29 07:30 KST.",
 "sum_k": "Resumen en 3 segundos",
 "sum1_b": "Navidad $50,352 → $47,646 con el ataque a Cuba → ahora unos $48,640.",
 "sum1_s": "Si recupera $48,900–49,140 vuelve $50,000–50,350; si pierde $48,000–48,150 se abren $47,350–47,650 y luego $47,500.",
 "sum2_b": "Clústeres: largos abajo $2.53B vs cortos arriba $2.02B — abajo hay más.",
 "sum2_s": "Interés abierto de futuros 720k BTC (−2.8%), salida neta de exchanges 3,405.5 BTC, delta tomador spot −3,558.8 BTC.",
 "sum3_b": "Strategy pausa compras, Mt. Gox mueve 34,358 BTC, ETF 2026 −$7.4B.",
 "sum3_s": "Miedo y Codicia 13 (miedo extremo), dificultad de minería −5.94% (2026 −14.6%, primera caída anual), acta FOMC 04:00 KST del 31.",
 "gloss_title": "Términos difíciles, en una línea fácil",
 "gloss": [
  [
   "Salida neta de exchanges",
   "Cuando salen más monedas de los exchanges de las que entran. Se lee como que la oferta en venta se reduce"
  ],
  [
   "Tenedor de corto plazo (STH)",
   "Quien compró recientemente. Suele vender rápido si está en pérdida y vende en los rebotes"
  ],
  [
   "Interés abierto (futuros y opciones)",
   "Total de contratos de futuros y opciones aún sin cerrar. Más grande significa movimientos más amplios"
  ],
  [
   "Precio realizado",
   "Precio medio de compra de todo el Bitcoin. Por encima la mayoría gana; por debajo, pierde"
  ],
  [
   "Capitalización realizada",
   "Todo el mercado valorado al precio al que se movió cada moneda la última vez — si baja, el ‘coste’ del mercado se encoge"
  ],
  [
   "Direcciones activas",
   "Número de billeteras de Bitcoin con transacciones en un día. Bajo significa que el uso real decae"
  ],
  [
   "Clúster de liquidación",
   "Zonas de precio donde los apalancados son obligados a vender o recomprar. El precio es atraído hacia ellas"
  ],
  [
   "ETF spot",
   "Producto de Bitcoin que se compra en la cuenta de valores. Entrada neta = entra dinero, salida neta = sale dinero"
  ],
  [
   "Miedo y Codicia (13)",
   "Termómetro 0–100 del ánimo. 13 es ‘miedo extremo’ — mucho temor"
  ],
  [
   "Dificultad de minería",
   "Qué tan difícil es minar Bitcoin. Si baja, mejoran los márgenes de los mineros"
  ],
  [
   "PCE subyacente",
   "Inflación de EE. UU. sin alimentos ni energía. Muestra la presión de precios de fondo"
  ],
  [
   "Acta del FOMC",
   "Registro de la reunión de tasas del banco central de EE. UU. Una pista sobre hacia dónde van las tasas"
  ]
 ],
 "views_h": "5 miradas de personas e instituciones",
 "views_p": "Resumen de publicaciones públicas en X del 28–29 de diciembre de 2026 — pulse <strong>Ver original en X</strong> en cada tarjeta para comprobarlo directamente.",
 "views_badge": "Muestra n=5",
 "plain": "En palabras simples",
 "src": "Ver original en X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimista · Teoría de ciclo",
   "date": "2026-12-29",
   "handle": "@RyptoCrypto",
   "role": "",
   "summary": "En los ciclos desde 2015, los suelos llegaron unos 510–540 días antes del halving y los máximos 525–546 días después. Tras el halving de abril de 2024 el pico llegó el día 534; un mercado alcista duró unos 1,060 días del mínimo al máximo y uno bajista cerca de un año. Con ese reloj, este mercado bajista ya cumplió su duración. Lo que congeló el giro, según el autor, fue el miedo a los computadores cuánticos — el último sacudón. Aviso: los ciclos son unos pocos casos, no una ley, y este suelo aún no está confirmado.",
   "plain": "Según el ‘horario’ de los ciclos anteriores, el suelo ya toca y 2027 debería subir. Pero eso es historia repitiéndose, no una garantía."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Revisión on-chain",
   "date": "2026-12-29",
   "handle": "@glassnode",
   "role": "",
   "summary": "Resumen del BTC Market Pulse de Glassnode (28 dic): Bitcoin tocó <strong>$50,000</strong> en Navidad y cotiza cerca de <strong>$48,000</strong> el lunes. El rebote lo lideraron compradores agresivos de spot y perpetuos (tomadores), y las salidas de ETF spot se detuvieron. Pero la actividad de red está en el mínimo de la serie y el capital sigue saliendo.",
   "plain": "El precio subió en Navidad, pero el uso real y el dinero más bien se reducen — una revisión que pide ver si el rebote es de verdad."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Resumen diario",
   "date": "2026-12-29",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "La ruptura de $50,000 del domingo duró tres horas: tocó $50,352, perdió el nivel por la tarde y hacia medianoche volvió a cerca de $48,300. De madrugada, unos 30 minutos después de los reportes del ataque de EE. UU. a Cuba, cayó a $47,646 — 6% bajo el máximo navideño de $50,681. Trump dejó que la ley de restricciones a chips de IA a China entrara en vigor sin firmarla (desde el viernes): el Nasdaq cayó 0.8% y cripto perdió unos $43B en un día. Libros finos de fiestas — volumen spot antes de Navidad 18% inferior a lo normal. Ahora ronda $48,640 (−3.1% frente al domingo) y Miedo y Codicia está en 13 (miedo extremo). Strategy compró cero BTC la semana pasada y gastó $242.6M en recomprar preferentes (mantiene 855,000 BTC). Interés abierto de futuros ~720k BTC, −2.8% en 24h (790k en Navidad); clústeres: largos abajo en $48,140, cortos arriba en $48,964 y $49,138. Resistencia $48,900–49,140 luego $50,000–50,350; soporte $48,000–48,150 luego $47,350–47,650; en el cierre anual del jueves mira la media de 100 meses cerca de $50,100.",
   "plain": "El rebote navideño terminó en tres horas, y dos golpes — ataques a Cuba y restricciones a chips — lo llevaron a unos $48,600. Hasta el mayor comprador corporativo se tomó la semana libre."
  },
  {
   "cls": "def",
   "tag": "Defensivo · Panorama semanal",
   "date": "2026-12-28",
   "handle": "@Munts001",
   "role": "",
   "summary": "Panorama semanal del 28 dic: Bitcoin no sostuvo $50,000 dos veces y cotiza en $48,337. (1) El ataque a Cuba lo llevó a $47,646 (unos 328 BTC de liquidación de largos) antes de rebotar; (2) las billeteras de Mt. Gox movieron 34,358 BTC (unos $1.66B), 24,052 BTC repartidos en cuatro billeteras de ~6,000 BTC, sin depósitos en exchanges aún — sin venta confirmada. Según Glassnode, el precio está justo bajo el coste medio de los tenedores ($49,525); soporte de largo plazo $46,441 y un muro comprador en $46.7K–48.0K (unos 1.08M BTC). El coste de los compradores recientes es $57,119 — en pérdida — y venden en los rebotes. Clústeres casi equilibrados: mayor trampa de largos $47.5K–47.75K ($2.53B est.), mayor trampa de cortos $49K–49.25K ($2.02B est.). Miedo y Codicia 13. Espera movimientos entre $47,500 y $49,700 hasta el acta del FOMC del miércoles (2:00 PM ET). Perder $47,500 → $46,441 → $44,425; cierre diario sobre $50,400 con entradas de ETF → $52,000–55,500. Veredicto: WAIT, espere confirmación.",
   "plain": "Más que adivinar la dirección, esperar entre $47,500 y $49,700 hasta que confirme — una visión cauta."
  },
  {
   "cls": "def",
   "tag": "Defensivo · Índice institucional",
   "date": "2026-12-29",
   "handle": "@xwincapital",
   "role": "",
   "summary": "El índice XWIN Capital (base 29 dic 04:00 KST, provisional) está en 35/100 — banda de ‘caída leve’ (20–39). La salida neta de exchanges del 27 (UTC) de 3,405.5 BTC es un apoyo, pero las órdenes spot de las últimas 24h se inclinan a la venta (delta tomador spot −3,558.8 BTC). La capitalización realizada cayó −6.6% en 30 días (mayor caída desde 2020) y las direcciones activas son 580,600 (−10.4%, mínimo de la serie desde 2020): uso y valor de capital se encogen a la vez. Miedo y Codicia 13 (antes 16); el interés abierto total de futuros bajó a $35.25B (−2.21%), con venta spot y recorte de posiciones a la vez. Los ETF imprimieron +$281.7M el 24 (IBIT +$135.7M, FBTC +$140.8M), pero las últimas cinco sesiones confirmadas suman solo +$20.2M y el 28 no había salido al corte. Strategy no compró nada del 21 al 27 y gastó unos $243M en recompras de preferentes. El bono a 10 años en 5.02–5.03% y el índice del dólar en 106.40 (+0.25%) suman presión. Una mejora: la oferta en ganancia subió de 42.4% a 51.0%.",
   "plain": "Una nota cauta de 35 puntos: el precio rebotó, pero la compra spot es débil y el uso de red se encoge — todavía no es para relajarse."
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
   "¿Cómo se calculan los porcentajes optimista, neutral y defensivo del pulso del mercado?",
   "Tomamos como muestra las 5 publicaciones públicas sobre dirección del mercado en X (Twitter) del 28–29 de diciembre de 2026 y las clasificamos en optimista 1 (20%), neutral·expectante 2 (40%), cauteloso·defensivo 2 (40%). Con solo 5 publicaciones (n=5) no hay representatividad estadística; es un indicador de referencia para leer el ánimo del mercado."
  ],
  [
   "¿Por qué subió o bajó Bitcoin hoy?",
   "Los $50,000 recuperados en Navidad se rompieron en tres horas, y de madrugada el ataque de EE. UU. a Cuba (mínimo $47,646, −6% frente al máximo navideño de $50,681) se sumó a la ley de restricciones a la exportación de chips de IA (Nasdaq −0.8%, capitalización cripto unos $43B menos en un día). El rebote salió del mínimo de $47,646: liquidación de largos de solo unos 328 BTC, salida neta de exchanges del 27 (UTC) de 3,405.5 BTC y ETF spot del 24 con +$281.7M. Miedo y Codicia 13 (miedo extremo), ETF 2026 acumulado −$7.4B, resistencia $48,900–49,140 y $50,000–50,350, soporte $48,000–48,150 y $47,350–47,650."
  ],
  [
   "¿Puedo decidir mis operaciones solo con el pulso del mercado?",
   "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — similitud de suelo (bottom.html), puntuación de sobrecalentamiento (peak.html) y posición del halving (halving.html). Esta página no es asesoramiento de inversión."
  ],
  [
   "¿Dónde puedo comprobar las cifras y declaraciones originales?",
   "El botón ‘Ver original en X’ de cada tarjeta lleva directo a la publicación. Las cifras son las mostradas en publicaciones públicas al corte del 2026-12-29 07:30 KST; precios y datos de flujo pueden cambiar después."
  ]
 ],
 "faq3_html": "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — <a href=\"/es/bottom.html\">similitud con el suelo</a>, <a href=\"/es/peak.html\">puntuación de sobrecalentamiento</a>, <a href=\"/es/halving.html\">posición del halving</a> — y esta página no es asesoramiento de inversión.",
 "disc_title": "Aviso al inversor · Fuentes",
 "disc": "Esta página es material informativo que resume 5 publicaciones públicas en X (Twitter) del 28–29 de diciembre de 2026 y no es asesoramiento de inversión ni recomendación de compra o venta. Una muestra de n=5 no tiene representatividad estadística. Abra el enlace <strong>Ver original en X</strong> de cada tarjeta para comprobar el texto y el contexto originales. Las cifras citadas corresponden a los valores mostrados en las publicaciones originales y pueden cambiar después. Los criptoactivos son activos de alto riesgo y puede perder todo el capital. <a href=\"/es/about.html#disclaimer\">Aviso legal completo</a>",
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
 "foot_bottom_l": "Fuentes del pulso del mercado: 5 publicaciones públicas en X del 28–29 de diciembre de 2026 (enlace original en cada tarjeta) · muestra n=5",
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
 "keywords": "比特币市场脉搏, 比特币情绪, 今天比特币为什么, X 推特观点, 比特币市场温度, 古巴空袭, AI芯片出口管制, 5万美元, Mt. Gox, 挖矿难度, 现货 ETF 净流出, FOMC 会议纪要, 清算簇, 恐惧与贪婪指数",
 "author": "Chiyong Kim | BT Cycle 运营者",
 "tw_title": "比特币市场脉搏：今天为什么动了？ | BT Cycle",
 "tw_desc": "比特币涨跌原因与投资者情绪，不用难词，用一张图和 3 句话轻松看懂的每日简报。",
 "art_headline": "今天比特币为什么动 — 从 5 条 X 观点看市场脉搏（2026-12-29）",
 "art_desc": "把 2026-12-28~29 在 X（推特）公开的 5 条观点分成乐观、中性、防御，并整理今日市场温度、涨跌原因和资金线索的市场情绪快照。",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-29",
 "h1": "今天的比特币，<span class=\"hl\">为什么</span>动了？",
 "lead": "我们把 2026-12-28~29 在 X（推特）公开的 5 条市场观点汇在一起，分成<strong>乐观、中性、防御</strong>。样本较小（n=5），请只作为感受市场气氛的参考。不熟悉的术语在下方<a class=\"pulse-term\" href=\"#easy-picture\">看图解说</a>里用一行说明。",
 "stamp1": "基准 2026-12-29 07:30 KST",
 "stamp2": "X 公开帖样本 n=5",
 "stamp3": "不是投资建议",
 "gauge_k": "今日市场温度",
 "gauge_verdict": "<span class=\"hl\">中性、防御各 40%</span> — 交出 5 万，仍在「等确认」",
 "gauge_n": "样本 n=5 · 2026-12-28~29",
 "gauge_aria": "市场观点温度计：乐观 1 条 20%，中性 2 条 40%，防御 2 条 40% — 中性和防御各 40% 持平",
 "gauge_read": "圣诞节夺回的 <strong>$50,000</strong> 只撑了三个小时。周日在盘中升到 <strong>$50,352</strong> 后，夜里因美国空袭古巴和对华 AI 芯片出口管制法案跌到 <strong>$47,646</strong>，06:00 KST 左右约 <strong>$48,640</strong>。乐观（20%）依据的是周期分析——<strong>按 2015 年以来的周期时钟，熊市已走完时长，期待 2027 年上涨</strong>；中性（40%）依据 Glassnode 的检查——<strong>圣诞反弹由现货和永续合约主动买单带动、ETF 净流出暂时停止，但网络活跃度处于观测最低</strong>——以及「<strong>因古巴空袭、芯片管制跌到 $47,646 后回到 $48,640</strong>」的每日简报；防御（40%）依据周度展望——<strong>两次冲击、Mt. Gox 转出 34,358 BTC、确认前先等待（WAIT）</strong>——以及 <strong>XWIN 指数 35/100（轻度下跌）</strong>。",
 "l_opt": "乐观",
 "l_neu": "中性",
 "l_def": "防御",
 "l_opt_n": "1 条",
 "l_neu_n": "2 条",
 "l_def_n": "2 条",
 "why_h": "今天为什么涨跌",
 "why_p": "上涨的理由 · 回落的理由 · 资金流向 — 用 3 张卡片说清。",
 "up_badge": "↑ 上涨的理由",
 "up_k": "从古巴空袭低点 $47,646 反弹",
 "up_num": "$48,640",
 "up_p": "12/28（周一）美东凌晨 2:08 古巴空袭报道约 30 分钟后，比特币跌到 <strong>$47,646</strong>，随后回到 $48,300 附近，06:00 KST 左右约 <strong class=\"nowrap\">$48,640</strong>。相对于跌幅，多头爆仓只有约 <strong>328 BTC</strong>，12/27（UTC）<a class=\"pulse-term\" href=\"#pulseGlossary\">交易所净流出</a>为 <strong class=\"nowrap\">3,405.5 BTC</strong>，卖压有所缓和。12/24 <a class=\"pulse-term\" href=\"#pulseGlossary\">现货 ETF</a> <strong class=\"nowrap\">+$281.7M</strong>，以及 Glassnode 所说的「圣诞反弹由现货与永续主动买单带动」也构成支撑。",
 "down_badge": "↓ 回落的理由",
 "down_k": "古巴空袭 + AI 芯片管制 — 三个小时失守 $50K",
 "down_num": "$47,646",
 "down_p": "比特币周日在<strong>$50,000</strong> 上方突破（盘中高点 <strong class=\"nowrap\">$50,352</strong>）仅三个小时就失守，夜里又因美国空袭古巴的消息跌到 <strong class=\"nowrap\">$47,646</strong>（较圣诞高点 <strong class=\"nowrap\">$50,681</strong> <strong class=\"nowrap\">−6%</strong>）。特朗普不签字而让对华 AI 芯片出口管制法案生效、周五起实施，纳指因此 <strong class=\"nowrap\">−0.8%</strong>，加密总市值一天缩水约 <strong class=\"nowrap\">$43B</strong>。圣诞前现货成交量比平时少 <strong class=\"nowrap\">18%</strong> 的薄盘加深了跌势，<a class=\"pulse-term\" href=\"#pulseGlossary\">恐惧与贪婪指数</a>为 <strong>13（极度恐惧）</strong>。美债 10 年期 5.02~5.03%、美元指数 106.40（+0.25%）以及 11 月<a class=\"pulse-term\" href=\"#pulseGlossary\">核心 PCE</a> +3.4% 也构成压力。上方阻力为 <strong>$48,900~49,140</strong>，其上 <strong>$50,000~50,350</strong>。",
 "flow_badge": "⇄ 资金流要点",
 "flow_k": "ETF 2026 年首次净流出 · Mt. Gox 34,358 BTC · 12/31 FOMC 纪要",
 "flow_num": "−$7.4B",
 "flow_p": "2026 年美国<a class=\"pulse-term\" href=\"#pulseGlossary\">现货 ETF</a> 截至 12/24 净流出 <strong class=\"nowrap\">−$7.4B</strong>，首次年度净流出几成定局（2024 年 +$35.2B，2025 年 +$21.3B）。最近一次数据是 12/24 的 <strong class=\"nowrap\">+$281.7M</strong>（IBIT +$135.7M、FBTC +$140.8M），但已确认的近 5 个交易日合计仅 <strong class=\"nowrap\">+$20.2M</strong>，12/28（周一）数据截至基准时刻尚未公布。最大企业买家 Strategy 在 12/21~27 一枚比特币也没买，而是用 <strong class=\"nowrap\">$242.6M</strong> 回购自家优先股（持有 855,000 BTC）。Mt. Gox 钱包半年后转出 <strong class=\"nowrap\">34,358 BTC</strong>（约 $1.66B），但尚未确认充值到交易所。期货总<a class=\"pulse-term\" href=\"#pulseGlossary\">未平仓合约</a>约 <strong class=\"nowrap\">720k BTC</strong>，24 小时 <strong class=\"nowrap\">−2.8%</strong>（圣诞节 790k）。最大<a class=\"pulse-term\" href=\"#pulseGlossary\">清算簇</a>势均力敌：下方多头 <strong>$47.5K~47.75K</strong>（估 $2.53B）对上方空头 <strong>$49K~49.25K</strong>（估 $2.02B）。下一个关口是 <strong>12/31 04:00 KST 的 FOMC 会议纪要</strong>和周五起实施的 AI 芯片出口管制。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日轻松图解",
 "easy_p": "先把难懂的数字放一放，先用<strong>一张图 + 大白话</strong>来看。",
 "easy_badge": "图表基准 2026-12-29 07:30 KST",
 "infog": {
  "kicker": "看图说比特币",
  "title": "又交出 5 万 — 今天看的 3 个数字",
  "sub": "把圣诞节夺回的 $50,000 又交了出去 — 用三个简单数字整理今天的局面。",
  "b1_h": "1. 价格：$50,352 → $47,646 → 现约 $48,640",
  "b1_note": "06:00 KST 左右约 $48,640（比周日 −3.1%）— 周日盘中最高 $50,352，夜里跌到 $47,646。",
  "lad_high_e": "↑ 天花板（周日高点）",
  "lad_high_v": "$50,352",
  "lad_now_e": "● 现在（06:00 KST）",
  "lad_now_v": "约 $48,640",
  "lad_low_e": "↓ 地板（古巴空袭低点）",
  "lad_low_v": "$47,646",
  "b1_aria": "天花板 $50,352 · 现在约 $48,640 · 地板 $47,646",
  "b1_key": "要点：收复 $48,900~49,140 就看到 $50,000~50,350；失守 $48,000~48,150 则打开 $47,350~47,650 → $47,500。",
  "b2_h": "2. 资金：下方多头清算比上方空头清算更厚",
  "b2_note": "最大清算簇：下方多头 $47.5K~47.75K（估 $2.53B）对上方空头 $49K~49.25K（估 $2.02B）。12/27（UTC）交易所净流出 3,405.5 BTC。",
  "m_have": "上方空头 $2.02B",
  "m_gap": "下方多头 $2.53B",
  "m_have_w": "44.4%",
  "m_gap_w": "55.6%",
  "m_aria": "清算簇：上方空头 2.02B 美元、下方多头 2.53B 美元 — 下方略大",
  "cap_left": "↑ 空头清算（上方 $49K~49.25K）",
  "cap_right": "↓ 多头清算（下方 $47.5K~47.75K）",
  "b3_h": "3. 事件：Strategy 暂停买入，Mt. Gox 转出 34,358 BTC",
  "b3_note": "Strategy 在 12/21~27 买入 0 枚比特币，用 $242.6M 回购优先股（持有 855,000 BTC）。Mt. Gox 半年后转出 34,358 BTC，尚未充值到交易所。",
  "d_plus_e": "12/24 单日 ETF（IBIT +$135.7M · FBTC +$140.8M）",
  "d_plus_v": "+$281.7M",
  "d_minus_e": "2026 年累计 ETF 净流出（Farside）",
  "d_minus_v": "−$7.4B",
  "d_aria": "12 月 24 日单日 ETF +281.7M 美元 · 2026 年累计 −7.4B 美元",
  "b4_h": "所以现在这样看",
  "c1_t": "上方：$48,900~49,140 → $50,000~50,350",
  "c1_d": "收复周日高点 $50,352 并在 $50,400 上方收盘，就打开 $52,000~55,500。",
  "c2_t": "下方：$48,000~48,150 → $47,500 → $46,441",
  "c2_d": "失守 $47,500 将依次看到 $46,441 → $44,425。$46.7K~48.0K 有约 1.08M BTC 的买盘墙。",
  "c3_t": "下一步：12/31 04:00 KST FOMC 纪要 · 周五 AI 芯片管制生效",
  "c3_d": "12/31（周四）年末收盘时关注 100 个月均线约 $50,100；12/28 的 ETF 数据和纪要基调是第一道考验。",
  "foot": "看图解说 · 不是投资建议 · 基准 2026-12-29 07:30 KST"
 },
 "figcap": "图 1. 交出 5 万当天的检查 — 现约<strong>$48,640</strong>，周日高点<strong>$50,352</strong> · 低点<strong>$47,646</strong> · 清算簇<strong>$2.02B vs $2.53B</strong> · 2026 ETF <strong>−$7.4B</strong>。数值基准 2026-12-29 07:30 KST。",
 "sum_k": "3 秒总结",
 "sum1_b": "圣诞 $50,352 → 古巴空袭跌到 $47,646 → 现约 $48,640。",
 "sum1_s": "收复 $48,900~49,140 看 $50,000~50,350，失守 $48,000~48,150 打开 $47,350~47,650 → $47,500。",
 "sum2_b": "清算簇下方多头 $2.53B、上方空头 $2.02B，下方更厚。",
 "sum2_s": "期货未平仓 720k BTC（−2.8%），交易所净流出 3,405.5 BTC，现货主动成交差额 −3,558.8 BTC。",
 "sum3_b": "Strategy 暂停买入，Mt. Gox 转出 34,358 BTC，2026 ETF −$7.4B。",
 "sum3_s": "恐惧与贪婪 13（极度恐惧），挖矿难度 −5.94%（2026 年 −14.6%，首次年度下降），FOMC 纪要 12/31 04:00 KST。",
 "gloss_title": "难懂的术语，一句话讲清",
 "gloss": [
  [
   "交易所净流出",
   "从交易所转出的币多于转入的币。被看作待卖供给在减少的信号"
  ],
  [
   "短期持有者（STH）",
   "最近才买比特币的人。亏损时卖得快，反弹时也倾向卖出"
  ],
  [
   "未平仓合约（期货·期权）",
   "还没结清的期货、期权合约总量。越大，价格波动越剧烈"
  ],
  [
   "已实现价格",
   "全部比特币的平均买入价。现价在其上方多数人盈利，下方则亏损"
  ],
  [
   "已实现市值",
   "按每枚币最后一次移动的价格给整个市场估值——缩小时说明留在市场里的「成本」在变小"
  ],
  [
   "活跃地址",
   "一天内发生过交易的比特币钱包数。少说明实际使用在减弱"
  ],
  [
   "清算簇",
   "加杠杆的人被强制平仓或回补的价格带。价格会被磁铁般吸过去"
  ],
  [
   "现货 ETF",
   "在证券账户里买的比特币产品。净流入＝钱进来，净流出＝钱出去"
  ],
  [
   "恐惧与贪婪指数（13）",
   "0~100 的市场情绪温度。13 是「极度恐惧」，非常害怕"
  ],
  [
   "挖矿难度",
   "挖比特币的难度。下降时矿工收益改善"
  ],
  [
   "核心 PCE",
   "剔除能源和食品的美国物价指标。反映基础通胀压力"
  ],
  [
   "FOMC 纪要",
   "美联储利率会议记录。判断利率方向的一条线索"
  ]
 ],
 "views_h": "人物与机构的 5 个观点",
 "views_p": "2026-12-28~29 X 公开帖要点 — 点每张卡片的<strong>查看 X 原文</strong>直接确认。",
 "views_badge": "n=5 样本",
 "plain": "简单来说",
 "src": "查看 X 原文 ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "乐观 · 周期理论",
   "date": "2026-12-29",
   "handle": "@RyptoCrypto",
   "role": "",
   "summary": "看 2015 年以来的周期，低点大约在减半前 510~540 天，高点在减半后 525~546 天。2024 年 4 月减半后的高点出现在第 534 天；一轮牛市从低点到高点约 1,060 天，熊市约一年。按这个时钟，本轮熊市已经走完时长。作者认为迟迟不涨是因为量子计算机恐惧把转折冻住了——那也是最后一次洗盘。但他自己提示：周期只是几次案例、不是定律，这次低点也还没确认。",
   "plain": "按过去周期的「时间表」，底部该出来了、2027 年该涨了。但那只是历史重演，不是保证。"
  },
  {
   "cls": "neu",
   "tag": "中性 · 链上简报",
   "date": "2026-12-29",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnode 的 BTC 市场脉搏摘要（12/28）：比特币圣诞节触及 <strong>$50,000</strong> 后，周一在 <strong>$48,000</strong> 附近交易。反弹由现货和永续合约的主动买单（taker）带动，现货 ETF 净流出暂时停止。但网络活跃度处于观测序列最低，资金仍在持续流出。",
   "plain": "价格在圣诞涨了，但实际使用和钱反而在减少——提醒还要看反弹是不是真的。"
  },
  {
   "cls": "neu",
   "tag": "中性 · 每日简报",
   "date": "2026-12-29",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "周日的 $50,000 突破只持续了三个小时：盘中升到 $50,352，下午失守，午夜前后回到 $48,300 附近。夜里美国空袭古巴报道约 30 分钟后跌到 $47,646，较圣诞高点 $50,681 低 6%。特朗普不签字让对华 AI 芯片出口管制法案生效、周五起实施，纳指跌 0.8%，加密市场一天损失约 $43B。圣诞前现货成交量比平时少 18% 的假日薄盘加深了跌幅。现在约 $48,640（比周日 −3.1%），恐惧与贪婪指数 13（极度恐惧）。Strategy 上周买入 0 枚比特币，用 $242.6M 回购优先股（持有 855,000 BTC）。期货未平仓约 720k BTC，24 小时 −2.8%（圣诞节 790k）；清算簇下方多头 $48,140，上方空头 $48,964、$49,138。阻力 $48,900~49,140 → $50,000~50,350，支撑 $48,000~48,150 → $47,350~47,650；12/31（周四）年末收盘时关注 100 个月均线约 $50,100。",
   "plain": "圣诞反弹三小时就结束，古巴空袭和芯片管制两个坏消息把它打到约 $48,600。连最大的企业买家上周也歇了。"
  },
  {
   "cls": "def",
   "tag": "防御 · 周度展望",
   "date": "2026-12-28",
   "handle": "@Munts001",
   "role": "",
   "summary": "12/28 周度展望：比特币两次没能守住 $50,000，现报 $48,337。①古巴空袭跌到 $47,646（多头爆仓约 328 BTC）后反弹；②Mt. Gox 钱包转出 34,358 BTC（约 $1.66B），其中 24,052 BTC 拆成 4 个约 6,000 BTC 的钱包，尚未充值到交易所，卖出未获确认。Glassnode 链上显示价格略低于持有者平均成本（$49,525），长期持有者支撑 $46,441，厚买盘墙在 $46.7K~48.0K（约 1.08M BTC）。近期买家的平均成本 $57,119，处于亏损，反弹就卖。清算簇势均力敌：下方多头陷阱 $47.5K~47.75K（估 $2.53B），上方空头陷阱 $49K~49.25K（估 $2.02B）。恐惧与贪婪 13。周三 FOMC 纪要（美东 2:00 PM）前预计在 $47,500~$49,700 震荡，失守 $47,500 → $46,441 → $44,425，若日线收在 $50,400 上方且 ETF 流入 → $52,000~55,500。结论是「确认前先等待（WAIT）」。",
   "plain": "与其猜方向，不如在 $47,500~$49,700 之间等到确认——谨慎的看法。"
  },
  {
   "cls": "def",
   "tag": "防御 · 机构指数",
   "date": "2026-12-29",
   "handle": "@xwincapital",
   "role": "",
   "summary": "XWIN 资本指数（12/29 04:00 KST 基准，暂定）为 <strong>35/100</strong>，属「轻度下跌」区间（20~39）。12/27（UTC）交易所净流出 3,405.5 BTC 是支撑，但近 24 小时现货订单卖盘占优（现货主动成交差额 −3,558.8 BTC）。已实现市值 30 日变化 −6.6%（2020 年以来最大降幅），活跃地址 580,600（−10.4%，2020 年以来观测序列最低）：网络使用和资本价值同时缩小。恐惧与贪婪 13（前值 16），期货总未平仓降至 $35.25B（−2.21%），现货卖出与减仓并存。ETF 12/24 为 +$281.7M（IBIT +$135.7M、FBTC +$140.8M），但已确认近 5 个交易日合计仅 +$20.2M，12/28 数据截至基准时刻尚未公布。Strategy 在 12/21~27 没有增持，约 $243M 用于回购优先股。美债 10 年期 5.02~5.03%、美元指数 106.40（+0.25%）也构成压力。不过盈利状态供给占比从 42.4% 升至 51.0%，有所改善。",
   "plain": "「价格反弹了，但现货买盘弱、网络使用也在减少，还不能放心」——35 分的谨慎评价。"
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
   "市场脉搏的乐观、中性、防御比例怎么算？",
   "以 2026-12-28~29 在 X（推特）公开的 5 条市场方向相关帖子为样本，分为乐观 1 条（20%）、中性·观望 2 条（40%）、谨慎·防御 2 条（40%）。样本只有 5 条（n=5），没有统计代表性，是感受市场气氛的参考指标。"
  ],
  [
   "今天比特币为什么涨跌？",
   "圣诞节夺回的 $50,000 突破三个小时就失守，夜里美国空袭古巴（盘中 $47,646，较圣诞高点 $50,681 低 6%）和对华 AI 芯片出口管制法案（纳指 −0.8%，加密总市值一天缩水约 $43B）叠加。反弹来自 $47,646 低点：多头爆仓仅约 328 BTC，12/27（UTC）交易所净流出 3,405.5 BTC，12/24 现货 ETF +$281.7M。恐惧与贪婪 13（极度恐惧），2026 年 ETF 累计 −$7.4B，阻力 $48,900~49,140 和 $50,000~50,350，支撑 $48,000~48,150 和 $47,350~47,650。"
  ],
  [
   "只看市场脉搏就能决定买卖吗？",
   "不行。市场脉搏是整理短期观点和新闻材料的参考资料。实际判断请结合 BT Cycle 的长期指标——低点相似度（bottom.html）、过热分数（peak.html）和减半位置（halving.html）一起交叉确认。本页不是投资建议。"
  ],
  [
   "引用的数字和发言在哪里看原文？",
   "每张观点卡片的「查看 X 原文」按钮可直接跳到该帖子。数字以 2026-12-29 07:30 KST 基准公开帖显示为准，之后价格和资金数据可能变化。"
  ]
 ],
 "faq3_html": "不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——<a href=\"/zh/bottom.html\">底部相似度</a>、<a href=\"/zh/peak.html\">过热分数</a>、<a href=\"/zh/halving.html\">减半位置</a>——一起交叉确认，本页不是投资建议。",
 "disc_title": "投资提示 · 来源声明",
 "disc": "本页是汇总 2026-12-28~29 在 X（推特）上公开的 5 条帖子的信息资料，不是投资建议，也不是买卖推荐。样本 n=5 没有统计代表性。请通过各观点卡片的<strong>查看 X 原文</strong>链接直接确认原文和语境。引用的数字以原帖显示的值为主，之后可能变化。加密资产属于可能损失全部本金的高风险资产。<a href=\"/zh/about.html#disclaimer\">完整免责声明</a>",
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
 "foot_bottom_l": "市场脉搏来源：2026-12-28~29 X 公开帖 5 条（各卡片原文链接）· 样本 n=5",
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
                "datePublished": "2026-12-29",
                "dateModified": "2026-12-29",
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
    """순수 HTML/CSS '5만 달러를 다시 내줬다 — 오늘 볼 숫자 세 가지' 인포그래픽 (6개국어 공통 구조, 2026-12-29)."""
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
<meta property="article:published_time" content="2026-12-29T07:30:00+09:00">
<meta property="article:modified_time" content="2026-12-29T07:30:00+09:00">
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
