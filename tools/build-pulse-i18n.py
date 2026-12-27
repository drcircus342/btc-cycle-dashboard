#!/usr/bin/env python3
"""시장 펄스(pulse.html) 5개 외국어판 생성기 (en·de·ja·es·zh) — 2026-12-28 갱신.

한국어 pulse.html(기준 2026-12-28 07:30 KST)의 구조·수치·X 원문 URL 5건·
기준 시각·면책 고지를 그대로 옮기고, '오늘의 쉬운 그림 해설'(5만 달러를 되찾았지만 — 오늘 볼 숫자 세 가지)은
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
    "https://x.com/x_MrXvn/status/2137053360444321968",
    "https://x.com/_thecontrolroom/status/2137296624393298048",
    "https://x.com/Munts001/status/2137256204082503967",
    "https://x.com/PatrickBTCNews/status/2137277306053828644",
    "https://x.com/xwinfinance/status/2137275726076498136",
]

# ---------------------------------------------------------------------------
# 언어별 문구
# ---------------------------------------------------------------------------
T = {}

T["en"] = {
 "title": "Why did Bitcoin move today? Market pulse at a glance | BT Cycle",
 "desc": "Today's reasons Bitcoin rose or fell, and investor sentiment — explained in one picture and 3 lines every morning. Optimistic 20% · Neutral 60% · Defensive 20%.",
 "keywords": "bitcoin market pulse, bitcoin sentiment, why did bitcoin move today, X twitter views, bitcoin market temperature, $50,000 reclaim, short squeeze, mining difficulty, option max pain, spot ETF net outflow, MVRV, SOPR, liquidation clusters, fear and greed index",
 "author": "Chiyong Kim | BT Cycle operator",
 "tw_title": "Bitcoin Market Pulse: why Bitcoin moved today | BT Cycle",
 "tw_desc": "Bitcoin's rise and fall reasons and investor sentiment, explained without jargon in one picture and 3 lines every morning.",
 "art_headline": "Why Bitcoin moved today — market pulse from 5 X views (2026-12-28)",
 "art_desc": "A market-sentiment snapshot that splits 5 public X (Twitter) views from Dec 27–28, 2026 into optimistic, neutral and defensive, with today's market temperature, reasons for the move and flow points.",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-28",
 "h1": "Today’s Bitcoin: <span class=\"hl\">why</span> did it move?",
 "lead": "We gathered 5 public market views posted on X (Twitter) on Dec 27–28, 2026 and split them into <strong>optimistic, neutral and defensive</strong>. The sample is small (n=5), so please read it only as a reference for the mood. Unfamiliar terms are explained in one line in the <a class=\"pulse-term\" href=\"#easy-picture\">easy picture guide</a> below.",
 "stamp1": "As of 2026-12-28 07:30 KST",
 "stamp2": "X public posts sample n=5",
 "stamp3": "Not investment advice",
 "gauge_k": "Today’s market temperature",
 "gauge_verdict": "<span class=\"hl\">Neutral 60%</span> — $50K is back, but it still needs confirmation",
 "gauge_n": "Sample n=5 · Dec 27–28, 2026",
 "gauge_aria": "Market view thermometer: optimistic 1 post 20%, neutral 3 posts 60%, defensive 1 post 20% — neutral dominates at 60%",
 "gauge_read": "Bitcoin slipped toward $49,200 over the weekend and then climbed back above $50,000 (Sunday high $50,419; about $49,650 around 07:00 KST). Optimistic (20%) points to call options outnumbering puts 1.21 to 1 in the options market and the Jan–Jun max pain ladder rising from $47K to $52K, $55K and $60K; Neutral (60%) points to “the bounce is real but a trend reversal still needs confirmation” (weekly RSI 32), on-chain readings such as MVRV 0.996 and aSOPR 0.987, and briefings saying spot was quiet while futures did the buying; Defensive (20%) points to the XWIN index at 29/100 (moderately bearish) and Binance’s estimated leverage ratio of 0.235, the highest since 2022.",
 "l_opt": "Optimistic",
 "l_neu": "Neutral",
 "l_def": "Defensive",
 "l_opt_n": "1 post",
 "l_neu_n": "3 posts",
 "l_def_n": "1 post",
 "why_h": "Why it rose and fell today",
 "why_p": "The reasons it rose, the reasons it gave back, and flows — in three cards.",
 "up_badge": "↑ Why it rose",
 "up_k": "Weekend short squeeze + mining difficulty −5.94%",
 "up_num": "$50,419",
 "up_p": "Bitcoin, which reached about $50,700 on Sat Dec 26 and slipped to $49,200–49,350 on Sun Dec 27, climbed back above $50,000 (Sunday high $50,419). Mining <a class=\"pulse-term\" href=\"#pulseGlossary\">difficulty</a> fell 5.94% this week (a second straight cut), improving miner margins, and in thin holiday order books short liquidations were pulled toward the $50.5K–$51.5K zone above. A <strong>+$281.7M</strong> spot ETF day on Dec 24 also supported price.",
 "down_badge": "↓ Why it gave back",
 "down_k": "Spot stayed quiet; futures did the buying",
 "down_num": "$52,100",
 "down_p": "This week’s rise was driven by futures buying, not spot. As of Dec 27 spot taker selling was −$16.34M versus futures +$134.51M, and the Coinbase premium, a gauge of US spot demand, widened to −0.08%. Overhead resistance sits at $50,350–50,760 and then $51,150–52,100 (the average cost of all coins, the <a class=\"pulse-term\" href=\"#pulseGlossary\">realized price</a>). Around 07:00 KST it was near $49,647 (+0.9% in 24h), giving back $50,000. <a class=\"pulse-term\" href=\"#pulseGlossary\">Fear &amp; Greed</a> is 16 (extreme fear), and price is about −43% on the year and 60% below the $126K record.",
 "flow_badge": "⇄ Flow point",
 "flow_k": "ETFs reopen Dec 28 (Mon) · short vs long liquidations $508M vs $499M",
 "flow_num": "+$281.7M",
 "flow_p": "The last US spot ETF print was <strong>+$281.7M</strong> on Dec 24 (FBTC +$140.8M, IBIT +$135.7M), the biggest since Dec 8 — but the holiday-shortened week netted only +$7.6M and the 2026 total is <strong>−$7.45B</strong>, all but clinching the first losing year. Fresh prints resume as US markets reopen on <strong>Monday, Dec 28</strong>. <a class=\"pulse-term\" href=\"#pulseGlossary\">Open interest</a> is $36.7B (+2%) and Binance’s estimated leverage ratio is 0.235, the highest since 2022. Within 10% of price, <a class=\"pulse-term\" href=\"#pulseGlossary\">liquidation clusters</a> are balanced: $508M in shorts above versus $499M in longs below (largest pockets: $51,500 shorts $35.1M; $48,100 longs $37M). Next macro test: FOMC minutes at 04:00 KST on Dec 31, with November core PCE at +3.4% (US inflation excluding food and energy).",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Today’s easy picture guide",
 "easy_p": "Put the hard numbers down for a moment and look first at <strong>one picture + plain words</strong>.",
 "easy_badge": "Picture as of 2026-12-28 07:30 KST",
 "infog": {
  "kicker": "Bitcoin in plain words",
  "title": "Back above $50,000 — three numbers to watch today",
  "sub": "Bitcoin slid to $49,200 over the weekend and climbed back above $50,000 — here is where it stands in three simple numbers.",
  "b1_h": "1. Price: $50,000 is back; the ceiling is $52,100",
  "b1_note": "Around 07:00 KST it trades near $49,647 (+0.9% in 24h) after a Sunday high of $50,419.",
  "lad_high_e": "↑ Ceiling (average cost of all coins)",
  "lad_high_v": "$52,100",
  "lad_now_e": "● Now (07:00 KST)",
  "lad_now_v": "about $49,650",
  "lad_low_e": "↓ First support (Dec 27 low)",
  "lad_low_v": "$49,200",
  "b1_aria": "Ceiling $52,100 · now about $49,650 · first support $49,200",
  "b1_key": "Key point: hold $50,350–50,760 and $51,150–52,100 comes back into view; lose $49,200 and $48,750–48,900, then $48,100, open up.",
  "b2_h": "2. Flows: spot is quiet, futures did the buying",
  "b2_note": "On Dec 27 spot taker selling was −$16.3M versus futures taker buying of +$134.5M. Within 10% of price, liquidations are nearly even: $508M in shorts above, $499M in longs below.",
  "m_have": "Shorts above $508M",
  "m_gap": "Longs below $499M",
  "m_have_w": "50.5%",
  "m_gap_w": "49.5%",
  "m_aria": "Liquidation clusters within 10%: $508M in shorts above and $499M in longs below — nearly even",
  "cap_left": "↑ Short liquidations (above $50.5K–51.5K)",
  "cap_right": "↓ Long liquidations (below $48.1K–49.3K)",
  "b3_h": "3. ETFs reopen today; 2026 is the first net-outflow year",
  "b3_note": "A $281.7M day on Dec 24 was a bright spot, but the 2026 total is −$7.45B — all but confirming the first annual net outflow.",
  "d_plus_e": "Dec 24 ETF, one day (FBTC +$140.8M · IBIT +$135.7M)",
  "d_plus_v": "+$281.7M",
  "d_minus_e": "2026 cumulative ETF net flow (Farside)",
  "d_minus_v": "−$7.45B",
  "d_aria": "Dec 24 one-day ETF +$281.7M · 2026 cumulative −$7.45B",
  "b4_h": "So here's how to read it now",
  "c1_t": "Up: $50,350–50,760 → $51,150–52,100",
  "c1_d": "The average cost of all coins ($52,100) is the next wall. Whether today’s weekly close (09:00 KST) holds above $50,000 is the first gate.",
  "c2_t": "Down: $49,100–49,660 → $48,750–48,900 → $48,100",
  "c2_d": "Holiday order books are thin. Below $49,400, long liquidations can fire from $49.0K–49.3K down to $48.6K.",
  "c3_t": "Next: ETFs reopen Dec 28 (Mon) · FOMC minutes 04:00 KST Dec 31",
  "c3_d": "Whether ETF money returns after the holiday, and the tone of the minutes, are the first tests.",
  "foot": "Plain-language infographic · Not investment advice · As of 2026-12-28 07:30 KST"
 },
 "figcap": "Figure 1. $50K reclaim check — about <strong>$49,650</strong> now, ceiling <strong>$52,100</strong> · first support <strong>$49,200</strong> · liquidation clusters <strong>$508M vs $499M</strong> · 2026 ETFs <strong>−$7.45B</strong>. Figures as of 2026-12-28 07:30 KST.",
 "sum_k": "3-second summary",
 "sum1_b": "Weekend $49,200 → back above $50,000, now about $49,650.",
 "sum1_s": "Hold $50,350–50,760 and $51,150–52,100 comes into view; lose $49,200 and $48,750–48,900, then $48,100, open up.",
 "sum2_b": "Futures led the rise; spot stayed quiet.",
 "sum2_s": "Spot taker selling −$16.3M vs futures +$134.5M, Coinbase premium −0.08%. Shorts above $508M vs longs below $499M.",
 "sum3_b": "ETFs printed +$281.7M on Dec 24; 2026 total −$7.45B. Markets reopen Dec 28 (Mon).",
 "sum3_s": "Mining difficulty −5.94% (second cut in a row), Fear &amp; Greed 16 (extreme fear), about −43% on the year.",
 "gloss_title": "Hard terms, one line each",
 "gloss": [
  [
   "Short-term holder (STH)",
   "Someone who bought recently. They react fast and sell when they are in a loss"
  ],
  [
   "Call / Put",
   "Call = a bet that price goes up · Put = a bet that price goes down"
  ],
  [
   "Max pain",
   "The price at which option sellers lose the least at expiry. Prices are said to be pulled toward it"
  ],
  [
   "Options open interest",
   "The total of options contracts not yet expired. More of it means bigger swings around expiry"
  ],
  [
   "MVRV",
   "Price divided by the average cost of all holders. Below 1 means coins were mostly bought cheaper than now"
  ],
  [
   "SOPR (aSOPR)",
   "Whether coins sold today went for more than their purchase price. Below 1 means sold at a loss"
  ],
  [
   "Liquidation cluster",
   "Price levels where leveraged traders get force-closed. Price is drawn to these like a magnet"
  ],
  [
   "Leverage ratio",
   "How much borrowed betting sits against the coins kept on an exchange. Higher means bigger swings"
  ],
  [
   "Realized price",
   "The average cost of all bitcoins. Above it most holders are in profit, below it in loss"
  ],
  [
   "Spot ETF",
   "A Bitcoin product bought through a brokerage account. Net inflow = money coming in, net outflow = money leaving"
  ],
  [
   "Fear &amp; Greed (16)",
   "A 0–100 mood gauge. 16 is “extreme fear” — a very scared market"
  ],
  [
   "Mining difficulty",
   "How hard it is to mine Bitcoin. When it falls, miners earn more"
  ]
 ],
 "views_h": "5 views from people and institutions",
 "views_p": "Key points from public X posts of Dec 27–28, 2026 — open <strong>View original on X</strong> on each card to check directly.",
 "views_badge": "n=5 sample",
 "plain": "In plain words",
 "src": "View original on X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistic · Options",
   "date": "2026-12-27",
   "handle": "@x_MrXvn",
   "role": "",
   "summary": "After the big Dec 25 options expiry settled, smart-money positioning tilted to the upside in longer maturities. As of Dec 26, Bitcoin options open interest across five venues was $21.2B (about 433K BTC), with calls outnumbering puts 1.21 to 1 (put/call 0.83). The 30-day DVOL volatility index cooled to 62.2, below its 67.5 average, and the expiry-by-expiry max pain ladder climbs from $47K (Jan 1) to $52K (Jan 29), $55K (Mar 26) and $60K (Jun 25). The biggest whale strikes are Sep 2027 $70K calls ($359.0M) against $48K puts ($335.3M). Still, short-dated gravity sits at $47K–$48.5K into New Year's Day, so the dip may be tested first.",
   "plain": "In options, bets on $52K · $55K · $60K later in the year are growing. But short-dated options into year-end still point at $47K–$48.5K."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Technical",
   "date": "2026-12-28",
   "handle": "@_thecontrolroom",
   "role": "",
   "summary": "A check that the weekly chart is bouncing while the monthly and yearly charts are still badly damaged. On Dec 27 Bitcoin was near $50.25K, up 8.27% on the developing week, with weekly RSI around 32.05 — barely above the 30 oversold line. December is still −15.61% after a slide to $40,869, the year is −42.59%, monthly RSI is 39.20 and yearly RSI 59.34. If buyers defend $48,220, clear $50,653 and hold a retest, the chart looks at $51K–$57K and then $59,547. Lose $48,220 and the path is $46,407 → $44,474 → $40,869. “The bounce is real. A lasting trend reversal still needs confirmation.”",
   "plain": "The bounce to $50.25K is real, but on the month and year the damage is still big — too early to call it a trend reversal."
  },
  {
   "cls": "neu",
   "tag": "Neutral · On-chain check",
   "date": "2026-12-28",
   "handle": "@Munts001",
   "role": "",
   "summary": "In the Dec 27 evening check Bitcoin was $50,193 (+1.13%), day high $50,436. Glassnode on-chain readings: MVRV 0.996 (price right at the holders' average cost of about $49.5K), aSOPR 0.987 (coins moving at a small loss), exchange netflow +605 BTC. About 4.17K BTC ($208M) moved into Coinbase (possible sell supply, not proof), while Metaplanet received 2,272 BTC ($112M). The liquidation map shows the biggest clusters at $50.5K–50.75K for shorts ($2.37B) and $49.0K–49.25K for longs ($2.30B); funding is flat and open interest $36.7B (+2%). Hold above $50.2K and shorts can be squeezed toward $50.5K–51.3K; lose $49.4K and longs at $49.0K–49.25K, then $48.6K, get liquidated.",
   "plain": "Price is sitting right on the average purchase price, so it has not picked a direction yet — neutral ground."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Weekly briefing",
   "date": "2026-12-28",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "A recap of the week. Bitcoin opened Monday down 4.5% at $44.7K, jumped about 9% to $49.5K in under three hours on a short squeeze in thin books on Tuesday, dipped to $46.1K on Wednesday's hot core PCE print of 3.4% (US inflation excluding food and energy), reached $49,926 on Christmas Eve's six-month extension of the US–China trade truce and, after the Christmas Day options expiry settled at $49,697, pushed through $50K to $50,681. On Sunday a 5.94% mining difficulty cut helped it back above $50,000, near $50,200 (up about 7% on the week). But futures did most of the buying while spot stayed quiet, and Fear &amp; Greed is only 16 (extreme fear). Resistance $50,350–50,760 then $51,150–52,100; support $49,100–49,660 then $48,750–48,900. Leverage is rebuilding, with two-thirds of nearby liquidation levels sitting as longs below price.",
   "plain": "It travelled from $44.7K to $50.7K this week and is back above $50K — but the buying came from futures while spot is still quiet."
  },
  {
   "cls": "def",
   "tag": "Defensive · Institution index",
   "date": "2026-12-28",
   "handle": "@xwinfinance",
   "role": "",
   "summary": "The XWIN Capital Index for Dec 28 is 29/100 (previous day 30), “moderately bearish”, citing a widening gap between spot and derivatives demand even as price recovers. Bitcoin recovered to $50,173, but spot taker volume delta was −$16.34M against futures +$134.51M — futures led the rebound — and the Coinbase premium widened back to −0.08%. Open interest is about $37.26B (+3.01%) and Binance's estimated leverage ratio is 0.235, the highest since 2022. Realized price is $49,477 (−6.7% over 30 days), short-term holder SOPR 1.0098 versus long-term holder SOPR 0.7432, exchange netflow +605 BTC. Of 15 CryptoQuant indicators XWIN tracks, 11 are bearish, 4 neutral and none bullish. Next tests: ETF flows after US markets reopen on Dec 28, and the FOMC minutes at 04:00 KST on Dec 31 (US 10-year yield 5.03%, November core PCE 3.4%).",
   "plain": "Price is up, but spot demand is weak and futures borrowing is rising again — a 'moderately bearish' read that the trend has not turned yet."
  }
 ],
 "cross_h": "Short-term views are noise — judge with the long-term indicators",
 "cross_lead": "Today’s X views are <strong>optimistic 20% · neutral 60% · defensive 20%</strong> — neutral is the majority. Cross-check where we stand on BT Cycle’s three long-term indicators.",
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
   "We sampled the 5 public posts about market direction on X (Twitter) from Dec 27–28, 2026, and classified them as optimistic 1 (20%), neutral·watching 3 (60%), cautious·defensive 1 (20%). With only 5 posts (n=5), there is no statistical representativeness; it is a reference indicator for reading the market mood."
  ],
  [
   "Why did Bitcoin rise or fall today?",
   "The supports were the climb back above $50,000 from about $49,200 over the weekend, a 5.94% mining difficulty cut (a second straight fall) and short liquidations in thin holiday books around $50.5K–$51.5K. On the other side, the rise was led by futures (+$134.51M) rather than spot (−$16.34M), price eased back to about $49,647 (+0.9% in 24h) by 07:00 KST, and resistance sits at $50,350–50,760 and $51,150–52,100 (the average cost of all coins, about $52,100). Fear &amp; Greed is 16 (extreme fear, up from 15), and US spot Bitcoin ETFs are at −$7.45B for 2026, on track for their first annual net outflow."
  ],
  [
   "Can I decide to trade based on the market pulse alone?",
   "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — bottom similarity (bottom.html), overheat score (peak.html) and halving position (halving.html). This page is not investment advice."
  ],
  [
   "Where can I check the original source of the figures and quotes?",
   "Each view card’s ‘View original on X’ button takes you straight to that X post. The figures are the values shown in public posts as of 07:30 KST on 2026-12-28; prices and flow indicators may change afterwards."
  ]
 ],
 "faq3_html": "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — <a href=\"/en/bottom.html\">bottom similarity</a>, <a href=\"/en/peak.html\">overheat score</a> and <a href=\"/en/halving.html\">halving position</a>. This page is not investment advice.",
 "disc_title": "Investor notice · Sources",
 "disc": "This page is information summarising 5 posts publicly available on X (Twitter) on Dec 27–28, 2026 and is not investment advice nor a recommendation to buy or sell. A sample of n=5 has no statistical representativeness. Open the <strong>View original on X</strong> link on each view card to check the original text and context. Quoted figures are as shown in the original posts and may change afterwards. Crypto assets are high-risk and you can lose your entire principal. <a href=\"/en/about.html#disclaimer\">Full disclaimer</a>",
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
 "foot_bottom_l": "Market pulse sources: 5 public X posts of Dec 27–28, 2026 (original link on each card) · sample n=5",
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
 "desc": "Die Gründe für Bitcoins Tagesbewegung und die Anlegerstimmung — jeden Morgen in einem Bild und 3 Zeilen einfach erklärt. Optimistisch 20% · Neutral 60% · Defensiv 20%.",
 "keywords": "bitcoin marktpuls, bitcoin stimmung, warum bewegte sich bitcoin heute, X twitter stimmen, bitcoin markttemperatur, $50,000 zurückerobert, short squeeze, mining schwierigkeit, max pain, spot etf abflüsse, MVRV, SOPR, liquidationscluster, fear and greed index",
 "author": "Chiyong Kim | Betreiber von BT Cycle",
 "tw_title": "Bitcoin-Marktpuls: Warum Bitcoin heute bewegte | BT Cycle",
 "tw_desc": "Gründe für Bitcoins Anstieg und Rückfall und die Anlegerstimmung, ohne Fachjargon in einem Bild und 3 Zeilen erklärt.",
 "art_headline": "Warum sich Bitcoin heute bewegte — Marktpuls aus 5 X-Stimmen (2026-12-28)",
 "art_desc": "Ein Stimmungsbild, das 5 öffentliche X-Posts (Twitter) vom 27.–28.12.2026 in optimistisch, neutral und defensiv aufteilt — mit heutiger Markttemperatur, Gründen für die Bewegung und Kapitalfluss-Punkten.",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-28",
 "h1": "Bitcoin heute: <span class=\"hl\">Warum</span> bewegte er sich?",
 "lead": "Wir haben 5 öffentliche Marktstimmen gesammelt, die am 27.–28.12.2026 auf X (Twitter) veröffentlicht wurden, und sie in <strong>optimistisch, neutral und defensiv</strong> eingeteilt. Die Stichprobe ist klein (n=5) — bitte nur als Stimmungsanzeiger lesen. Unbekannte Begriffe werden unten im <a class=\"pulse-term\" href=\"#easy-picture\">einfachen Erklär-Bild</a> in einer Zeile erklärt.",
 "stamp1": "Stand 2026-12-28 07:30 KST",
 "stamp2": "Öffentliche X-Posts, Stichprobe n=5",
 "stamp3": "Keine Anlageberatung",
 "gauge_k": "Heutige Markttemperatur",
 "gauge_verdict": "<span class=\"hl\">Neutral 60%</span> — $50K ist zurück, braucht aber noch Bestätigung",
 "gauge_n": "Stichprobe n=5 · 27.–28.12.2026",
 "gauge_aria": "Marktstimmungs-Thermometer: optimistisch 1 Post 20%, neutral 3 Posts 60%, defensiv 1 Post 20% — neutral überwiegt mit 60%",
 "gauge_read": "Über das Wochenende rutschte Bitcoin bis etwa $49,200 und kletterte dann wieder über $50,000 (Sonntagshoch $50,419; gegen 07:00 KST rund $49,650). Optimistisch (20%) verweist auf Call-Optionen, die im Optionsmarkt die Puts 1.21 zu 1 überwiegen, und auf die Max-Pain-Leiter von Jan bis Jun, die von $47K auf $52K, $55K und $60K steigt; Neutral (60%) auf „die Erholung ist echt, eine Trendwende braucht aber noch Bestätigung“ (Wochen-RSI 32), On-Chain-Werte wie MVRV 0.996 und aSOPR 0.987 sowie Briefings, dass Spot ruhig blieb, während Futures kauften; Defensiv (20%) auf den XWIN-Index mit 29/100 (mäßig bärisch) und Binances geschätzte Hebelquote von 0.235, den höchsten Wert seit 2022.",
 "l_opt": "Optimistisch",
 "l_neu": "Neutral",
 "l_def": "Defensiv",
 "l_opt_n": "1 Post",
 "l_neu_n": "3 Posts",
 "l_def_n": "1 Post",
 "why_h": "Warum stieg und fiel es heute",
 "why_p": "Gründe für den Anstieg · Gründe für den Rückzug · Kapitalfluss — in drei Karten.",
 "up_badge": "↑ Grund für den Anstieg",
 "up_k": "Wochenend-Short-Squeeze + Mining-Schwierigkeit −5.94%",
 "up_num": "$50,419",
 "up_p": "Bitcoin, am Sa. 26.12. bei rund $50,700 und am So. 27.12. auf $49,200–49,350 abgerutscht, kletterte wieder über $50,000 (Sonntagshoch $50,419). Die <a class=\"pulse-term\" href=\"#pulseGlossary\">Mining-Schwierigkeit</a> sank diese Woche um 5.94% (zweiter Rückgang in Folge), was die Miner-Margen verbessert, und in den dünnen Feiertags-Orderbüchern wurden Short-Liquidationen in die Zone $50.5K–$51.5K darüber gezogen. Ein Spot-ETF-Tag von <strong>+$281.7M</strong> am 24.12. stützte ebenfalls.",
 "down_badge": "↓ Grund für den Rückzug",
 "down_k": "Spot blieb ruhig; Futures kauften",
 "down_num": "$52,100",
 "down_p": "Der Anstieg dieser Woche kam von Futures-Käufen, nicht vom Spot. Am 27.12. stand aggressiver Spot-Verkauf bei −$16.34M gegenüber Futures +$134.51M, und die Coinbase-Prämie als Maß der US-Spotnachfrage weitete sich auf −0.08% aus. Der Widerstand liegt bei $50,350–50,760 und darüber bei $51,150–52,100 (der durchschnittliche Kaufpreis aller Coins, der <a class=\"pulse-term\" href=\"#pulseGlossary\">realisierte Preis</a>). Gegen 07:00 KST lag der Kurs bei rund $49,647 (+0.9% in 24h) und gab $50,000 wieder ab. <a class=\"pulse-term\" href=\"#pulseGlossary\">Fear &amp; Greed</a> steht bei 16 (extreme Angst), das Jahr liegt bei etwa −43% und der Kurs 60% unter dem Rekord von $126K.",
 "flow_badge": "⇄ Kapitalfluss",
 "flow_k": "ETFs starten 28.12. (Mo) · Short- vs. Long-Liquidationen $508M vs. $499M",
 "flow_num": "+$281.7M",
 "flow_p": "Die letzte US-Spot-ETF-Zahl war <strong>+$281.7M</strong> am 24.12. (FBTC +$140.8M, IBIT +$135.7M), der höchste Wert seit dem 8.12. — doch die verkürzte Feiertagswoche brachte netto nur +$7.6M, und das Jahr 2026 steht bei <strong>−$7.45B</strong>, womit das erste Verlustjahr praktisch feststeht. Neue Zahlen kommen, wenn die US-Märkte am <strong>Montag, 28.12.</strong> wieder öffnen. Das <a class=\"pulse-term\" href=\"#pulseGlossary\">Open Interest</a> liegt bei $36.7B (+2%) und Binances geschätzte Hebelquote bei 0.235, dem höchsten Wert seit 2022. Innerhalb von 10% um den Kurs sind die <a class=\"pulse-term\" href=\"#pulseGlossary\">Liquidationscluster</a> ausgeglichen: $508M Shorts oben gegen $499M Longs unten (größte Cluster: $51,500 Shorts $35.1M; $48,100 Longs $37M). Nächster Makro-Test: FOMC-Protokoll am 31.12. um 04:00 KST, mit Kern-PCE im November bei +3.4% (US-Inflation ohne Nahrungsmittel und Energie).",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Heutige Bild-Erklärung — ganz einfach",
 "easy_p": "Die schwierigen Zahlen kurz beiseitelegen und zuerst <strong>ein Bild + einfache Worte</strong> ansehen.",
 "easy_badge": "Bildstand 2026-12-28 07:30 KST",
 "infog": {
  "kicker": "Bitcoin einfach erklärt",
  "title": "Wieder über $50,000 — drei Zahlen für heute",
  "sub": "Bitcoin rutschte am Wochenende bis $49,200 und kletterte wieder über $50,000 — hier der Stand in drei einfachen Zahlen.",
  "b1_h": "1. Preis: $50,000 ist zurück, die Decke liegt bei $52,100",
  "b1_note": "Gegen 07:00 KST rund $49,647 (+0.9% in 24h) nach einem Sonntagshoch von $50,419.",
  "lad_high_e": "↑ Decke (Ø-Kaufpreis aller Coins)",
  "lad_high_v": "$52,100",
  "lad_now_e": "● Jetzt (07:00 KST)",
  "lad_now_v": "rund $49,650",
  "lad_low_e": "↓ Erste Unterstützung (Tief 27.12.)",
  "lad_low_v": "$49,200",
  "b1_aria": "Decke $52,100 · jetzt rund $49,650 · erste Unterstützung $49,200",
  "b1_key": "Kernpunkt: Hält $50,350–50,760, rückt $51,150–52,100 wieder ins Bild; fällt $49,200, öffnen sich $48,750–48,900 und dann $48,100.",
  "b2_h": "2. Fluss: Spot ist ruhig, Futures haben gekauft",
  "b2_note": "Am 27.12. aggressiver Spot-Verkauf −$16.3M gegen Futures-Käufe +$134.5M. Innerhalb von 10% um den Kurs sind die Liquidationen fast gleich: $508M Shorts oben, $499M Longs unten.",
  "m_have": "Shorts oben $508M",
  "m_gap": "Longs unten $499M",
  "m_have_w": "50.5%",
  "m_gap_w": "49.5%",
  "m_aria": "Liquidationscluster innerhalb 10%: $508M Shorts oben, $499M Longs unten — fast ausgeglichen",
  "cap_left": "↑ Short-Liquidationen (über $50.5K–51.5K)",
  "cap_right": "↓ Long-Liquidationen (unter $48.1K–49.3K)",
  "b3_h": "3. ETFs öffnen heute; 2026 ist das erste Abflussjahr",
  "b3_note": "Ein Tag mit $281.7M am 24.12. war ein Lichtblick, doch 2026 steht bei −$7.45B — der erste Jahres-Nettoabfluss ist so gut wie bestätigt.",
  "d_plus_e": "ETF am 24.12., ein Tag (FBTC +$140.8M · IBIT +$135.7M)",
  "d_plus_v": "+$281.7M",
  "d_minus_e": "ETF-Nettofluss 2026 kumuliert (Farside)",
  "d_minus_v": "−$7.45B",
  "d_aria": "ETF am 24.12. +$281.7M · 2026 kumuliert −$7.45B",
  "b4_h": "So liest man das jetzt",
  "c1_t": "Oben: $50,350–50,760 → $51,150–52,100",
  "c1_d": "Der Ø-Kaufpreis aller Coins ($52,100) ist die nächste Wand. Ob der heutige Wochenschluss (09:00 KST) über $50,000 bleibt, ist das erste Tor.",
  "c2_t": "Unten: $49,100–49,660 → $48,750–48,900 → $48,100",
  "c2_d": "In den Feiertagen sind die Orderbücher dünn. Unter $49,400 können Long-Liquidationen von $49.0K–49.3K bis $48.6K feuern.",
  "c3_t": "Nächstes: ETFs wieder 28.12. (Mo) · FOMC-Protokoll 31.12. 04:00 KST",
  "c3_d": "Ob ETF-Geld nach den Feiertagen zurückkommt und welchen Ton das Protokoll hat, sind die ersten Tests.",
  "foot": "Einfaches Erklär-Bild · Keine Anlageberatung · Stand 2026-12-28 07:30 KST"
 },
 "figcap": "Abbildung 1. $50K-Rückeroberung im Check — aktuell rund <strong>$49,650</strong>, Decke <strong>$52,100</strong> · erste Unterstützung <strong>$49,200</strong> · Liquidationscluster <strong>$508M vs. $499M</strong> · ETFs 2026 <strong>−$7.45B</strong>. Zahlen mit Stand 2026-12-28 07:30 KST.",
 "sum_k": "3-Sekunden-Zusammenfassung",
 "sum1_b": "Wochenende $49,200 → wieder über $50,000, jetzt rund $49,650.",
 "sum1_s": "Hält $50,350–50,760, rückt $51,150–52,100 ins Bild; fällt $49,200, öffnen sich $48,750–48,900 und dann $48,100.",
 "sum2_b": "Futures haben den Anstieg getragen, Spot blieb ruhig.",
 "sum2_s": "Spot-Verkauf −$16.3M vs. Futures +$134.5M, Coinbase-Prämie −0.08%. Shorts oben $508M vs. Longs unten $499M.",
 "sum3_b": "ETFs am 24.12. +$281.7M; 2026 kumuliert −$7.45B. Märkte öffnen am 28.12. (Mo).",
 "sum3_s": "Mining-Schwierigkeit −5.94% (zweiter Rückgang in Folge), Fear &amp; Greed 16 (extreme Angst), rund −43% im Jahr.",
 "gloss_title": "Schwierige Begriffe, in einer Zeile einfach",
 "gloss": [
  [
   "Kurzfrist-Halter (STH)",
   "Wer erst kürzlich gekauft hat. Sie reagieren schnell und verkaufen, wenn sie im Minus sind"
  ],
  [
   "Call / Put",
   "Call = Wette auf steigenden Kurs · Put = Wette auf fallenden Kurs"
  ],
  [
   "Max Pain",
   "Der Preis, bei dem Optionsverkäufer zum Verfall am wenigsten verlieren. Der Kurs wird dorthin gezogen, so die Rede"
  ],
  [
   "Options-Open-Interest",
   "Gesamtzahl der noch nicht abgelaufenen Optionskontrakte. Mehr davon heißt größere Schwankungen zum Verfall"
  ],
  [
   "MVRV",
   "Kurs geteilt durch den Ø-Kaufpreis aller Halter. Unter 1 heißt: meist billiger gekauft als heute"
  ],
  [
   "SOPR (aSOPR)",
   "Ob heute verkaufte Coins teurer waren als ihr Kaufpreis. Unter 1 heißt Verkauf mit Verlust"
  ],
  [
   "Liquidationscluster",
   "Kurszonen, in denen gehebelte Trader zwangsgeschlossen werden. Der Kurs wird wie von einem Magneten angezogen"
  ],
  [
   "Hebelquote",
   "Wie viele Kreditwetten gegen die auf der Börse gelagerten Coins stehen. Höher heißt stärkere Schwankungen"
  ],
  [
   "Realisierter Preis",
   "Der Ø-Kaufpreis aller Bitcoins. Darüber sind die meisten Halter im Plus, darunter im Minus"
  ],
  [
   "Spot-ETF",
   "Ein Bitcoin-Produkt, gekauft über ein Broker-Konto. Nettozufluss = Geld kommt, Nettoabfluss = Geld geht"
  ],
  [
   "Fear &amp; Greed (16)",
   "Ein Stimmungsthermometer von 0–100. 16 ist „extreme Angst“ — ein sehr verunsicherter Markt"
  ],
  [
   "Mining-Schwierigkeit",
   "Wie schwer es ist, Bitcoin zu schürfen. Fällt sie, verdienen Miner mehr"
  ]
 ],
 "views_h": "5 Stimmen von Personen und Institutionen",
 "views_p": "Kernpunkte öffentlicher X-Posts vom 27.–28.12.2026 — öffnen Sie <strong>Original auf X ansehen</strong> auf jeder Karte, um direkt nachzulesen.",
 "views_badge": "n=5 Stichprobe",
 "plain": "Einfach gesagt",
 "src": "Original auf X ansehen ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistisch · Optionen",
   "date": "2026-12-27",
   "handle": "@x_MrXvn",
   "role": "",
   "summary": "Nach dem großen Optionsverfall vom 25.12. hat sich die Positionierung des Smart Money in längeren Laufzeiten nach oben geneigt. Am 26.12. lag das Open Interest der Bitcoin-Optionen über fünf Börsen bei $21.2B (rund 433K BTC), mit 1.21 zu 1 mehr Calls als Puts (Put/Call 0.83). Der 30-Tage-Volatilitätsindex DVOL kühlte auf 62.2 ab, unter seinen Schnitt von 67.5, und die Max-Pain-Leiter steigt je Verfall von $47K (1.1.) auf $52K (29.1.), $55K (26.3.) und $60K (25.6.). Die größten Wal-Strikes sind Sep-2027-Calls bei $70K ($359.0M) gegen $48K-Puts ($335.3M). Kurzfristig liegt die Schwerkraft bis Neujahr aber bei $47K–$48.5K — ein Test nach unten ist also zuerst möglich.",
   "plain": "Im Optionsmarkt wachsen Wetten auf $52K · $55K · $60K im späteren Jahr. Kurzfristige Optionen bis Jahresende zeigen aber noch auf $47K–$48.5K."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Technik",
   "date": "2026-12-28",
   "handle": "@_thecontrolroom",
   "role": "",
   "summary": "Ein Check: Der Wochenchart prallt ab, Monats- und Jahreschart sind aber noch schwer beschädigt. Am 27.12. lag Bitcoin bei rund $50.25K, +8.27% in der laufenden Woche, der Wochen-RSI bei etwa 32.05 — knapp über der Überverkauft-Linie von 30. Der Dezember steht nach einem Rutsch auf $40,869 noch bei −15.61%, das Jahr bei −42.59%, Monats-RSI 39.20, Jahres-RSI 59.34. Verteidigen Käufer $48,220, überschreiten $50,653 und halten einen Retest, warten $51K–$57K und dann $59,547. Fällt $48,220, folgt der Weg $46,407 → $44,474 → $40,869. „Die Erholung ist echt. Eine nachhaltige Trendwende braucht noch Bestätigung.“",
   "plain": "Die Erholung auf $50.25K ist echt, aber auf Monats- und Jahressicht ist der Schaden groß — eine Trendwende ist noch zu früh auszurufen."
  },
  {
   "cls": "neu",
   "tag": "Neutral · On-Chain-Check",
   "date": "2026-12-28",
   "handle": "@Munts001",
   "role": "",
   "summary": "Im Abendcheck vom 27.12. stand Bitcoin bei $50,193 (+1.13%), Tageshoch $50,436. Glassnode on-chain: MVRV 0.996 (Kurs direkt am Ø-Kaufpreis der Halter von etwa $49.5K), aSOPR 0.987 (Coins bewegen sich mit kleinem Verlust), Börsen-Nettozufluss +605 BTC. Rund 4.17K BTC ($208M) gingen an Coinbase (mögliches Verkaufsangebot, kein Beweis), Metaplanet erhielt 2,272 BTC ($112M). Die Liquidationskarte zeigt die größten Cluster bei $50.5K–50.75K für Shorts ($2.37B) und $49.0K–49.25K für Longs ($2.30B); Funding ist flach, Open Interest $36.7B (+2%). Über $50.2K können Shorts bis $50.5K–51.3K gesqueezt werden; unter $49.4K drohen Long-Liquidationen bei $49.0K–49.25K und dann $48.6K.",
   "plain": "Der Kurs sitzt genau auf dem Durchschnittskaufpreis — der Markt hat noch keine Richtung gewählt, neutrale Zone."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Wochen-Briefing",
   "date": "2026-12-28",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "Ein Rückblick auf die Woche. Bitcoin eröffnete den Montag −4.5% bei $44.7K, sprang am Dienstag in dünnen Orderbüchern per Short-Squeeze in unter drei Stunden um rund 9% auf $49.5K, fiel am Mittwoch nach dem heißen Kern-PCE-Wert von 3.4% (US-Inflation ohne Nahrungsmittel und Energie) auf $46.1K, erreichte am Heiligabend mit der sechsmonatigen Verlängerung des US-China-Handelsabkommens $49,926 und schob sich nach dem Optionsverfall am Weihnachtstag ($49,697) über $50K auf $50,681. Am Sonntag half ein Minen-Schwierigkeitsrückgang von 5.94% zurück über $50,000, auf rund $50,200 (+7% in der Woche). Doch Futures kauften den Großteil, während Spot ruhig blieb, und Fear &amp; Greed steht nur bei 16 (extreme Angst). Widerstand $50,350–50,760, dann $51,150–52,100; Unterstützung $49,100–49,660, dann $48,750–48,900. Der Hebel wächst wieder, zwei Drittel der nahen Liquidationslevel liegen als Longs unter dem Kurs.",
   "plain": "Diese Woche ging es von $44.7K bis $50.7K und wieder über $50K — gekauft haben aber Futures, während Spot ruhig blieb."
  },
  {
   "cls": "def",
   "tag": "Defensiv · Institutsindex",
   "date": "2026-12-28",
   "handle": "@xwinfinance",
   "role": "",
   "summary": "Der XWIN Capital Index für den 28.12. liegt bei 29/100 (Vortag 30), „mäßig bärisch“: Trotz Preiserholung wächst die Kluft zwischen Spot- und Derivatenachfrage. Bitcoin erholte sich auf $50,173, doch das Spot-Taker-Delta war −$16.34M gegen Futures +$134.51M — Futures trugen den Anstieg — und die Coinbase-Prämie weitete sich wieder auf −0.08% aus. Open Interest etwa $37.26B (+3.01%), Binances geschätzte Hebelquote 0.235 (höchster Wert seit 2022). Realisierter Preis $49,477 (−6.7% in 30 Tagen), Kurzfrist-Halter-SOPR 1.0098 gegen Langfrist-Halter-SOPR 0.7432, Börsen-Nettozufluss +605 BTC. Von 15 CryptoQuant-Indikatoren sind 11 bärisch, 4 neutral, keiner bullish. Nächste Prüfungen: ETF-Flüsse nach dem US-Börsenstart am 28.12. und das FOMC-Protokoll am 31.12. um 04:00 KST (US-Zehnejährige 5.03%, Kern-PCE November 3.4%).",
   "plain": "Der Kurs steigt, aber die Spotnachfrage ist schwach und der Futures-Hebel wächst wieder — „mäßig bärisch“ heißt: die Trendwende ist noch nicht bestätigt."
  }
 ],
 "cross_h": "Kurzfristige Stimmen sind Lärm — urteilen Sie mit den Langfrist-Indikatoren",
 "cross_lead": "Die heutigen X-Stimmen sind <strong>optimistisch 20% · neutral 60% · defensiv 20%</strong> — neutral hat die Mehrheit. Prüfen Sie unsere Position mit den drei Langfrist-Indikatoren von BT Cycle.",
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
   "Wie werden die Prozentwerte optimistisch, neutral und defensiv im Marktpuls berechnet?",
   "Wir haben die 5 öffentlichen Posts zur Marktrichtung auf X (Twitter) vom 27.–28.12.2026 als Stichprobe genommen und als optimistisch 1 (20%), neutral·abwartend 3 (60%), vorsichtig·defensiv 1 (20%) eingestuft. Mit nur 5 Posts (n=5) gibt es keine statistische Repräsentativität; der Wert ist ein Referenzindikator für die Marktstimmung."
  ],
  [
   "Warum stieg oder fiel Bitcoin heute?",
   "Stützen waren der Rückanstieg über $50,000 von etwa $49,200 aus dem Wochenende, ein Minen-Schwierigkeitsrückgang von 5.94% (zweiter Rückgang in Folge) und Short-Liquidationen in dünnen Feiertagsbüchern um $50.5K–$51.5K. Dagegen wurde der Anstieg von Futures (+$134.51M) statt Spot (−$16.34M) getragen, der Kurs gab bis 07:00 KST wieder auf rund $49,647 (+0.9% in 24h) nach, und der Widerstand liegt bei $50,350–50,760 sowie $51,150–52,100 (Ø-Kaufpreis aller Coins, etwa $52,100). Fear &amp; Greed steht bei 16 (extreme Angst, von 15), und US-Spot-Bitcoin-ETFs stehen 2026 bei −$7.45B — auf Kurs zum ersten Jahres-Nettoabfluss."
  ],
  [
   "Kann ich allein anhand des Marktpulses handeln?",
   "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist Referenzmaterial. Prüfen Sie Ihre eigentliche Entscheidung zusammen mit den Langfrist-Indikatoren von BT Cycle — Bodensimilarität (bottom.html), Überhitzungsscore (peak.html) und Halving-Position (halving.html). Diese Seite ist keine Anlageberatung."
  ],
  [
   "Wo kann ich die Originalquellen der Zahlen und Aussagen prüfen?",
   "Die Schaltfläche „Original auf X ansehen“ auf jeder Karte führt direkt zum jeweiligen X-Post. Die Zahlen sind die in öffentlichen Posts angezeigten Werte mit Stand 07:30 KST am 2026-12-28; Preise und Kapitalflussdaten können sich danach ändern."
  ]
 ],
 "faq3_html": "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche Entscheidung mit den Langfrist-Indikatoren von BT Cycle — <a href=\"/de/bottom.html\">Bodenähnlichkeit</a>, <a href=\"/de/peak.html\">Überhitzungs-Score</a>, <a href=\"/de/halving.html\">Halving-Position</a> — gegenprüfen. Diese Seite ist keine Anlageberatung.",
 "disc_title": "Anlegerhinweis · Quellenangabe",
 "disc": "Diese Seite fasst 5 am 27.–28.12.2026 auf X (Twitter) öffentlich verfügbare Posts zusammen und ist keine Anlageberatung oder Kauf-/Verkaufsempfehlung. Eine Stichprobe von n=5 hat keine statistische Repräsentativität. Öffnen Sie den Link <strong>Original auf X ansehen</strong> auf jeder Karte, um Originaltext und Kontext zu prüfen. Zitierte Zahlen entsprechen den Originalposts und können sich ändern. Krypto-Assets sind hochriskant; ein Totalverlust ist möglich. <a href=\"/de/about.html#disclaimer\">Vollständiger Haftungsausschluss</a>",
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
 "foot_bottom_l": "Marktpuls-Quellen: 5 öffentliche X-Posts vom 27.–28.12.2026 (Original-Link auf jeder Karte) · Stichprobe n=5",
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
 "desc": "今日ビットコインが上がった・下がった理由と投資家心理を、図と3行でやさしく解説する毎朝のブリーフィング。楽観 20%・中立 60%・防御 20%。",
 "keywords": "ビットコイン 市場パルス, ビットコイン 心理, 今日のビットコイン 理由, X ツイッター 見方, ビットコイン 市場温度, 5万ドル 回復, ショートスクイーズ, マイニング難易度, マックスペイン, 現物ETF 純流出, MVRV, SOPR, 清算クラスター, 恐怖貪欲指数",
 "author": "Chiyong Kim | BT Cycle 運営者",
 "tw_title": "ビットコイン市場パルス：今日なぜ動いた？ | BT Cycle",
 "tw_desc": "ビットコイン上昇・下落の理由と投資家心理を、むずかしい言葉なしで図と3行でやさしく見る毎朝のブリーフィングです。",
 "art_headline": "今日のビットコインはなぜ動いたか — Xの見方5件から見る市場パルス（2026-12-28）",
 "art_desc": "2026-12-27~28のX（Twitter）公開投稿5件を楽観・中立・防御に分け、今日の市場温度と上がった・下がった理由、需給のポイントをまとめた市場心理スナップショット。",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-28",
 "h1": "今日のビットコイン、<span class=\"hl\">なぜ</span>動いた？",
 "lead": "X（Twitter）に2026-12-27~28に公開された市場の見方5件を集め、<strong>楽観・中立・防御</strong>に分けました。件数が少ない（n=5）ので、雰囲気を読む参考としてだけ見てください。初めての用語は下の<a class=\"pulse-term\" href=\"#easy-picture\">やさしい図解</a>で一行にまとめています。",
 "stamp1": "基準 2026-12-28 07:30 KST",
 "stamp2": "X 公開投稿サンプル n=5",
 "stamp3": "投資助言ではありません",
 "gauge_k": "今日の市場温度",
 "gauge_verdict": "<span class=\"hl\">中立が60%</span> — 5万ドルは取り戻したが、確認が必要な場面",
 "gauge_n": "サンプル n=5 · 2026-12-27~28",
 "gauge_aria": "市場の見方の温度計：楽観1件20%、中立3件60%、防御1件20% — 中立が60%で多数",
 "gauge_read": "週末にビットコインは$49,200付近まで下がったあと、再び$50,000を回復しました（日曜高値$50,419、07:00 KST時点で約$49,650）。楽観（20%）は<strong>オプション市場で長めのコールがプットを1.21対1で上回り</strong>、1〜6月のマックスペインが$47K→$52K→$55K→$60Kへ切り上がる点に、中立（60%）は「<strong>反発は本物だが、トレンド転換の確認はまだ</strong>」（週足RSI 32）、<strong>MVRV 0.996・aSOPR 0.987</strong>といったオンチェーン指標、「現物は静かで先物が引っ張った」というブリーフィングに、防御（20%）は<strong>XWIN指数29/100（中程度の弱気）</strong>と<strong>バイナンスの推定レバレッジ比率0.235（2022年以来の高さ）</strong>に立っています。",
 "l_opt": "楽観",
 "l_neu": "中立",
 "l_def": "防御",
 "l_opt_n": "1件",
 "l_neu_n": "3件",
 "l_def_n": "1件",
 "why_h": "今日なぜ上がった・下がった",
 "why_p": "上がった材料 · 戻された材料 · 需給 — 3枚でまとめました。",
 "up_badge": "↑ 上がった理由",
 "up_k": "週末のショートスクイーズ＋マイニング難易度 −5.94%",
 "up_num": "$50,419",
 "up_p": "12/26（土）に$50,700付近まで上がり、12/27（日）に$49,200〜49,350まで下がったビットコインが、再び$50,000を回復しました（日曜高値$50,419）。今週<a class=\"pulse-term\" href=\"#pulseGlossary\">マイニング難易度</a>が5.94%下がり（2回連続の低下）、採掘者の採算が改善。祝日の薄い板の中で、上側のショート清算ゾーン（$50.5K〜$51.5K）が引き寄せられました。12/24の<a class=\"pulse-term\" href=\"#pulseGlossary\">現物ETF</a> +$281.7Mも支えでした。",
 "down_badge": "↓ 戻された理由",
 "down_k": "現物は静か、先物が引っ張った",
 "down_num": "$52,100",
 "down_p": "今週の上昇を引っ張ったのは現物ではなく先物の買いでした。12/27時点で現物の成行売りは−$16.34M、先物は+$134.51Mで、米国の現物需要を示すコインベースプレミアムは−0.08%に広がりました。上は$50,350〜50,760、その上$51,150〜52,100（全保有者の平均取得価格、いわゆる<a class=\"pulse-term\" href=\"#pulseGlossary\">実現価格</a>）が抵抗で、07:00 KST時点で約$49,647（24時間+0.9%）と$50,000を再び下回りました。<a class=\"pulse-term\" href=\"#pulseGlossary\">恐怖貪欲指数</a>は16（極度の恐怖）、年間では約−43%で$126Kの最高値より60%低い水準です。",
 "flow_badge": "⇄ 需給ポイント",
 "flow_k": "12/28（月）ETF再開 · 上下的清算 $508M vs $499M",
 "flow_num": "+$281.7M",
 "flow_p": "直近の米国現物ETFは12/24の<strong>+$281.7M</strong>（FBTC +$140.8M・IBIT +$135.7M）で12/8以来の大きさでしたが、休場で短くなった週の純流入は+$7.6Mにとどまり、2026年の累計は<strong>−$7.45B</strong>で初の年間純流出がほぼ確実です。米国市場が再開する<strong>12/28（月）</strong>から新しい数字が出ます。<a class=\"pulse-term\" href=\"#pulseGlossary\">未決済建玉</a>は$36.7B（+2%）、バイナンスの推定レバレッジ比率は0.235で2022年以来の高さ。価格の10%以内の<a class=\"pulse-term\" href=\"#pulseGlossary\">清算クラスター</a>は上側ショート$508M・下側ロング$499Mで拮抗しています（最大は$51,500ショート$35.1M・$48,100ロング$37M）。次のマクロ関門は12/31 04:00 KSTのFOMC議事要旨と、11月のコアPCE +3.4%（エネルギーと食料を除く米国の物価指標）です。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日のやさしい図解",
 "easy_p": "難しい数字はいったん脇に置いて、<strong>図1枚＋やさしい言葉</strong>で先に見ます。",
 "easy_badge": "図の基準 2026-12-28 07:30 KST",
 "infog": {
  "kicker": "やさしいビットコイン図解",
  "title": "5万ドルを回復 — 今日見る3つの数字",
  "sub": "週末に$49,200まで下がったあと再び$50,000を回復したビットコイン — 今日の見どころを3つの数字で整理しました。",
  "b1_h": "1. 価格：$50,000は回復、天井は$52,100",
  "b1_note": "07:00 KST時点で約$49,647（24時間+0.9%）— 日曜には$50,419まで上がりました。",
  "lad_high_e": "↑ 天井（全保有者の平均取得価格）",
  "lad_high_v": "$52,100",
  "lad_now_e": "● 現在（07:00 KST）",
  "lad_now_v": "約$49,650",
  "lad_low_e": "↓ 最初の支持（12/27安値）",
  "lad_low_v": "$49,200",
  "b1_aria": "天井$52,100 · 現在約$49,650 · 最初の支持$49,200",
  "b1_key": "ポイント：$50,350〜50,760を守れば$51,150〜52,100が再び視野に、$49,200を割ると$48,750〜48,900、次に$48,100が開きます。",
  "b2_h": "2. 需給：現物は静か、先物が引っ張った",
  "b2_note": "12/27の現物成行売り−$16.3Mに対し先物の成行買い+$134.5M。10%以内の清算は上側ショート$508M・下側ロング$499Mでほぼ半々です。",
  "m_have": "上側ショート $508M",
  "m_gap": "下側ロング $499M",
  "m_have_w": "50.5%",
  "m_gap_w": "49.5%",
  "m_aria": "10%以内の清算クラスター：上側ショート508Mドル、下側ロング499Mドルでほぼ半々",
  "cap_left": "↑ ショート清算（上 $50.5K〜51.5K）",
  "cap_right": "↓ ロング清算（下 $48.1K〜49.3K）",
  "b3_h": "3. ETFは今日再開、2026年は初の純流出",
  "b3_note": "12/24の1日+$281.7Mは明るい材料でしたが、2026年の累計は−$7.45Bで初の年間純流出がほぼ確定です。",
  "d_plus_e": "12/24の1日ETF（FBTC +$140.8M · IBIT +$135.7M）",
  "d_plus_v": "+$281.7M",
  "d_minus_e": "2026年のETF累計純流出入（Farside）",
  "d_minus_v": "−$7.45B",
  "d_aria": "12月24日の1日ETF +281.7Mドル · 2026年累計 −7.45Bドル",
  "b4_h": "今はこう見る",
  "c1_t": "上：$50,350〜50,760 → $51,150〜52,100",
  "c1_d": "全保有者の平均取得価格（$52,100）が次の壁。今日09:00 KSTの週足終値が$50,000より上かが最初の関門です。",
  "c2_t": "下：$49,100〜49,660 → $48,750〜48,900 → $48,100",
  "c2_d": "祝日は板が薄いです。$49,400を割ると$49.0K〜49.3K、続いて$48.6Kでロング清算が起きえます。",
  "c3_t": "次：12/28（月）ETF再開 · 12/31 04:00 KST FOMC議事要旨",
  "c3_d": "休場明けにETF資金が戻るか、議事要旨の雰囲気が最初の試金石です。",
  "foot": "やさしい図解 · 投資助言ではありません · 2026-12-28 07:30 KST基準"
 },
 "figcap": "図1. 5万ドル回復の点検 — 現在約<strong>$49,650</strong>、天井<strong>$52,100</strong> · 最初の支持<strong>$49,200</strong> · 上下的清算クラスター<strong>$508M vs $499M</strong> · 2026年ETF <strong>−$7.45B</strong>。数値は2026-12-28 07:30 KST基準です。",
 "sum_k": "3秒まとめ",
 "sum1_b": "週末$49,200 → 再び$50,000台へ、現在約$49,650。",
 "sum1_s": "$50,350〜50,760を守れば$51,150〜52,100、$49,200を割ると$48,750〜48,900、次に$48,100が開きます。",
 "sum2_b": "上げたのは先物、静かなのは現物。",
 "sum2_s": "現物成行売り−$16.3M vs 先物+$134.5M、コインベースプレミアム−0.08%。上側ショート$508M・下側ロング$499M。",
 "sum3_b": "ETFは12/24 +$281.7M、2026年累計−$7.45B。12/28（月）再開。",
 "sum3_s": "マイニング難易度−5.94%（2回連続）、恐怖貪欲指数16（極度の恐怖）、年間約−43%。",
 "gloss_title": "難しい用語を一行でやさしく",
 "gloss": [
  [
   "短期保有者（STH）",
   "最近買った人。損が出ると早く売る傾向があります"
  ],
  [
   "コール / プット",
   "コール＝「上がる」に賭けるもの · プット＝「下がる」に賭けるもの"
  ],
  [
   "マックスペイン",
   "オプション満期時に売り手の損が最も小さくなる価格。価格がそこへ引き寄せられると言われます"
  ],
  [
   "オプション未決済建玉",
   "満期前のオプション契約の総量。多いほど満期に価格が揺れやすくなります"
  ],
  [
   "MVRV",
   "現在価格 ÷ 全保有者の平均取得価格。1を下回ると平均より安く買っている状態です"
  ],
  [
   "SOPR（aSOPR）",
   "その日売られたコインが買値より高く売れたか。1を下回ると損切りして売ったという意味"
  ],
  [
   "清算クラスター",
   "レバレッジをかけた人が強制的に売買される価格帯。価格が磁石のように引き寄せられます"
  ],
  [
   "レバレッジ比率",
   "取引所に預けたコインに対して借りて張った賭けの大きさ。高いほど値動きが荒くなります"
  ],
  [
   "実現価格",
   "全ビットコインの平均取得価格。その上なら多くの人が利益、下なら損失の領域です"
  ],
  [
   "現物ETF",
   "証券口座で買うビットコイン商品。純流入＝お金が入る、純流出＝お金が出る"
  ],
  [
   "恐怖貪欲指数（16）",
   "0〜100の市場感情の温度計。16は「極度の恐怖」でとても怖がっている状態"
  ],
  [
   "マイニング難易度",
   "ビットコインを掘る難しさ。下がると採掘者の収益が改善します"
  ]
 ],
 "views_h": "人物・機関の見方 5",
 "views_p": "2026-12-27~28 X公開投稿の要旨 — 各カードの<strong>Xの原文を見る</strong>から直接確認してください。",
 "views_badge": "n=5 サンプル",
 "plain": "やさしく言うと",
 "src": "Xの原文を見る ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "楽観 · オプション",
   "date": "2026-12-27",
   "handle": "@x_MrXvn",
   "role": "",
   "summary": "12/25の大きなオプション満期の精算後、スマートマネーのポジションがより長い満期で上向きに傾きました。12/26時点でビットコインのオプション未決済建玉は5取引所合計で$21.2B（約43.3万BTC）、コールがプットを1.21対1で上回っています（プット/コール0.83）。30日ボラティリティ指数DVOLは62.2と30日平均67.5を下回り落ち着き、満期別マックスペインは1/1 $47K → 1/29 $52K → 3/26 $55K → 6/25 $60Kと上に上がります。最大のクジラの建玉も2027年9月の$70Kコール（$359.0M）に対し$48Kプット（$335.3M）です。ただし年末の短期満期の重心は$47K〜$48.5Kにあり、1月初旬までは下を先に試す可能性があります。",
   "plain": "オプション市場では、長く見れば$52K・$55K・$60Kに賭ける動きが増えています。ただ年末の短期オプションはまだ$47K〜$48.5Kを指しています。"
  },
  {
   "cls": "neu",
   "tag": "中立 · テクニカル",
   "date": "2026-12-28",
   "handle": "@_thecontrolroom",
   "role": "",
   "summary": "週足は反発しているが、月足・年足はまだ大きく傷んでいるという点検です。12/27時点でビットコインは約$50.25K、進行中の週で+8.27%、週足RSIは約32.05で売られ過ぎの目安30をわずかに上回ります。12月は$40,869まで下げたあと−15.61%、年は−42.59%で、月足RSI 39.20、年足RSI 59.34。買い手が$48,220を守り、$50,653を上抜けて戻りを耐えれば$51K〜$57K、次に$59,547が見えます。逆に$48,220を割ると$46,407 → $44,474 → $40,869の順です。「反発は本物だが、持続的なトレンド転換にはまだ確認が必要」という判断です。",
   "plain": "$50.25Kまでの反発は本物ですが、月・年で見ると傷は大きく、トレンド転換と呼ぶにはまだ早いという意味です。"
  },
  {
   "cls": "neu",
   "tag": "中立 · オンチェーン点検",
   "date": "2026-12-28",
   "handle": "@Munts001",
   "role": "",
   "summary": "12/27夜の点検でビットコインは$50,193（+1.13%）、日中高値$50,436。グラスノードのオンチェーンはMVRV 0.996（価格が保有者の平均取得価格約$49.5Kにぴったり）、aSOPR 0.987（コインが小さな損失で移動）、取引所純流入+605 BTC。約4.17K BTC（$208M）がコインベースへ入り（売り物の可能性、断定はできません）、メタプラネットは2,272 BTC（$112M）を受け取りました。清算マップは上側ショート$50.5K〜50.75K（$2.37B）、下側ロング$49.0K〜49.25K（$2.30B）が最大で、ファンディングは横ばい、未決済建玉は$36.7B（+2%）。$50.2Kを守れば$50.5K〜51.3Kのショートスクイーズ、$49.4Kを割れば$49.0K〜49.25K、続いて$48.6Kのロング清算です。",
   "plain": "価格がちょうど平均取得価格に座っているので、上にも下にも方向が決まっていない中立の位置です。"
  },
  {
   "cls": "neu",
   "tag": "中立 · 週間ブリーフィング",
   "date": "2026-12-28",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "1週間のまとめです。月曜に−4.5%（$44.7K）で始まったビットコインは、火曜に薄い板の中でショートスクイーズにより3時間足らずで約9%上がって$49.5K、水曜はコアPCE 3.4%（エネルギーと食料を除く米国物価指標）のショックで$46.1Kまで下げ、クリスマスイブに米中貿易休戦の6か月延長で$49,926、クリスマスのオプション満期精算（$49,697）のあと$50,681まで上昇しました。日曜にはマイニング難易度5.94%低下をきっかけに再び$50,000台を回復し約$50,200（週間+7%）。ただし買いは先物が主導し現物は静かで、恐怖貪欲指数は16（極度の恐怖）です。抵抗$50,350〜50,760 → $51,150〜52,100、支持$49,100〜49,660 → $48,750〜48,900。レバレッジが再び積み上がり、近くの清算レベルの3分の2が価格の下のロングに集中しています。",
   "plain": "今週は$44.7Kから$50.7Kまで動いて$50K台に戻りました。ただし買う力は先物からで、現物はまだ静かです。"
  },
  {
   "cls": "def",
   "tag": "防御 · 機関指数",
   "date": "2026-12-28",
   "handle": "@xwinfinance",
   "role": "",
   "summary": "XWINキャピタル指数（12/28）は29/100（前日30）で「中程度の弱気」。価格は回復しても現物とデリバティブの需要の乖離が広がっているという診断です。ビットコインは$50,173まで回復しましたが、現物の成行売りは−$16.34M、先物は+$134.51Mで先物が反発を主導し、コインベースプレミアムは−0.08%に再び広がりました。未決済建玉は約$37.26B（+3.01%）、バイナンス推定レバレッジ比率は0.235で2022年以来の高さ。実現価格は$49,477（30日−6.7%）、短期保有者SOPR 1.0098 vs 長期保有者SOPR 0.7432、取引所純流入+605 BTC。XWINが見るCryptoQuant指標15のうち11が弱気、4が中立、強気は0です。次の関門は12/28の米国市場再開後のETF資金と、12/31 04:00 KSTのFOMC議事要旨（米10年債5.03%、11月コアPCE 3.4%）。",
   "plain": "価格は上がりましたが現物の買いは弱く、先物の借りが再び増えています。「まだトレンドは転換していない」という中程度の弱気評価です。"
  }
 ],
 "cross_h": "短期の見方はノイズ、判断は長期指標と一緒に",
 "cross_lead": "今日のXの見方は<strong>楽観20% · 中立60% · 防御20%</strong>で、中立が多数です。BT Cycleの長期指標3種で今の位置をクロスチェックしてください。",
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
   "市場パルスの楽観・中立・防御の割合はどう計算していますか？",
   "2026-12-27~28にX（Twitter）で公開された市場方向に関する投稿5件をサンプルとし、楽観1件（20%）、中立・様子見3件（60%）、慎重・防御1件（20%）に分類しました。サンプルが5件（n=5）だけなので統計的な代表性はなく、市場の雰囲気を読むための参考指標です。"
  ],
  [
   "今日ビットコインが上がった・下がった理由は？",
   "支えは、週末に約$49,200まで下げたあと$50,000を回復したこと、マイニング難易度が5.94%下がったこと（2回連続）、祝日の薄い板で$50.5K〜$51.5Kのショート清算が起きたことです。一方で上昇を主導したのは現物（−$16.34M）ではなく先物（+$134.51M）で、07:00 KST時点で約$49,647（24時間+0.9%）と$50,000を再び下回りました。抵抗は$50,350〜50,760、その上$51,150〜52,100（全保有者の平均取得価格、約$52,100）です。恐怖貪欲指数は16（極度の恐怖、前日15）、2026年の米国現物ビットコインETFは−$7.45Bで初の年間純流出が確実視されています。"
  ],
  [
   "市場パルスだけを見て売買を判断してもいいですか？",
   "いいえ。市場パルスは短期的な見方とニュース材料を整理した参考資料です。実際の判断はBT Cycleの長期指標である底値類似度（bottom.html）、過熱スコア（peak.html）、半減期の位置（halving.html）と合わせてクロスチェックしてください。このページは投資助言ではありません。"
  ],
  [
   "引用した数値や発言の原文はどこで確認できますか？",
   "各見方カードの「Xの原文を見る」ボタンから該当するX投稿へ直接移動できます。数値は2026-12-28 07:30 KST時点で公開投稿に表示された値であり、その後の価格・需給指標は変わり得ます。"
  ]
 ],
 "faq3_html": "いいえ。市場パルスは短期の見方とニュース材料をまとめた参考資料です。実際の判断はBT Cycleの長期指標である<a href=\"/ja/bottom.html\">底値類似度</a>、<a href=\"/ja/peak.html\">過熱スコア</a>、<a href=\"/ja/halving.html\">半減期ポジション</a>と一緒にクロスチェックしてください。このページは投資助言ではありません。",
 "disc_title": "投資上の注意 · 出典表示",
 "disc": "このページは2026-12-27~28にX（Twitter）で公開された5件の投稿を要約した情報提供資料であり、投資助言・売買の推奨ではありません。サンプルn=5には統計的な代表性がありません。各見方カードの<strong>Xの原文を見る</strong>リンクから原文と文脈を直接確認してください。引用した数値は元の投稿に表示された値基準で、その後変わり得ます。暗号資産は元本の全額を失う可能性がある高リスク資産です。<a href=\"/ja/about.html#disclaimer\">全文の免責事項</a>",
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
 "foot_bottom_l": "市場パルスの出典：2026-12-27~28 の X 公開投稿 5 件（各カードの原文リンク）· サンプル n=5",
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
 "desc": "Los motivos por los que Bitcoin subió o bajó hoy y el sentimiento del inversor, explicados en un gráfico y 3 líneas cada mañana. Optimista 20% · Neutral 60% · Defensivo 20%.",
 "keywords": "pulso del mercado bitcoin, sentimiento bitcoin, por qué se movió bitcoin hoy, miradas en X twitter, temperatura del mercado bitcoin, recuperación de $50,000, squeeze de cortos, dificultad de minería, max pain de opciones, salida neta de ETF spot, MVRV, SOPR, clústeres de liquidación, índice de miedo y codicia",
 "author": "Chiyong Kim | Operador de BT Cycle",
 "tw_title": "Pulso del mercado de Bitcoin: ¿por qué se movió hoy? | BT Cycle",
 "tw_desc": "Motivos de la subida y bajada de Bitcoin y el sentimiento de los inversores, explicados sin tecnicismos en una imagen y 3 líneas.",
 "art_headline": "¿Por qué se movió Bitcoin hoy? — pulso del mercado con 5 miradas de X (2026-12-28)",
 "art_desc": "Una instantánea del sentimiento que divide 5 publicaciones públicas de X (Twitter) del 27–28 de diciembre de 2026 en optimista, neutral y defensivo, con la temperatura del mercado, los motivos del movimiento y los puntos de flujo.",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-28",
 "h1": "Bitcoin hoy: <span class=\"hl\">¿por qué</span> se movió?",
 "lead": "Reunimos 5 opiniones públicas de mercado publicadas en X (Twitter) entre el 27 y el 28 de diciembre de 2026 y las dividimos en <strong>optimista, neutral y defensivo</strong>. La muestra es pequeña (n=5), así que léalo solo como referencia del ánimo. Los términos nuevos se explican en una línea en la <a class=\"pulse-term\" href=\"#easy-picture\">guía visual fácil</a> de abajo.",
 "stamp1": "Corte 2026-12-28 07:30 KST",
 "stamp2": "Publicaciones públicas en X, muestra n=5",
 "stamp3": "No es asesoramiento de inversión",
 "gauge_k": "Temperatura del mercado de hoy",
 "gauge_verdict": "<span class=\"hl\">Neutral 60%</span> — los $50K volvieron, pero falta confirmación",
 "gauge_n": "Muestra n=5 · 27–28 dic 2026",
 "gauge_aria": "Termómetro de miradas del mercado: optimista 1 publicación 20%, neutral 3 publicaciones 60%, defensivo 1 publicación 20% — neutral domina con 60%",
 "gauge_read": "Durante el fin de semana Bitcoin bajó hacia los $49,200 y luego volvió a subir por encima de los $50,000 (máximo del domingo $50,419; hacia las 07:00 KST, unos $49,650). Optimista (20%) se apoya en que las opciones call superan a las put 1.21 a 1 en el mercado de opciones y en la escalera de max pain de enero a junio, que sube de $47K a $52K, $55K y $60K; Neutral (60%) en que “el rebote es real pero un cambio de tendencia aún necesita confirmación” (RSI semanal 32), en datos on-chain como MVRV 0.996 y aSOPR 0.987, y en resúmenes que dicen que el spot estuvo tranquilo mientras los futuros compraban; Defensivo (20%) en el índice XWIN en 29/100 (moderadamente bajista) y en el ratio de apalancamiento estimado de Binance en 0.235, el más alto desde 2022.",
 "l_opt": "Optimista",
 "l_neu": "Neutral",
 "l_def": "Defensivo",
 "l_opt_n": "1 publicación",
 "l_neu_n": "3 publicaciones",
 "l_def_n": "1 publicación",
 "why_h": "Por qué subió y bajó hoy",
 "why_p": "Lo que lo subió · lo que lo devolvió · el flujo — en tres tarjetas.",
 "up_badge": "↑ Por qué subió",
 "up_k": "Squeeze de cortos del fin de semana + dificultad de minería −5.94%",
 "up_num": "$50,419",
 "up_p": "Bitcoin, que llegó a unos $50,700 el sábado 26 y bajó a $49,200–49,350 el domingo 27, volvió a superar los $50,000 (máximo del domingo $50,419). La <a class=\"pulse-term\" href=\"#pulseGlossary\">dificultad de minería</a> cayó 5.94% esta semana (segunda bajada seguida), mejorando los márgenes de los mineros, y en los libros delgados de las fiestas las liquidaciones de cortos fueron atraídas hacia la zona de $50.5K–$51.5K por encima. Un día de ETF spot de <strong>+$281.7M</strong> el 24 de diciembre también sirvió de apoyo.",
 "down_badge": "↓ Por qué se devolvió",
 "down_k": "El spot estuvo tranquilo; compraron los futuros",
 "down_num": "$52,100",
 "down_p": "La subida de esta semana la impulsaron las compras de futuros, no el spot. Al 27 de diciembre, la venta agresiva spot era de −$16.34M frente a +$134.51M en futuros, y la prima de Coinbase, termómetro de la demanda spot en EE. UU., se amplió a −0.08%. La resistencia está en $50,350–50,760 y luego en $51,150–52,100 (el coste medio de todas las monedas, el <a class=\"pulse-term\" href=\"#pulseGlossary\">precio realizado</a>). Hacia las 07:00 KST estaba en torno a $49,647 (+0.9% en 24h), devolviendo los $50,000. El <a class=\"pulse-term\" href=\"#pulseGlossary\">Índice de Miedo y Codicia</a> marca 16 (miedo extremo), y el precio cae cerca de −43% en el año y un 60% por debajo del récord de $126K.",
 "flow_badge": "⇄ Punto de flujo",
 "flow_k": "Los ETF vuelven el 28/12 (lun.) · liquidaciones cortas vs largas $508M vs $499M",
 "flow_num": "+$281.7M",
 "flow_p": "La última cifra de ETF spot de EE. UU. fue <strong>+$281.7M</strong> el 24 de diciembre (FBTC +$140.8M, IBIT +$135.7M), la mayor desde el 8 de diciembre, pero la semana acortada por las fiestas solo sumó +$7.6M y el acumulado de 2026 es <strong>−$7.45B</strong>, prácticamente confirmando el primer año de salidas. Las nuevas cifras llegan cuando reabra el mercado de EE. UU. el <strong>lunes 28 de diciembre</strong>. El <a class=\"pulse-term\" href=\"#pulseGlossary\">interés abierto</a> es de $36.7B (+2%) y el ratio de apalancamiento estimado de Binance es 0.235, el más alto desde 2022. Dentro del 10% del precio, los <a class=\"pulse-term\" href=\"#pulseGlossary\">clústeres de liquidación</a> están equilibrados: $508M en cortos arriba frente a $499M en largos abajo (mayores: $51,500 cortos $35.1M; $48,100 largos $37M). Prueba macro siguiente: actas del FOMC a las 04:00 KST del 31 de diciembre, con el PCE subyacente de noviembre en +3.4% (inflación de EE. UU. sin alimentos ni energía).",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "La guía fácil en imágenes de hoy",
 "easy_p": "Deje los números difíciles por un momento y mire primero <strong>una imagen + palabras sencillas</strong>.",
 "easy_badge": "Imagen con corte 2026-12-28 07:30 KST",
 "infog": {
  "kicker": "Bitcoin en palabras simples",
  "title": "De vuelta sobre $50,000 — tres números para hoy",
  "sub": "Bitcoin bajó a $49,200 el fin de semana y volvió a subir por encima de $50,000 — aquí está su situación en tres números simples.",
  "b1_h": "1. Precio: los $50,000 volvieron; el techo es $52,100",
  "b1_note": "Hacia las 07:00 KST cotiza cerca de $49,647 (+0.9% en 24h), tras un máximo dominical de $50,419.",
  "lad_high_e": "↑ Techo (coste medio de todas las monedas)",
  "lad_high_v": "$52,100",
  "lad_now_e": "● Ahora (07:00 KST)",
  "lad_now_v": "unos $49,650",
  "lad_low_e": "↓ Primer soporte (mínimo del 27/12)",
  "lad_low_v": "$49,200",
  "b1_aria": "Techo $52,100 · ahora unos $49,650 · primer soporte $49,200",
  "b1_key": "Clave: si aguanta $50,350–50,760 vuelve a la vista $51,150–52,100; si pierde $49,200 se abren $48,750–48,900 y luego $48,100.",
  "b2_h": "2. Flujo: el spot está tranquilo, compraron los futuros",
  "b2_note": "El 27/12 la venta agresiva spot fue −$16.3M frente a compras de futuros de +$134.5M. Dentro del 10% del precio, las liquidaciones casi empatan: $508M en cortos arriba y $499M en largos abajo.",
  "m_have": "Cortos arriba $508M",
  "m_gap": "Largos abajo $499M",
  "m_have_w": "50.5%",
  "m_gap_w": "49.5%",
  "m_aria": "Clústeres de liquidación dentro del 10%: $508M en cortos arriba y $499M en largos abajo — casi empatados",
  "cap_left": "↑ Liquidación de cortos (arriba $50.5K–51.5K)",
  "cap_right": "↓ Liquidación de largos (abajo $48.1K–49.3K)",
  "b3_h": "3. Los ETF reabren hoy; 2026 es el primer año de salidas",
  "b3_note": "Un día de $281.7M el 24/12 fue un punto brillante, pero el acumulado de 2026 es −$7.45B, casi confirmando la primera salida neta anual.",
  "d_plus_e": "ETF del 24/12, un día (FBTC +$140.8M · IBIT +$135.7M)",
  "d_plus_v": "+$281.7M",
  "d_minus_e": "Flujo neto acumulado de ETF en 2026 (Farside)",
  "d_minus_v": "−$7.45B",
  "d_aria": "ETF del 24/12 +$281.7M · acumulado 2026 −$7.45B",
  "b4_h": "Así se lee ahora",
  "c1_t": "Arriba: $50,350–50,760 → $51,150–52,100",
  "c1_d": "El coste medio de todas las monedas ($52,100) es el siguiente muro. Que el cierre semanal de hoy (09:00 KST) se mantenga sobre $50,000 es la primera prueba.",
  "c2_t": "Abajo: $49,100–49,660 → $48,750–48,900 → $48,100",
  "c2_d": "En fiestas los libros son delgados. Bajo $49,400 pueden saltar liquidaciones de largos de $49.0K–49.3K hasta $48.6K.",
  "c3_t": "Próximo: ETF reabren 28/12 (lun.) · actas FOMC 31/12 04:00 KST",
  "c3_d": "Si vuelve el dinero de los ETF tras las fiestas y el tono de las actas son las primeras pruebas.",
  "foot": "Infografía en palabras simples · No es asesoramiento de inversión · Corte 2026-12-28 07:30 KST"
 },
 "figcap": "Figura 1. Chequeo de la recuperación de los $50K — ahora unos <strong>$49,650</strong>, techo <strong>$52,100</strong> · primer soporte <strong>$49,200</strong> · clústeres de liquidación <strong>$508M vs $499M</strong> · ETF 2026 <strong>−$7.45B</strong>. Cifras con corte 2026-12-28 07:30 KST.",
 "sum_k": "Resumen en 3 segundos",
 "sum1_b": "Fin de semana $49,200 → de vuelta sobre $50,000, ahora unos $49,650.",
 "sum1_s": "Si aguanta $50,350–50,760 vuelve $51,150–52,100; si pierde $49,200 se abren $48,750–48,900 y luego $48,100.",
 "sum2_b": "Los futuros impulsaron la subida; el spot estuvo tranquilo.",
 "sum2_s": "Venta spot agresiva −$16.3M vs futuros +$134.5M, prima de Coinbase −0.08%. Cortos arriba $508M vs largos abajo $499M.",
 "sum3_b": "Los ETF marcaron +$281.7M el 24/12; acumulado 2026 −$7.45B. Reabren el 28/12 (lun.).",
 "sum3_s": "Dificultad de minería −5.94% (segunda bajada seguida), Miedo y Codicia 16 (miedo extremo), cerca de −43% en el año.",
 "gloss_title": "Términos difíciles, en una línea fácil",
 "gloss": [
  [
   "Tenedor de corto plazo (STH)",
   "Quien compró hace poco. Reacciona rápido y vende cuando está en pérdidas"
  ],
  [
   "Call / Put",
   "Call = apuesta a que sube · Put = apuesta a que baja"
  ],
  [
   "Max pain",
   "El precio con el que los vendedores de opciones pierden menos al vencimiento. Se dice que el precio es atraído hacia él"
  ],
  [
   "Interés abierto de opciones",
   "Total de contratos de opciones aún no vencidos. Cuanto más, mayores oscilaciones al vencimiento"
  ],
  [
   "MVRV",
   "Precio dividido por el coste medio de todos los tenedores. Bajo 1 significa que se compró más barato que hoy"
  ],
  [
   "SOPR (aSOPR)",
   "Si las monedas vendidas hoy se vendieron más caras que su compra. Bajo 1 significa venta con pérdida"
  ],
  [
   "Clúster de liquidación",
   "Zonas donde los apalancados son cerrados a la fuerza. El precio se siente atraído como por un imán"
  ],
  [
   "Ratio de apalancamiento",
   "Cuánto apuesta prestada hay frente a las monedas en el exchange. Más alto, mayores vaivenes"
  ],
  [
   "Precio realizado",
   "El coste medio de todos los bitcoins. Por encima, la mayoría gana; por debajo, pierde"
  ],
  [
   "ETF spot",
   "Producto de Bitcoin comprado por cuenta de valores. Entrada neta = entra dinero, salida neta = sale dinero"
  ],
  [
   "Miedo y Codicia (16)",
   "Termómetro de ánimo de 0–100. 16 es “miedo extremo”, un mercado muy asustado"
  ],
  [
   "Dificultad de minería",
   "Lo difícil que es minar Bitcoin. Cuando baja, los mineros ganan más"
  ]
 ],
 "views_h": "5 miradas de personas e instituciones",
 "views_p": "Resumen de publicaciones públicas en X del 27–28 de diciembre de 2026 — pulse <strong>Ver original en X</strong> en cada tarjeta para comprobarlo directamente.",
 "views_badge": "Muestra n=5",
 "plain": "En palabras simples",
 "src": "Ver original en X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimista · Opciones",
   "date": "2026-12-27",
   "handle": "@x_MrXvn",
   "role": "",
   "summary": "Tras el gran vencimiento de opciones del 25 de diciembre, la posición del dinero inteligente se inclinó al alza en plazos más largos. Al 26 de diciembre, el interés abierto de opciones de Bitcoin en cinco plazas era de $21.2B (unos 433K BTC), con las call superando a las put 1.21 a 1 (put/call 0.83). El índice de volatilidad DVOL a 30 días bajó a 62.2, por debajo de su media de 67.5, y la escalera de max pain sube vencimiento a vencimiento: $47K (1/1), $52K (29/1), $55K (26/3) y $60K (25/6). Los mayores strikes de ballenas son call de $70K para septiembre de 2027 ($359.0M) frente a put de $48K ($335.3M). Aun así, la gravedad de corto plazo apunta a $47K–$48.5K hasta Año Nuevo, así que primero puede probar abajo.",
   "plain": "En opciones crecen las apuestas a $52K · $55K · $60K más adelante en el año. Pero las opciones de corto plazo hasta fin de año aún señalan $47K–$48.5K."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Técnico",
   "date": "2026-12-28",
   "handle": "@_thecontrolroom",
   "role": "",
   "summary": "Una revisión: el gráfico semanal rebota, pero los gráficos mensual y anual siguen muy dañados. El 27 de diciembre Bitcoin estaba cerca de $50.25K, +8.27% en la semana en curso, con RSI semanal en torno a 32.05, apenas sobre la línea de sobreventa de 30. Diciembre sigue en −15.61% tras caer a $40,869; el año, en −42.59%; el RSI mensual es 39.20 y el anual 59.34. Si los compradores defienden $48,220, superan $50,653 y aguantan la vuelta atrás, miran $51K–$57K y luego $59,547. Si pierden $48,220, el camino es $46,407 → $44,474 → $40,869. “El rebote es real. Un cambio de tendencia duradero aún necesita confirmación.”",
   "plain": "El rebote a $50.25K es real, pero en el mes y el año el daño sigue siendo grande: aún es pronto para llamarlo cambio de tendencia."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Revisión on-chain",
   "date": "2026-12-28",
   "handle": "@Munts001",
   "role": "",
   "summary": "En la revisión de la noche del 27 de diciembre Bitcoin estaba en $50,193 (+1.13%), máximo del día $50,436. Lecturas on-chain de Glassnode: MVRV 0.996 (precio justo en el coste medio de los tenedores, unos $49.5K), aSOPR 0.987 (las monedas se mueven con una pequeña pérdida), flujo neto a exchanges +605 BTC. Unos 4.17K BTC ($208M) entraron en Coinbase (posible oferta de venta, no es prueba) y Metaplanet recibió 2,272 BTC ($112M). El mapa de liquidaciones muestra los mayores clústeres en $50.5K–50.75K para cortos ($2.37B) y $49.0K–49.25K para largos ($2.30B); el funding está plano y el interés abierto en $36.7B (+2%). Sobre $50.2K pueden subir los cortos hacia $50.5K–51.3K; bajo $49.4K se liquidan largos en $49.0K–49.25K y luego $48.6K.",
   "plain": "El precio está justo sobre el coste medio de compra, así que aún no ha elegido dirección: zona neutral."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Resumen semanal",
   "date": "2026-12-28",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "Resumen de la semana. Bitcoin abrió el lunes −4.5% en $44.7K, el martes saltó cerca de 9% hasta $49.5K en menos de tres horas por un squeeze de cortos con libros delgados, el miércoles bajó a $46.1K con el PCE subyacente de 3.4% (inflación de EE. UU. sin alimentos ni energía), llegó a $49,926 en Nochebuena con la prórroga de seis meses de la tregua comercial EE. UU.–China y, tras el vencimiento de opciones de Navidad ($49,697), superó los $50K hasta $50,681. El domingo, una bajada de la dificultad de minería del 5.94% lo ayudó a volver sobre $50,000, cerca de $50,200 (+7% en la semana). Pero compraron sobre todo los futuros mientras el spot estuvo tranquilo, y el Miedo y Codicia marca solo 16 (miedo extremo). Resistencia $50,350–50,760 y luego $51,150–52,100; soporte $49,100–49,660 y luego $48,750–48,900. El apalancamiento vuelve a acumularse: dos tercios de los niveles cercanos de liquidación son largos por debajo del precio.",
   "plain": "Esta semana fue de $44.7K a $50.7K y de vuelta sobre $50K, pero la compra vino de futuros mientras el spot sigue tranquilo."
  },
  {
   "cls": "def",
   "tag": "Defensivo · Índice institucional",
   "date": "2026-12-28",
   "handle": "@xwinfinance",
   "role": "",
   "summary": "El índice XWIN Capital del 28 de diciembre es 29/100 (día anterior 30), “moderadamente bajista”: aunque el precio se recupera, la brecha entre la demanda spot y la de derivados se amplía. Bitcoin se recuperó hasta $50,173, pero el delta de volumen agresivo spot fue −$16.34M frente a +$134.51M en futuros (los futuros lideraron el rebote) y la prima de Coinbase volvió a −0.08%. El interés abierto es de unos $37.26B (+3.01%) y el ratio de apalancamiento estimado de Binance, 0.235, el más alto desde 2022. Precio realizado $49,477 (−6.7% en 30 días), SOPR de corto plazo 1.0098 frente a SOPR de largo plazo 0.7432, flujo neto a exchanges +605 BTC. De los 15 indicadores de CryptoQuant que sigue XWIN, 11 son bajistas, 4 neutrales y ninguno alcista. Próximas pruebas: los flujos de ETF tras la reapertura de EE. UU. el 28/12 y las actas del FOMC a las 04:00 KST del 31/12 (bono a 10 años 5.03%, PCE subyacente de noviembre 3.4%).",
   "plain": "El precio sube, pero la demanda spot es débil y el apalancamiento en futuros vuelve a crecer: una lectura \"moderadamente bajista\" que dice que la tendencia aún no ha cambiado."
  }
 ],
 "cross_h": "La mirada de corto plazo es ruido; juzgue con los indicadores de largo plazo",
 "cross_lead": "Las miradas de X de hoy son <strong>optimista 20% · neutral 60% · defensivo 20%</strong> — neutral es mayoría. Compruebe dónde estamos con los tres indicadores de largo plazo de BT Cycle.",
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
   "Tomamos las 5 publicaciones públicas sobre dirección del mercado en X (Twitter) del 27–28 de diciembre de 2026 y las clasificamos en optimista 1 (20%), neutral·a la espera 3 (60%), cauteloso·defensivo 1 (20%). Con solo 5 publicaciones (n=5) no hay representatividad estadística; es un indicador de referencia para leer el ánimo del mercado."
  ],
  [
   "¿Por qué subió o bajó Bitcoin hoy?",
   "Los apoyos fueron la vuelta sobre $50,000 desde unos $49,200 el fin de semana, una caída del 5.94% en la dificultad de minería (segunda seguida) y liquidaciones de cortos en los libros delgados de las fiestas en torno a $50.5K–$51.5K. En contra, la subida la lideraron los futuros (+$134.51M) y no el spot (−$16.34M), el precio volvió hacia $49,647 (+0.9% en 24h) a las 07:00 KST, y la resistencia está en $50,350–50,760 y $51,150–52,100 (coste medio de todas las monedas, unos $52,100). El Miedo y Codicia marca 16 (miedo extremo, desde 15) y los ETF spot de Bitcoin de EE. UU. acumulan −$7.45B en 2026, camino de su primera salida neta anual."
  ],
  [
   "¿Puedo decidir mis operaciones solo con el pulso del mercado?",
   "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — similitud de suelo (bottom.html), puntuación de sobrecalentamiento (peak.html) y posición del halving (halving.html). Esta página no es asesoramiento de inversión."
  ],
  [
   "¿Dónde puedo comprobar las fuentes originales de las cifras y declaraciones?",
   "El botón «Ver original en X» de cada tarjeta le lleva directamente a esa publicación de X. Las cifras son los valores mostrados en publicaciones públicas con corte 07:30 KST del 2026-12-28; los precios e indicadores de flujo pueden cambiar después."
  ]
 ],
 "faq3_html": "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — <a href=\"/es/bottom.html\">similitud con el suelo</a>, <a href=\"/es/peak.html\">puntuación de sobrecalentamiento</a>, <a href=\"/es/halving.html\">posición del halving</a> — y esta página no es asesoramiento de inversión.",
 "disc_title": "Aviso al inversor · Fuentes",
 "disc": "Esta página es material informativo que resume 5 publicaciones públicas en X (Twitter) del 27–28 de diciembre de 2026 y no es asesoramiento de inversión ni recomendación de compra o venta. Una muestra de n=5 no tiene representatividad estadística. Abra el enlace <strong>Ver original en X</strong> de cada tarjeta para comprobar el texto y el contexto originales. Las cifras citadas corresponden a los valores mostrados en las publicaciones originales y pueden cambiar después. Los criptoactivos son activos de alto riesgo y puede perder todo el capital. <a href=\"/es/about.html#disclaimer\">Aviso legal completo</a>",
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
 "foot_bottom_l": "Fuentes del pulso del mercado: 5 publicaciones públicas en X del 27–28 de diciembre de 2026 (enlace original en cada tarjeta) · muestra n=5",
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
 "desc": "每天早晨用一张图和 3 行话，轻松讲清比特币今天为什么涨跌以及投资者情绪。乐观 20% · 中性 60% · 防御 20%。",
 "keywords": "比特币 市场脉搏, 比特币 情绪, 今天比特币为什么动, X 推特 观点, 比特币 市场温度, 重回 5 万美元, 空头挤压, 挖矿难度, 最大痛点, 现货 ETF 净流出, MVRV, SOPR, 清算簇, 恐惧与贪婪指数",
 "author": "Chiyong Kim | BT Cycle 运营者",
 "tw_title": "比特币市场脉搏：今天为什么动了？ | BT Cycle",
 "tw_desc": "比特币涨跌原因与投资者情绪，不用难词，用一张图和 3 句话轻松看懂的每日简报。",
 "art_headline": "今天比特币为什么动 — 从 5 条 X 观点看市场脉搏（2026-12-28）",
 "art_desc": "把 2026-12-27~28 在 X（推特）公开的 5 条观点分为乐观、中性、防御，整理今日市场温度、涨跌原因和资金面要点的市场情绪快照。",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-28",
 "h1": "今天的比特币，<span class=\"hl\">为什么</span>动了？",
 "lead": "我们收集了 2026-12-27~28 在 X（推特）上公开的 5 条市场观点，分为<strong>乐观、中性、防御</strong>。样本很小（n=5），请只作为了解市场氛围的参考。第一次见到的术语，下面<a class=\"pulse-term\" href=\"#easy-picture\">轻松图解</a>里都用一句话解释了。",
 "stamp1": "基准 2026-12-28 07:30 KST",
 "stamp2": "X 公开帖样本 n=5",
 "stamp3": "不是投资建议",
 "gauge_k": "今日市场温度",
 "gauge_verdict": "<span class=\"hl\">中性占 60%</span> — 重回 5 万，但还需要确认",
 "gauge_n": "样本 n=5 · 2026-12-27~28",
 "gauge_aria": "市场观点温度计：乐观 1 条 20%，中性 3 条 60%，防御 1 条 20% — 中性以 60% 占多数",
 "gauge_read": "周末比特币一度跌至 $49,200 附近，随后重新站上 $50,000（周日高点 $50,419，07:00 KST 前后约 $49,650）。乐观（20%）看的是<strong>期权市场上较长期限的看涨期权以 1.21 比 1 多于看跌期权</strong>，以及 1~6 月的最大痛点从 $47K 升到 $52K、$55K、$60K；中性（60%）看的是“<strong>反弹是真的，但趋势反转还需确认</strong>”（周线 RSI 32）、<strong>MVRV 0.996、aSOPR 0.987</strong>等链上指标，以及“现货安静、期货在买”的简报；防御（20%）看的是 <strong>XWIN 指数 29/100（中度看跌）</strong>和<strong>币安估算杠杆率 0.235（2022 年以来最高）</strong>。",
 "l_opt": "乐观",
 "l_neu": "中性",
 "l_def": "防御",
 "l_opt_n": "1 条",
 "l_neu_n": "3 条",
 "l_def_n": "1 条",
 "why_h": "今天为什么涨跌",
 "why_p": "上涨的理由 · 回落的理由 · 资金流向 — 用 3 张卡片说清。",
 "up_badge": "↑ 上涨的理由",
 "up_k": "周末空头挤压 + 挖矿难度 −5.94%",
 "up_num": "$50,419",
 "up_p": "12/26（周六）涨到 $50,700 附近、12/27（周日）跌到 $49,200~49,350 的比特币，又重返 $50,000 上方（周日高点 $50,419）。本周<a class=\"pulse-term\" href=\"#pulseGlossary\">挖矿难度</a>下降 5.94%（连续第二次下调），矿工收益改善；在假日稀薄的订单簿里，上方 $50.5K~$51.5K 的空头清算区被拉了下来。12/24 <a class=\"pulse-term\" href=\"#pulseGlossary\">现货 ETF</a> +$281.7M 也是支撑。",
 "down_badge": "↓ 回落的理由",
 "down_k": "现货安静，期货在拉",
 "down_num": "$52,100",
 "down_p": "本周上涨靠的是期货买盘，不是现货。12/27 现货主动卖盘为 −$16.34M，期货为 +$134.51M；反映美国现货需求的 Coinbase 溢价扩大到 −0.08%。上方阻力在 $50,350~50,760，再往上是 $51,150~52,100（全体持有者的平均成本，即<a class=\"pulse-term\" href=\"#pulseGlossary\">已实现价格</a>）。07:00 KST 前后约 $49,647（24 小时 +0.9%），又跌回 $50,000 下方。<a class=\"pulse-term\" href=\"#pulseGlossary\">恐惧与贪婪指数</a>为 16（极度恐惧），年内约 −43%，比 $126K 历史高点低 60%。",
 "flow_badge": "⇄ 资金流要点",
 "flow_k": "12/28（周一）ETF 恢复 · 上下清算 $508M vs $499M",
 "flow_num": "+$281.7M",
 "flow_p": "最近一次美国现货 ETF 数据是 12/24 的<strong>+$281.7M</strong>（FBTC +$140.8M、IBIT +$135.7M），为 12/8 以来最大；但假期缩短的一周净流入只有 +$7.6M，2026 年累计<strong>−$7.45B</strong>，首次年度净流出几乎已成定局。美国市场<strong>12/28（周一）</strong>重新开放后会有新数据。<a class=\"pulse-term\" href=\"#pulseGlossary\">未平仓合约</a> $36.7B（+2%），币安估算杠杆率 0.235 为 2022 年以来最高。价格 10% 以内的<a class=\"pulse-term\" href=\"#pulseGlossary\">清算簇</a>上下均衡：上方空头 $508M、下方多头 $499M（最大簇 $51,500 空头 $35.1M、$48,100 多头 $37M）。下一个宏观关口是 12/31 04:00 KST 的 FOMC 会议纪要，以及 11 月核心 PCE +3.4%（剔除能源和食品的美国通胀指标）。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日轻松图解",
 "easy_p": "先把难懂的数字放一放，先用<strong>一张图 + 大白话</strong>来看。",
 "easy_badge": "图表基准 2026-12-28 07:30 KST",
 "infog": {
  "kicker": "轻松看懂比特币",
  "title": "重回 5 万美元 — 今天看的 3 个数字",
  "sub": "周末跌到 $49,200 后又回到 $50,000 上方的比特币 — 用三个简单数字看清今天的位置。",
  "b1_h": "1. 价格：5 万回来了，天花板是 $52,100",
  "b1_note": "07:00 KST 前后约 $49,647（24 小时 +0.9%）— 周日曾涨到 $50,419。",
  "lad_high_e": "↑ 天花板（全网平均成本）",
  "lad_high_v": "$52,100",
  "lad_now_e": "● 现在（07:00 KST）",
  "lad_now_v": "约 $49,650",
  "lad_low_e": "↓ 第一支撑（12/27 低点）",
  "lad_low_v": "$49,200",
  "b1_aria": "天花板 $52,100 · 现在约 $49,650 · 第一支撑 $49,200",
  "b1_key": "要点：守住 $50,350~50,760，就能再看 $51,150~52,100；跌破 $49,200，则打开 $48,750~48,900，再看 $48,100。",
  "b2_h": "2. 资金：现货安静，期货在拉",
  "b2_note": "12/27 现货主动卖盘 −$16.3M，期货主动买盘 +$134.5M。10% 以内的清算几乎各占一半：上方空头 $508M、下方多头 $499M。",
  "m_have": "上方空头 $508M",
  "m_gap": "下方多头 $499M",
  "m_have_w": "50.5%",
  "m_gap_w": "49.5%",
  "m_aria": "10% 以内清算簇：上方空头 5.08 亿美元、下方多头 4.99 亿美元，几乎各占一半",
  "cap_left": "↑ 空头清算（上方 $50.5K~51.5K）",
  "cap_right": "↓ 多头清算（下方 $48.1K~49.3K）",
  "b3_h": "3. ETF 今天恢复，2026 年是首个净流出年",
  "b3_note": "12/24 单日 +$281.7M 是个亮点，但 2026 年累计 −$7.45B，首次年度净流出几乎确定。",
  "d_plus_e": "12/24 单日 ETF（FBTC +$140.8M · IBIT +$135.7M）",
  "d_plus_v": "+$281.7M",
  "d_minus_e": "2026 年 ETF 累计净流量（Farside）",
  "d_minus_v": "−$7.45B",
  "d_aria": "12 月 24 日单日 ETF +2.817 亿美元 · 2026 年累计 −74.5 亿美元",
  "b4_h": "所以现在这样看",
  "c1_t": "上方：$50,350~50,760 → $51,150~52,100",
  "c1_d": "全体持有者的平均成本（$52,100）是下一堵墙。今天 09:00 KST 的周线收盘能否站在 $50,000 上方是第一关。",
  "c2_t": "下方：$49,100~49,660 → $48,750~48,900 → $48,100",
  "c2_d": "假日订单簿很薄。跌破 $49,400，多头清算可能从 $49.0K~49.3K 一直触发到 $48.6K。",
  "c3_t": "接下来：12/28（周一）ETF 恢复 · 12/31 04:00 KST FOMC 纪要",
  "c3_d": "假期结束后 ETF 资金是否回流、纪要的调门如何，是第一个考验。",
  "foot": "轻松图解 · 不是投资建议 · 基准 2026-12-28 07:30 KST"
 },
 "figcap": "图 1. 重回 5 万检查 — 现约<strong>$49,650</strong>，天花板<strong>$52,100</strong> · 第一支撑<strong>$49,200</strong> · 上下清算簇<strong>$508M vs $499M</strong> · 2026 年 ETF <strong>−$7.45B</strong>。数字以 2026-12-28 07:30 KST 为准。",
 "sum_k": "3 秒总结",
 "sum1_b": "周末 $49,200 → 重回 $50,000 上方，现在约 $49,650。",
 "sum1_s": "守住 $50,350~50,760 就能看 $51,150~52,100；跌破 $49,200 则打开 $48,750~48,900，再看 $48,100。",
 "sum2_b": "拉升靠期货，现货安静。",
 "sum2_s": "现货主动卖盘 −$16.3M vs 期货 +$134.5M，Coinbase 溢价 −0.08%。上方空头 $508M、下方多头 $499M。",
 "sum3_b": "ETF 12/24 +$281.7M，2026 年累计 −$7.45B。12/28（周一）恢复。",
 "sum3_s": "挖矿难度 −5.94%（连续两次下调），恐惧与贪婪指数 16（极度恐惧），年内约 −43%。",
 "gloss_title": "难懂的术语，一句话讲清",
 "gloss": [
  [
   "短期持有者（STH）",
   "最近才买的人。一亏钱就会很快卖出"
  ],
  [
   "看涨 / 看跌期权（Call / Put）",
   "Call = 押“会涨” · Put = 押“会跌”"
  ],
  [
   "最大痛点（Max Pain）",
   "期权到期时卖方亏损最小的价格，市场常说价格会被吸向这里"
  ],
  [
   "期权未平仓合约",
   "还没到期的期权合约总量。越多，到期时价格越容易波动"
  ],
  [
   "MVRV",
   "现价 ÷ 全体持有者的平均成本。低于 1 说明大家平均买得比现价便宜"
  ],
  [
   "SOPR（aSOPR）",
   "今天卖出的币是否比买价卖得高。低于 1 表示亏本卖出"
  ],
  [
   "清算簇",
   "加杠杆的人被强制平仓的价格带。价格会像磁铁一样被吸过去"
  ],
  [
   "杠杆率",
   "交易所里的币对应多少借钱下的注。越高，价格晃得越厉害"
  ],
  [
   "已实现价格",
   "全部比特币的平均成本。现价在其上多数人赚，在其下多数人亏"
  ],
  [
   "现货 ETF",
   "用证券账户买的比特币产品。净流入 = 钱进来，净流出 = 钱出去"
  ],
  [
   "恐惧与贪婪指数（16）",
   "0~100 的市场情绪温度。16 是“极度恐惧”，非常害怕的状态"
  ],
  [
   "挖矿难度",
   "挖比特币的难度。下调后矿工赚得更多"
  ]
 ],
 "views_h": "人物与机构的 5 个观点",
 "views_p": "2026-12-27~28 X 公开帖要点 — 点每张卡片的<strong>查看 X 原文</strong>直接确认。",
 "views_badge": "n=5 样本",
 "plain": "简单来说",
 "src": "查看 X 原文 ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "乐观 · 期权",
   "date": "2026-12-27",
   "handle": "@x_MrXvn",
   "role": "",
   "summary": "12/25 大型期权到期结算后，聪明钱在更长期限上的仓位向上倾斜。12/26 五大交易所的比特币期权未平仓合约为 $21.2B（约 43.3 万 BTC），看涨期权以 1.21 比 1 多于看跌（看跌/看涨 0.83）。30 天波动率指数 DVOL 回落到 62.2，低于 30 天均值 67.5；各到期日的最大痛点从 1/1 的 $47K 升到 1/29 的 $52K、3/26 的 $55K、6/25 的 $60K。最大巨鲸行权价是 2027 年 9 月 $70K 看涨（$359.0M）对 $48K 看跌（$335.3M）。不过年底短期到期的重心在 $47K~$48.5K，1 月初可能先试探下方。",
   "plain": "期权市场上，押下半年 $52K、$55K、$60K 的人多了。但年底短期期权仍指向 $47K~$48.5K。"
  },
  {
   "cls": "neu",
   "tag": "中性 · 技术面",
   "date": "2026-12-28",
   "handle": "@_thecontrolroom",
   "role": "",
   "summary": "一项检查：周线在反弹，但月线和年线仍伤得很重。12/27 比特币约 $50.25K，本周至今 +8.27%，周线 RSI 约 32.05，仅略高于超卖线 30。12 月一度跌到 $40,869，目前仍 −15.61%；年线 −42.59%，月线 RSI 39.20、年线 RSI 59.34。买方守住 $48,220、突破 $50,653 并守住回踩，就看 $51K~$57K，再看 $59,547。反之失守 $48,220，依次看 $46,407 → $44,474 → $40,869。“反弹是真的，但持续的趋势反转仍需确认。”",
   "plain": "涨到 $50.25K 的反弹是真的，但从月度和年度看伤还很重，现在说趋势反转还太早。"
  },
  {
   "cls": "neu",
   "tag": "中性 · 链上检查",
   "date": "2026-12-28",
   "handle": "@Munts001",
   "role": "",
   "summary": "12/27 晚间检查：比特币 $50,193（+1.13%），日内高点 $50,436。Glassnode 链上：MVRV 0.996（价格正好贴在持有者平均成本约 $49.5K）、aSOPR 0.987（币在小幅亏损移动）、交易所净流入 +605 BTC。约 4.17K BTC（$208M）流入 Coinbase（可能是卖盘，不能断定），Metaplanet 收到 2,272 BTC（$112M）。清算地图最大簇在上方 $50.5K~50.75K 空头（$2.37B）、下方 $49.0K~49.25K 多头（$2.30B）；资金费率持平，未平仓合约 $36.7B（+2%）。守住 $50.2K 可挤空到 $50.5K~51.3K；跌破 $49.4K 则先清算 $49.0K~49.25K，再到 $48.6K 多头。",
   "plain": "价格正好坐在平均买入成本上，上下方向都没定，属于中性位置。"
  },
  {
   "cls": "neu",
   "tag": "中性 · 周报简述",
   "date": "2026-12-28",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "一周回顾。比特币周一 −4.5%（$44.7K）开局，周二在稀薄订单簿里因空头挤压不到三小时涨约 9% 到 $49.5K；周三核心 PCE 3.4%（剔除能源和食品的美国通胀指标）的冲击下探 $46.1K；平安夜美中贸易休战延长六个月，涨到 $49,926；圣诞节期权到期结算（$49,697）后突破 $50K 到 $50,681。周日在挖矿难度下调 5.94% 的推动下重回 $50,000 上方，约 $50,200（周涨约 7%）。但买盘主要来自期货，现货安静，恐惧与贪婪指数仅 16（极度恐惧）。阻力 $50,350~50,760 → $51,150~52,100，支撑 $49,100~49,660 → $48,750~48,900。杠杆又在累积，附近有三分之二的清算位是价格下方的多头。",
   "plain": "本周从 $44.7K 走到 $50.7K 再回到 $50K 上方，但买盘来自期货，现货仍然安静。"
  },
  {
   "cls": "def",
   "tag": "防御 · 机构指数",
   "date": "2026-12-28",
   "handle": "@xwinfinance",
   "role": "",
   "summary": "XWIN 资本指数（12/28）为 29/100（前日 30），“中度看跌”：价格虽在恢复，现货与衍生品需求的背离却在扩大。比特币回升到 $50,173，但现货主动成交量差 −$16.34M、期货 +$134.51M（期货主导反弹），Coinbase 溢价重新扩大到 −0.08%。未平仓合约约 $37.26B（+3.01%），币安估算杠杆率 0.235 为 2022 年以来最高。已实现价格 $49,477（30 天 −6.7%），短期持有者 SOPR 1.0098 vs 长期持有者 SOPR 0.7432，交易所净流入 +605 BTC。XWIN 跟踪的 15 个 CryptoQuant 指标中 11 个看跌、4 个中性、0 个看涨。下一个关口是 12/28 美国市场重开后的 ETF 资金，以及 12/31 04:00 KST 的 FOMC 纪要（美债 10 年期 5.03%、11 月核心 PCE 3.4%）。",
   "plain": "价格涨了，但现货买盘弱、期货借的钱又在增加，“趋势还没转”的中度看跌评价。"
  }
 ],
 "cross_h": "短期观点是噪音，判断要和长期指标一起看",
 "cross_lead": "今天的 X 观点是<strong>乐观 20% · 中性 60% · 防御 20%</strong>，中性占多数。用 BT Cycle 的 3 个长期指标交叉确认现在的位置。",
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
   "市场脉搏的乐观、中性、防御比例是怎么计算的？",
   "把 2026-12-27~28 在 X（推特）公开的 5 条市场方向相关帖子作为样本，分为乐观 1 条（20%）、中性·观望 3 条（60%）、谨慎·防御 1 条（20%）。样本只有 5 条（n=5），没有统计代表性，只是了解市场氛围的参考指标。"
  ],
  [
   "今天比特币为什么涨跌？",
   "支撑是周末从约 $49,200 重返 $50,000、挖矿难度下调 5.94%（连续第二次）、假日稀薄订单簿中在 $50.5K~$51.5K 触发的空头清算。另一方面，上涨由期货（+$134.51M）而非现货（−$16.34M）主导，07:00 KST 前后回落到约 $49,647（24 小时 +0.9%），阻力在 $50,350~50,760 和 $51,150~52,100（全体平均成本约 $52,100）。恐惧与贪婪指数 16（极度恐惧，前日 15），2026 年美国现货比特币 ETF 累计 −$7.45B，首次年度净流出几乎确定。"
  ],
  [
   "只看市场脉搏就能决定买卖吗？",
   "不行。市场脉搏是整理短期观点和新闻材料的参考资料。实际判断请结合 BT Cycle 的长期指标——低点相似度（bottom.html）、过热分数（peak.html）和减半位置（halving.html）一起交叉确认。本页不是投资建议。"
  ],
  [
   "引用的数字和发言原文在哪里确认？",
   "各观点卡片的「查看 X 原文」按钮可直接跳转到该 X 帖子。数字为 2026-12-28 07:30 KST 公开帖显示的值，之后的标的价格和资金指标可能变化。"
  ]
 ],
 "faq3_html": "不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——<a href=\"/zh/bottom.html\">底部相似度</a>、<a href=\"/zh/peak.html\">过热分数</a>、<a href=\"/zh/halving.html\">减半位置</a>——一起交叉确认，本页不是投资建议。",
 "disc_title": "投资提示 · 来源声明",
 "disc": "本页是汇总 2026-12-27~28 在 X（推特）上公开的 5 条帖子的信息资料，不是投资建议，也不是买卖推荐。样本 n=5 没有统计代表性。请通过各观点卡片的<strong>查看 X 原文</strong>链接直接确认原文和语境。引用的数字以原帖显示的值为主，之后可能变化。加密资产属于可能损失全部本金的高风险资产。<a href=\"/zh/about.html#disclaimer\">完整免责声明</a>",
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
 "foot_bottom_l": "市场脉搏来源：2026-12-27~28 X 公开帖 5 条（各卡片原文链接）· 样本 n=5",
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
                "datePublished": "2026-12-28",
                "dateModified": "2026-12-28",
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
    """순수 HTML/CSS '5만 달러를 되찾았지만 — 오늘 볼 숫자 세 가지' 인포그래픽 (6개국어 공통 구조, 2026-12-28)."""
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
<meta name="viewport" content="width=device-width, initial-scale=1">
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
<meta property="article:published_time" content="2026-12-28T07:30:00+09:00">
<meta property="article:modified_time" content="2026-12-28T07:30:00+09:00">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{d["tw_title"]}">
<meta name="twitter:description" content="{d["tw_desc"]}">
<meta name="twitter:image" content="{BASE}/assets/img/og-cover.png">

<meta name="theme-color" content="#080b12">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/assets/img/favicon-64.png" sizes="64x64" type="image/png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/img/apple-touch-icon.png">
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
