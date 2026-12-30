#!/usr/bin/env python3
"""시장 펄스(pulse.html) 5개 외국어판 생성기 (en·de·ja·es·zh) — 2026-12-31 갱신.

한국어 pulse.html(기준 2026-12-31 07:25 KST)의 구조·수치·X 원문 URL 5건·
기준 시각·면책 고지를 그대로 옮기고, '오늘의 쉬운 그림 해설'(12월 마지막 날 — $47,640 지키고 $50,000 터치, 오늘 볼 숫자 세 가지)은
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
    "https://x.com/Scaramucci/status/2138398623914131888",
    "https://x.com/CryptoOnchain/status/2138380288115802200",
    "https://x.com/glassnode/status/2138042729611350433",
    "https://x.com/PatrickBTCNews/status/2138380951252320723",
    "https://x.com/xwincapital/status/2138362682986336355",
]

# ---------------------------------------------------------------------------
# 언어별 문구
# ---------------------------------------------------------------------------
T = {}

T["en"] = {
 "title": "Why did Bitcoin move today? Market pulse at a glance | BT Cycle",
 "desc": "Today's reasons Bitcoin rose or fell, and investor sentiment — explained in one picture and 3 lines every morning. Optimistic 20% · Neutral 40% · Defensive 40%.",
 "keywords": "bitcoin market pulse, bitcoin sentiment, why did bitcoin move today, X twitter views, bitcoin market temperature, quantum resistance, FOMC minutes, 10-year Treasury yield, spot ETF, liquidation map, fear and greed index, stablecoin reserves",
 "author": "Chiyong Kim | BT Cycle operator",
 "tw_title": "Bitcoin Market Pulse: why Bitcoin moved today | BT Cycle",
 "tw_desc": "Bitcoin's rise and fall reasons and investor sentiment, explained without jargon in one picture and 3 lines every morning.",
 "art_headline": "Why Bitcoin moved today — market pulse from 5 X views (2026-12-31)",
 "art_desc": "A market-sentiment snapshot that splits 5 public X (Twitter) views from Dec 30–31, 2026 into optimistic, neutral and defensive, with today's market temperature, reasons for the move and flow points.",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-31",
 "h1": "Today’s Bitcoin: <span class=\"hl\">why</span> did it move?",
 "lead": "We gathered 5 public market views posted on X (Twitter) on Dec 30–31, 2026 and split them into <strong>optimistic, neutral and defensive</strong>. The sample is small (n=5), so please read it only as a reference for the mood. Unfamiliar terms are explained in one line in the <a class=\"pulse-term\" href=\"#easy-picture\">easy picture guide</a> below.",
 "stamp1": "As of 2026-12-31 07:25 KST",
 "stamp2": "X public posts sample n=5",
 "stamp3": "Not investment advice",
 "gauge_k": "Today’s market temperature",
 "gauge_verdict": "<span class=\"hl\">Neutral · Defensive 40% each</span> — $50,000 touched after the Fed minutes, on post-quantum news",
 "gauge_n": "Sample n=5 · Dec 30–31, 2026",
 "gauge_aria": "Market view thermometer: optimistic 1 post 20%, neutral 2 posts 40%, defensive 2 posts 40% — neutral and defensive tied at 40%",
 "gauge_read": "Bitcoin slid to <strong>$47,640</strong> overnight (holding the $47,646 Monday low twice), bounced to <strong>$49,191</strong>, then eased to about <strong>$48,400</strong> on the hawkish FOMC minutes at 04:00 KST. Around <strong>07:15 KST</strong> developers published draft BIPs for the quantum-resistance plan Waystone and closed their biggest disagreement with Hashstone, and by <strong>07:20 KST</strong> price had surged to about <strong>$49,700–50,000</strong> (about <strong>+3%</strong> on the day). Optimistic (20%) rests on @Scaramucci's read that <strong>the quantum agreement removes one big uncertainty — no frozen coins, no forced moves</strong>; Neutral (40%) on CryptoQuant's on-chain data that <strong>Binance outflows and network activity are the quietest since 2019 in the holiday week</strong>, and on Glassnode's check that <strong>IBIT options now match all crypto options combined</strong>; Defensive (40%) on the daily brief that <strong>the hawkish minutes ended the three-day ETF inflow streak and $49,200 rejected the bounce</strong>, and on the <strong>XWIN index at 36/100 (mild decline)</strong>.",
 "l_opt": "Optimistic",
 "l_neu": "Neutral",
 "l_def": "Defensive",
 "l_opt_n": "1 post",
 "l_neu_n": "2 posts",
 "l_def_n": "2 posts",
 "why_h": "Why it rose and fell today",
 "why_p": "The reasons it rose, the reasons it gave back, and flows — in three cards.",
 "up_badge": "↑ Why it rose",
 "up_k": "Quantum-resistance deal · $47,640 held twice · 5-day ETF +$359.3M",
 "up_num": "+$2,000",
 "up_p": "Bitcoin dipped to <strong>$47,640</strong> overnight (near Monday's <strong>$47,646</strong> low) and jumped <strong>+1.6%</strong> in 30 minutes to <strong>$49,191</strong>. After the hawkish FOMC minutes at 04:00 KST pushed it back to about <strong>$48,400</strong>, around <strong>07:15 KST</strong> Bitcoin developers published draft BIPs for the <a class=\"pulse-term\" href=\"#pulseGlossary\">post-quantum</a> plan Waystone and closed their biggest disagreement with rival Hashstone, and at <strong>07:18–07:20 KST</strong> price jumped <strong>+$936</strong> in 30 minutes to <strong>$49,700–50,000</strong> (about <strong>+$2,000</strong>, +3% on the day). On the ‘optional new addresses, more safety, no frozen coins, no forced moves’ news, Polymarket's odds of ‘$50,000 on Dec 31’ moved from <strong>10% to 42%</strong> in an hour. US <a class=\"pulse-term\" href=\"#pulseGlossary\">spot ETFs</a> took <strong>−$12.7M</strong> on Dec 29, ending three straight inflow days, but the last five sessions are still <strong>+$359.3M</strong>. Bitcoin closed below its <a class=\"pulse-term\" href=\"#pulseGlossary\">realized price</a> (about <strong>$49.4k</strong>) on 24 of 25 days — a signal seen at past bear-market bottoms — and Binance <a class=\"pulse-term\" href=\"#pulseGlossary\">stablecoin reserves</a> grew 8% in 30 days to over <strong>$34B</strong>.",
 "down_badge": "↓ Why it gave back",
 "down_k": "Hawkish FOMC minutes · 10-year at 5.07% · 2026 ETF −$7B",
 "down_num": "$47,640",
 "down_p": "The December <a class=\"pulse-term\" href=\"#pulseGlossary\">FOMC minutes</a> released at 04:00 KST on Dec 31 were hawkish. Almost all officials saw more hikes as likely, two considered a 50bp move, and most said progress on inflation had stalled. Their estimate of the <a class=\"pulse-term\" href=\"#pulseGlossary\">neutral rate</a> rose to 3.4%, and the dot plot points to at least two more hikes in 2027. Markets price an <strong>83–85%</strong> chance of a hike at the Jan 26–27 meeting. The US 10-year is <strong>5.07%</strong>, the 30-year <strong>5.47%</strong>, and the dollar index <strong>106.98</strong>. The S&amp;P 500 fell <strong>−0.84%</strong> (7,331.44), the Nasdaq <strong>−0.83%</strong> (24,729.82) and the Dow <strong>−0.98%</strong>, with AI doubts and hack worries (Coinbase's Christmas hack, <strong>$87.5M</strong>) adding weight. Bitcoin is <strong>−44.5%</strong> in 2026, heading for its worst year since 2022, and the <a class=\"pulse-term\" href=\"#pulseGlossary\">Fear &amp; Greed</a> index is <strong>10 (extreme fear)</strong>. With mining costlier than the coin, miners sold about <strong>100,000 BTC</strong> since early 2026 (30,600 BTC in all of 2025). Resistance is <strong>$48,800–49,200</strong> then <strong>$49,350–49,600</strong>; support is <strong>$47,900–48,000</strong> then <strong>$47,400–47,700</strong>.",
 "flow_badge": "⇄ Flow point",
 "flow_k": "60% of nearby liquidations are longs below ($303M) vs $6B of shorts above $49.5K — the surge was a short squeeze",
 "flow_num": "$303M",
 "flow_p": "At 06:05 KST the nearby <a class=\"pulse-term\" href=\"#pulseGlossary\">liquidation map</a> was long-heavy: <strong>60%</strong> of levels sat in longs below price (<strong>$303M</strong>, biggest cluster <strong>$47,891</strong>) against <strong>$204M</strong> of shorts above (<strong>$48,817</strong>, <strong>$49,350–49,600</strong>). But around 16:00 KST a model showed over <strong>$6B</strong> of short liquidations stacked near <strong>$49.5K</strong>, and the 07:18 KST surge forced those shorts to buy back. Of <strong>$258M</strong> liquidated on Dec 29, bitcoin's <strong>$71.7M</strong> was 64.7% longs. The bounce was futures buying while spot kept selling; futures <a class=\"pulse-term\" href=\"#pulseGlossary\">open interest</a> is about <strong>715k BTC</strong> (about $34.8B, <strong>−8.4%</strong> in 7 days) and the <a class=\"pulse-term\" href=\"#pulseGlossary\">funding rate</a> is slightly positive. Binance BTC outflows averaged <strong>4,346 BTC/day</strong> over 7 days, the lowest since Oct 21 (−30.0% from the prior week), with deposits at <strong>4,793 BTC/day</strong> (−32.4%) — a net <strong>+447 BTC/day</strong>. <a class=\"pulse-term\" href=\"#pulseGlossary\">Stablecoin reserves</a> rose 8% in 30 days to over <strong>$34B</strong> ($1.9B net inflow in December, the most since March 2026). ETFs: Dec 29 <strong>−$12.7M</strong> (IBIT −$14.1M, FBTC +$13.5M), five days <strong>+$359.3M</strong>, 2026 cumulative about <strong>−$7.0B</strong>. <a class=\"pulse-term\" href=\"#pulseGlossary\">Short-term holders</a>' average cost is about <strong>$56.7k</strong>, the <a class=\"pulse-term\" href=\"#pulseGlossary\">realized price</a> about <strong>$49.4k</strong>, and Dec 29 <a class=\"pulse-term\" href=\"#pulseGlossary\">realized P/L</a> showed $684M of losses against $144M of profits (4.75x).",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Today’s easy picture guide",
 "easy_p": "Put the hard numbers down for a moment and look first at <strong>one picture + plain words</strong>.",
 "easy_badge": "Picture as of 2026-12-31 07:25 KST",
 "infog": {
  "kicker": "Bitcoin in plain words",
  "title": "Last day of December — held $47,640, touched $50,000: three numbers to watch today",
  "sub": "Bitcoin was pressed by hawkish minutes, then jumped back to test $50,000 on post-quantum news — today in three simple numbers.",
  "b1_h": "1. Price: $47,640 → $49,191 → about $49,700–50,000 at 07:20 KST",
  "b1_note": "It bounced from $47,640 (held twice in about 10 hours) to $49,191, then surged to $49,700–50,000 after the 07:18 KST news.",
  "lad_high_e": "↑ Ceiling (07:20 news high)",
  "lad_high_v": "about $50,000",
  "lad_now_e": "● Now (07:25 KST)",
  "lad_now_v": "about $49,800",
  "lad_low_e": "↓ Floor (today's low · held twice)",
  "lad_low_v": "$47,640",
  "b1_aria": "Ceiling about 50,000 dollars · now about 49,800 dollars · floor 47,640 dollars",
  "b1_key": "Key point: a close above realized price (~$49,400) and $50,000 would be the first since Dec 9. A close below $47,640 is a new post-Christmas low; lose $47,600 and the Dec 21 low near $44,400 comes into view.",
  "b2_h": "2. Flows: 60% of nearby liquidations are longs below, with $6B of shorts above $49.5K",
  "b2_note": "At 06:05 KST nearby liquidations were $303M of longs below (60%) vs $204M of shorts above (40%). Around 16:00 KST a model flagged over $6B of short liquidations near $49.5K — and the 07:18 surge went straight for them.",
  "m_have": "Longs below $303M (60%)",
  "m_gap": "Shorts above $204M (40%)",
  "m_have_w": "60%",
  "m_gap_w": "40%",
  "m_aria": "Liquidation map: $303M of longs below (60%), $204M of shorts above (40%) — before the surge longs below were the bigger cluster, with $6B of shorts stacked near $49.5K",
  "cap_left": "↑ Short liquidations (above, near $49,500 · about $6B flagged)",
  "cap_right": "↓ Long liquidations (below, biggest $47,891 · $303M)",
  "b3_h": "3. Events: Fed minutes ‘more hikes’ vs ETFs +$359.3M over 5 days, −$7B in 2026",
  "b3_note": "The December FOMC minutes showed almost all officials seeing more hikes possible, and markets price an 83–85% chance for January. ETFs took −$12.7M on Dec 29, ending three straight inflow days, but are +$359.3M over five days and −$7B-ish in 2026 — the first net-outflow year.",
  "d_plus_e": "Last five sessions of ETF flows (Dec 29 −$12.7M)",
  "d_plus_v": "+$359.3M",
  "d_minus_e": "2026 ETF net outflow (first losing year)",
  "d_minus_v": "−$7.0B",
  "d_aria": "Last five sessions of ETF flows +359.3M dollars · 2026 cumulative −7.0B dollars",
  "b4_h": "So here's how to read it now",
  "c1_t": "Up: $49,400 → $50,000 → $50,681",
  "c1_d": "Reclaim realized price (~$49.4k) and close above $50,000 and it is the first time since Dec 9. The Christmas high of $50,681 is the next gate.",
  "c2_t": "Down: $47,640 → $47,600 → $44,400",
  "c2_d": "A close below $47,640 is a fresh post-Christmas low. Lose $47,600 and the Dec 21 low near $44,400 is the next support.",
  "c3_t": "Next: year-end and monthly close Dec 31 · closed Jan 1 · FOMC Jan 26–27",
  "c3_d": "Tonight (US hours on Dec 31) is the last regular session of 2026 and Jan 1 is a holiday. Markets price an 83–85% chance of a hike at the Jan 26–27 meeting.",
  "foot": "Plain-language infographic · Not investment advice · As of 2026-12-31 07:25 KST"
 },
 "figcap": "Figure 1. Last day of December — about <strong>$49,700–50,000</strong> at 07:20 KST, today's low <strong>$47,640</strong> · daytime high <strong>$49,191</strong> · liquidation map longs below <strong>$303M</strong> vs shorts above <strong>$204M</strong> (with $6B of shorts near $49.5K) · ETFs 5 days <strong>+$359.3M</strong> · 2026 <strong>−$7.0B</strong>. Figures as of 2026-12-31 07:25 KST.",
 "sum_k": "3-second summary",
 "sum1_b": "Today's low $47,640 (held twice) → high $49,191 → about $49,700–50,000 at 07:20 KST. +$936 in 30 minutes on the post-quantum news.",
 "sum1_s": "A close above realized price (~$49.4k) and $50,000 would be the first since Dec 9; below $47,640 is a new post-Christmas low, and losing $47,600 opens $44,400.",
 "sum2_b": "Before the surge, nearby liquidations were 60% longs below ($303M) vs $204M of shorts above, with $6B of shorts stacked near $49.5K.",
 "sum2_s": "OI about 715k BTC (−8.4% in 7 days), funding slightly positive, ETFs Dec 29 −$12.7M · 5 days +$359.3M · 2026 −$7.0B.",
 "sum3_b": "Fed minutes hint at ‘more hikes’ · 83–85% odds of a January hike · 10-year 5.07% · Fear &amp; Greed 10.",
 "sum3_s": "S&amp;P 500 −0.84%, dollar index 106.98, miners sold about 100,000 BTC in 2026, bitcoin −44.5% in 2026.",
 "gloss_title": "Hard terms, one line each",
 "gloss": [
  [
   "Post-quantum (quantum resistance)",
   "New signatures that quantum computers cannot easily break. An opt-in: only those who want it move to new addresses"
  ],
  [
   "Spot ETF",
   "A Bitcoin product you buy in a brokerage account. Net inflow = money coming in, net outflow = money leaving"
  ],
  [
   "Realized price",
   "The average purchase price of all Bitcoin. Above it most holders are in profit, below it they are in loss"
  ],
  [
   "Short-term holder (STH)",
   "People who bought recently. Their average cost is about $56.7k, so many are in loss and want to sell into bounces"
  ],
  [
   "Liquidation map",
   "A map of prices where leveraged traders get forced to sell or buy back. Price is drawn to these levels like a magnet"
  ],
  [
   "Open interest (futures & options)",
   "The total of futures and options contracts not yet closed. Bigger means bigger price swings"
  ],
  [
   "Funding rate",
   "The fee longs and shorts pay each other in futures. Positive means longs pay"
  ],
  [
   "Fear &amp; Greed (10)",
   "A 0–100 gauge of market mood. 10 is ‘extreme fear’ — very scared"
  ],
  [
   "FOMC minutes",
   "The record of the US central bank’s rate meeting. Today it carried a hawkish hint of ‘more hikes may be appropriate’"
  ],
  [
   "Neutral rate",
   "The rate that neither heats nor cools the economy. The Fed now puts it at 3.4%, which means more rate pressure"
  ],
  [
   "Realized P/L",
   "Profit and loss at the price coins actually moved. On Dec 29 losses were $684M vs $144M of profits (4.75x)"
  ],
  [
   "Stablecoin reserves",
   "Dollar-pegged coins sitting on exchanges. More of them means more cash waiting to buy"
  ]
 ],
 "views_h": "5 views from people and institutions",
 "views_p": "Key points from public X posts of Dec 30–31, 2026 — open <strong>View original on X</strong> on each card to check directly.",
 "views_badge": "n=5 sample",
 "plain": "In plain words",
 "src": "View original on X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistic · Quantum agreement",
   "date": "2026-12-31",
   "handle": "@Scaramucci",
   "role": "",
   "summary": "Two groups of Bitcoin developers, the Waystone and Hashstone plans, cleared their biggest disagreement today on strengthening Bitcoin's cryptography. They already agreed on a new optional address type, a larger encryption curve and a signature scheme called SHRINCS built to resist quantum computers; the fight was over whether the new addresses could still sign with Bitcoin's current cryptography (secp256k1) alone. Hashstone said yes and Waystone said no — today Waystone said yes while strongly recommending the stronger options. ‘No frozen coins. No forced moves. More protection for those who want it.’ Still ahead are review, code and activation with no date yet. On the Ethereum Foundation's Antonio Sanso saying his team used AI to find a faster attack on two curves, he pushed back: Bitcoin does not use either curve today, it is not independently verified, and ‘faster than the old method’ is not ‘practical’.",
   "plain": "There was a big fear that quantum computers could break Bitcoin. Today the two developer camps narrowed their key disagreement: coins are not frozen or moved by force, and anyone who wants can move to safer addresses."
  },
  {
   "cls": "neu",
   "tag": "Neutral · On-chain data",
   "date": "2026-12-31",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "CryptoQuant on-chain data. As of Dec 29, Binance BTC outflows averaged 4,346 BTC/day over 7 days — the lowest since Oct 21 (4,232 BTC) and 30.0% below the prior week's 6,212 BTC. Deposits also fell to 4,793 BTC/day (−32.4%), so net flow was +447 BTC/day (deposits slightly larger). The 7-day average of active addresses fell to 573.5K, the lowest since Jan 7, 2019 (548.0K), while transactions rose 37.3% to 729.7K/day and transactions per address rose to 1.27 from 0.83. In 13 earlier outflow-trough episodes Bitcoin was higher 30 days later in 8 — a small sample. BTC closed at $48,027 on Dec 29 (+0.1% in 7 days, −19.9% in 30 days).",
   "plain": "Holiday week means coins moving to and from exchanges and network activity are noticeably quiet. A neutral read: too quiet to call a direction."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Institutional options",
   "date": "2026-12-30",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnode: IBIT options now match all crypto options volume combined. Since early 2025, BlackRock's spot bitcoin ETF options climbed near 50% of total open interest, rivaling Deribit, OKX, Bybit and Binance together. Deeper institutional flow tends to dampen daily swings during calm stretches.",
   "plain": "The options market institutions use has grown. When big players come in, prices usually swing less — Bitcoin is becoming that kind of asset too."
  },
  {
   "cls": "def",
   "tag": "Defensive · Daily brief",
   "date": "2026-12-30",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "Overnight BTC slipped to $47,640 (a hair under Monday's $47,646 low), jumped +1.6% in 30 minutes back above $49,000, but was rejected just under $49,200 and drifted to about $48,400 (+1% on the day). The December FOMC minutes out that afternoon were hawkish: almost all officials think more hikes will be needed, a couple liked a 50bp move in December, and most said inflation progress has stalled. Their neutral-rate estimate was raised to 3.4% and the dot plot points to at least two more hikes in 2027. The US 10-year closed at 5.07%. US spot bitcoin ETFs had a small outflow of $12.7M on Dec 29, ending a three-day inflow streak; the last five trading days are +$581M. Futures bought the bounce while spot sellers kept selling; total futures open interest dipped to about 715k BTC, funding cooled but stays slightly positive. The nearby liquidation map is long-heavy: 60% of levels are longs below price ($303M, biggest $47,891) vs $204M of shorts above ($48,817 and $49,350–49,600). Price is below realized price near $49.4k, short-term holders' average cost is about $56.7k, and Fear &amp; Greed is 10. Resistance $48,800–49,200 then $49,350–49,600; support $47,900–48,000 then $47,400–47,700.",
   "plain": "The Fed minutes said rates may go higher, and the bounce stalled at $49,200. ETFs also flipped to a small outflow after one day."
  },
  {
   "cls": "def",
   "tag": "Defensive · Institutional index",
   "date": "2026-12-31",
   "handle": "@xwincapital",
   "role": "",
   "summary": "The XWIN Capital Index (Dec 31, 04:00 JST basis) is 36/100, down 1 point from 37 and still in the ‘mild decline’ band (20–39). It sees ‘signs of improvement in exchange liquidity and large-holder structure’, but notes BTC and ETH spot ETFs turned to net outflows and holder loss burdens remain. BTC $48,890 (+1.14%); Dec 29 spot ETFs −$12.7M (IBIT −$14.1M, FBTC +$13.5M), ending three straight sessions, last five days +$359.3M. Realized price $49,380, adjusted SOPR 0.969, Dec 29 realized loss $684M was 4.75x realized profit of $144M, Fear &amp; Greed 10–13, open interest $34.79B / 716,060 BTC (−8.4% in 7 days). On the other side, Binance stablecoin reserves grew 8% in 30 days to over $34B and December net inflow was $1.9B, the most since March 2026.",
   "plain": "A cautious 36: still a mild decline, but stablecoin cash building on Binance and leverage being cleaned out hint at a changing supply-demand setup for 2027."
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
   "We sampled the 5 public posts about market direction on X (Twitter) from Dec 30–31, 2026, and classified them as optimistic 1 (20%), neutral·watching 2 (40%), cautious·defensive 2 (40%). With only 5 posts (n=5), there is no statistical representativeness; it is a reference indicator for reading the market mood."
  ],
  [
   "Why did Bitcoin rise or fall today?",
   "Overnight into Dec 30 it slid to $47,640, bounced to $49,191, then eased to about $48,400 on the hawkish FOMC minutes at 04:00 KST on Dec 31. Around 07:15–07:20 KST Bitcoin developers published draft BIPs for the post-quantum Waystone plan and narrowed their key disagreement with Hashstone, and price surged to $49,700–50,000 (+$2,000, about +3%). Support: the quantum-news headline, $47,640 holding, 5-day ETF +$359.3M, 24 of 25 days closing below realized price (historic bottom territory), and Binance stablecoin reserves up 8%. Pressure: the FOMC minutes hinting at more hikes and 83–85% January hike odds, the 10-year at 5.07%, the S&amp;P 500 −0.84%, 2026 ETF −$7B, miners selling about 100,000 BTC, and Fear &amp; Greed at 10. Resistance is $49,400–50,000 and $50,681; support is $47,640 and $47,600 (then $44,400)."
  ],
  [
   "Can I decide to trade based on the market pulse alone?",
   "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — bottom similarity (bottom.html), overheat score (peak.html) and halving position (halving.html). This page is not investment advice."
  ],
  [
   "Where can I check the original figures and statements?",
   "The ‘View original on X’ button on each view card takes you straight to the post. Figures are as shown in posts public as of 2026-12-31 07:25 KST; prices and flow data may change afterwards."
  ]
 ],
 "faq3_html": "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — <a href=\"/en/bottom.html\">bottom similarity</a>, <a href=\"/en/peak.html\">overheat score</a> and <a href=\"/en/halving.html\">halving position</a>. This page is not investment advice.",
 "disc_title": "Investor notice · Sources",
 "disc": "This page is information summarising 5 posts publicly available on X (Twitter) on Dec 30–31, 2026 and is not investment advice nor a recommendation to buy or sell. A sample of n=5 has no statistical representativeness. Open the <strong>View original on X</strong> link on each view card to check the original text and context. Quoted figures are as shown in the original posts and may change afterwards. Crypto assets are high-risk and you can lose your entire principal. <a href=\"/en/about.html#disclaimer\">Full disclaimer</a>",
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
 "foot_bottom_l": "Market pulse sources: 5 public X posts of Dec 30–31, 2026 (original link on each card) · sample n=5",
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
 "keywords": "Bitcoin Marktpuls, Bitcoin Stimmung, warum bewegte sich Bitcoin heute, X Twitter Stimmen, Bitcoin Markttemperatur, Quantensicherheit, FOMC-Protokoll, 10-jährige US-Rendite, Spot-ETF, Liquidationskarte, Fear-and-Greed-Index, Stablecoin-Reserven",
 "author": "Chiyong Kim | Betreiber von BT Cycle",
 "tw_title": "Bitcoin-Marktpuls: Warum Bitcoin heute bewegte | BT Cycle",
 "tw_desc": "Gründe für Bitcoins Anstieg und Rückfall und die Anlegerstimmung, ohne Fachjargon in einem Bild und 3 Zeilen erklärt.",
 "art_headline": "Warum bewegte sich Bitcoin heute — Marktpuls aus 5 X-Stimmen (2026-12-31)",
 "art_desc": "Ein Stimmungs-Snapshot, der 5 öffentliche X-(Twitter-)Stimmen vom 30.–31. Dezember 2026 in optimistisch, neutral und defensiv teilt — mit heutiger Markttemperatur, Beweggründen und Zuflüssen.",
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
 "eyebrow": "Bitcoin Marktpuls · 2026-12-31",
 "h1": "Bitcoin heute: <span class=\"hl\">Warum</span> bewegte er sich?",
 "lead": "Wir haben 5 öffentliche Marktstimmen gesammelt, die am 30.–31. Dezember 2026 auf X (Twitter) veröffentlicht wurden, und in <strong>optimistisch, neutral und defensiv</strong> geteilt. Die Stichprobe ist klein (n=5) — bitte nur als Hinweis auf die Stimmung lesen. Unbekannte Begriffe werden unten im <a class=\"pulse-term\" href=\"#easy-picture\">Bildleitfaden</a> in einer Zeile erklärt.",
 "stamp1": "Stand 2026-12-31 07:25 KST",
 "stamp2": "Öffentliche X-Posts, Stichprobe n=5",
 "stamp3": "Keine Anlageberatung",
 "gauge_k": "Heutige Markttemperatur",
 "gauge_verdict": "<span class=\"hl\">Neutral · Defensiv je 40%</span> — $50,000 berührt, nach dem Fed-Protokoll die Post-Quanten-Nachricht",
 "gauge_n": "Stichprobe n=5 · 30.–31. Dez. 2026",
 "gauge_aria": "Stimmungs-Thermometer: optimistisch 1 Post 20%, neutral 2 Posts 40%, defensiv 2 Posts 40% — neutral und defensiv gleichauf bei 40%",
 "gauge_read": "Bitcoin rutschte über Nacht auf <strong>$47,640</strong> (das Montagstief von $47,646 zweimal verteidigt), erholte sich auf <strong>$49,191</strong> und fiel nach dem hawkischen FOMC-Protokoll um 04:00 KST auf rund <strong>$48,400</strong> zurück. Gegen <strong>07:15 KST</strong> veröffentlichten Entwickler Entwürfe (draft BIPs) für den Post-Quanten-Plan Waystone und schlossen ihre größte Meinungsverschiedenheit mit Hashstone — bis <strong>07:20 KST</strong> sprang der Kurs auf rund <strong>$49,700–50,000</strong> (rund <strong>+3%</strong> am Tag). Optimistisch (20%) stützt sich auf @Scaramuccis Einschätzung, dass <strong>die Quanten-Einigung eine große Unsicherheit nimmt — keine eingefrorenen Coins, keine Zwangsumzüge</strong>; Neutral (40%) auf CryptoQuant-Daten, dass <strong>Binance-Abflüsse und Netzwerkaktivität in der Feiertagswoche so ruhig sind wie seit 2019 nicht</strong>, und auf Glassnodes Prüfung, dass <strong>IBIT-Optionen inzwischen allen Krypto-Optionen zusammen entsprechen</strong>; Defensiv (40%) auf den Tagesbericht, dass <strong>das hawkische Protokoll die dreitägige ETF-Zuflussserie beendete und $49,200 die Erholung abwies</strong>, und auf den <strong>XWIN-Index mit 36/100 (leichte Abwärtsbewegung)</strong>.",
 "l_opt": "Optimistisch",
 "l_neu": "Neutral",
 "l_def": "Defensiv",
 "l_opt_n": "1 Post",
 "l_neu_n": "2 Posts",
 "l_def_n": "2 Posts",
 "why_h": "Warum stieg und fiel es heute",
 "why_p": "Gründe für den Anstieg · Gründe für den Rückzug · Kapitalfluss — in drei Karten.",
 "up_badge": "↑ Grund für den Anstieg",
 "up_k": "Post-Quanten-Einigung · $47,640 zweimal gehalten · 5-Tage-ETF +$359.3M",
 "up_num": "+$2,000",
 "up_p": "Bitcoin fiel über Nacht auf <strong>$47,640</strong> (nahe dem Montagstief von <strong>$47,646</strong>) und sprang in 30 Minuten um <strong>+1.6%</strong> auf <strong>$49,191</strong>. Nachdem das hawkische FOMC-Protokoll um 04:00 KST den Kurs auf rund <strong>$48,400</strong> drückte, veröffentlichten Bitcoin-Entwickler gegen <strong>07:15 KST</strong> Entwürfe (draft BIPs) für den <a class=\"pulse-term\" href=\"#pulseGlossary\">Post-Quanten</a>-Plan Waystone und schlossen ihre größte Meinungsverschiedenheit mit dem Rivalen Hashstone; um <strong>07:18–07:20 KST</strong> sprang der Kurs in 30 Minuten um <strong>+$936</strong> auf <strong>$49,700–50,000</strong> (rund <strong>+$2,000</strong>, +3% am Tag). Auf die Nachricht ‘optionale neue Adressen, mehr Sicherheit, keine eingefrorenen Coins, keine Zwangsumzüge’ stiegen die Polymarket-Quoten für ‘$50,000 am 31.12.’ in einer Stunde von <strong>10% auf 42%</strong>. US-<a class=\"pulse-term\" href=\"#pulseGlossary\">Spot-ETFs</a> nahmen am 29. Dez. <strong>−$12.7M</strong> auf und beendeten drei Zuflusstage in Folge, doch die letzten fünf Sitzungen stehen bei <strong>+$359.3M</strong>. Bitcoin schloss an 24 von 25 Tagen unter dem <a class=\"pulse-term\" href=\"#pulseGlossary\">Realized Price</a> (rund <strong>$49.4k</strong>) — ein Signal, das an früheren Bärenmarktböden zu sehen war — und die Binance-<a class=\"pulse-term\" href=\"#pulseGlossary\">Stablecoin-Reserven</a> wuchsen in 30 Tagen um 8% auf über <strong>$34B</strong>.",
 "down_badge": "↓ Grund für den Rückzug",
 "down_k": "Hawkisches FOMC-Protokoll · 10-Jahres-Rendite 5,07% · 2026 ETF −$7B",
 "down_num": "$47,640",
 "down_p": "Das am 31. Dez. um 04:00 KST veröffentlichte Dezember-<a class=\"pulse-term\" href=\"#pulseGlossary\">FOMC-Protokoll</a> war hawkisch. Fast alle Beamten hielten weitere Erhöhungen für wahrscheinlich, zwei erwogen 50bp, und die Mehrheit sagte, der Inflationsfortschritt sei ins Stocken geraten. Die Schätzung der <a class=\"pulse-term\" href=\"#pulseGlossary\">Neutralrate</a> stieg auf 3,4%, und der Dot Plot zeigt mindestens zwei weitere Erhöhungen 2027. Der Markt preist eine <strong>83–85%</strong>-Wahrscheinlichkeit für die Sitzung am 26.–27. Jan. ein. Die US-10-Jahres-Rendite liegt bei <strong>5.07%</strong>, die 30-Jahres bei <strong>5.47%</strong>, der Dollarindex bei <strong>106.98</strong>. S&amp;P 500 <strong>−0.84%</strong> (7,331.44), Nasdaq <strong>−0.83%</strong> (24,729.82), Dow <strong>−0.98%</strong> — Risikoanlagen fielen gemeinsam, dazu KI-Zweifel und Hacker-Sorgen (Coinbase-Weihnachtshack <strong>$87.5M</strong>). Bitcoin steht 2026 bei <strong>−44.5%</strong> und vor dem schlechtesten Jahr seit 2022; der <a class=\"pulse-term\" href=\"#pulseGlossary\">Fear &amp; Greed</a>-Index liegt bei <strong>10 (extreme Angst)</strong>. Weil Mining teurer als der Coin ist, verkauften Miner seit Anfang 2026 rund <strong>100,000 BTC</strong> (2025 insgesamt 30,600 BTC). Widerstand <strong>$48,800–49,200</strong> dann <strong>$49,350–49,600</strong>; Unterstützung <strong>$47,900–48,000</strong> dann <strong>$47,400–47,700</strong>.",
 "flow_badge": "⇄ Kapitalfluss",
 "flow_k": "60% der nahen Liquidationen sind Longs unten ($303M) vs $6B Shorter über $49.5K — der Sprung war ein Short-Squeeze",
 "flow_num": "$303M",
 "flow_p": "Um 06:05 KST war die nahe <a class=\"pulse-term\" href=\"#pulseGlossary\">Liquidationskarte</a> long-lastig: <strong>60%</strong> der Level lagen in Longs unter dem Preis (<strong>$303M</strong>, größter Cluster <strong>$47,891</strong>) gegen <strong>$204M</strong> Shorter darüber (<strong>$48,817</strong>, <strong>$49,350–49,600</strong>). Gegen 16:00 KST zeigte ein Modell jedoch über <strong>$6B</strong> Short-Liquidationen bei <strong>$49.5K</strong>, und der Sprung um 07:18 KST zwang diese Shorter zum Rückkauf. Von <strong>$258M</strong> Liquidationen am 29. Dez. waren bei Bitcoin <strong>$71.7M</strong> zu 64,7% Longs. Die Erholung war Futures-Kauf bei weiterem Spot-Verkauf; das Futures-<a class=\"pulse-term\" href=\"#pulseGlossary\">Open Interest</a> liegt bei rund <strong>715k BTC</strong> (rund $34.8B, <strong>−8.4%</strong> in 7 Tagen), die <a class=\"pulse-term\" href=\"#pulseGlossary\">Funding Rate</a> leicht positiv. Binance-BTC-Abflüsse lagen im 7-Tage-Schnitt bei <strong>4,346 BTC/Tag</strong> — tiefster Stand seit 21. Okt. (−30,0% zur Vorwoche), Einzahlungen bei <strong>4,793 BTC/Tag</strong> (−32,4%), Nettofluss <strong>+447 BTC/Tag</strong>. <a class=\"pulse-term\" href=\"#pulseGlossary\">Stablecoin-Reserven</a> stiegen in 30 Tagen um 8% auf über <strong>$34B</strong> ($1.9B Nettozufluss im Dezember, meiste seit März 2026). ETFs: 29. Dez. <strong>−$12.7M</strong> (IBIT −$14.1M, FBTC +$13.5M), fünf Tage <strong>+$359.3M</strong>, 2026 kumuliert rund <strong>−$7.0B</strong>. Der Durchschnittspreis von <a class=\"pulse-term\" href=\"#pulseGlossary\">Kurzfristhaltern</a> liegt bei rund <strong>$56.7k</strong>, der <a class=\"pulse-term\" href=\"#pulseGlossary\">Realized Price</a> bei rund <strong>$49.4k</strong>, und am 29. Dez. standen beim <a class=\"pulse-term\" href=\"#pulseGlossary\">Realized P/L</a> $684M Verluste gegen $144M Gewinne (4,75x).",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Heutige Bild-Erklärung — ganz einfach",
 "easy_p": "Die schwierigen Zahlen kurz beiseitelegen und zuerst <strong>ein Bild + einfache Worte</strong> ansehen.",
 "easy_badge": "Bildstand 2026-12-31 07:25 KST",
 "infog": {
  "kicker": "Bitcoin im Klartext",
  "title": "Letzter Tag im Dezember — $47,640 gehalten, $50,000 berührt: drei Zahlen für heute",
  "sub": "Von hawkischen Protokollen gedrückt, dann dank Post-Quanten-Nachricht zurück an $50,000 — heute in drei einfachen Zahlen.",
  "b1_h": "1. Kurs: $47,640 → $49,191 → gegen 07:20 KST rund $49,700–50,000",
  "b1_note": "Von $47,640 (in etwa 10 Stunden zweimal gehalten) auf $49,191 erholt, nach der Nachricht um 07:18 KST auf $49,700–50,000 gesprungen.",
  "lad_high_e": "↑ Decke (Hoch nach der Nachricht, 07:20)",
  "lad_high_v": "rund $50,000",
  "lad_now_e": "● Jetzt (07:25 KST)",
  "lad_now_v": "rund $49,800",
  "lad_low_e": "↓ Boden (Tagestief · zweimal gehalten)",
  "lad_low_v": "$47,640",
  "b1_aria": "Decke rund 50.000 Dollar · jetzt rund 49.800 Dollar · Boden 47.640 Dollar",
  "b1_key": "Kernpunkt: Ein Schluss über Realized Price (~$49,400) und $50,000 wäre der erste seit dem 9. Dez. Schluss unter $47,640 = neues Nach-Weihnachts-Tief; unter $47,600 rückt das Dez.-21-Tief bei rund $44,400 ins Bild.",
  "b2_h": "2. Zuflüsse: 60% der nahen Liquidationen sind Longs unten, über $49.5K stehen $6B Shorter",
  "b2_note": "Um 06:05 KST: $303M Longs unten (60%) vs $204M Shorter oben (40%). Gegen 16:00 KST meldete ein Modell über $6B Short-Liquidationen bei $49.5K — und der Sprung um 07:18 KST zielte genau dorthin.",
  "m_have": "Longs unten $303M (60%)",
  "m_gap": "Shorter oben $204M (40%)",
  "m_have_w": "60%",
  "m_gap_w": "40%",
  "m_aria": "Liquidationskarte: $303M Longs unten (60%), $204M Shorter oben (40%) — vor dem Sprung waren Longs unten größer, bei $49.5K lagen $6B Shorter",
  "cap_left": "↑ Short-Liquidationen (oben nahe $49,500 · rund $6B gemeldet)",
  "cap_right": "↓ Long-Liquidationen (unten, größter $47,891 · $303M)",
  "b3_h": "3. Ereignisse: Fed-Protokoll ‘mehr Erhöhungen’ vs ETFs +$359.3M in 5 Tagen, 2026 −$7B",
  "b3_note": "Das Dezember-FOMC-Protokoll sah bei fast allen Beamten weitere Erhöhungen als möglich; der Markt preist 83–85% für Januar. ETFs: 29. Dez. −$12.7M und damit Ende der dreitägigen Zuflussserie, aber +$359.3M in fünf Tagen und rund −$7B in 2026 — das erste Nettoabflussjahr.",
  "d_plus_e": "Letzte fünf Sitzungen ETF-Zuflüsse (29. Dez. −$12.7M)",
  "d_plus_v": "+$359.3M",
  "d_minus_e": "2026 ETF-Nettoabfluss (erstes Verlustjahr)",
  "d_minus_v": "−$7.0B",
  "d_aria": "Letzte fünf Sitzungen ETF +359,3M Dollar · 2026 kumuliert −7,0B Dollar",
  "b4_h": "So liest man das jetzt",
  "c1_t": "Oben: $49,400 → $50,000 → $50,681",
  "c1_d": "Realized Price (~$49.4k) zurückerobern und über $50,000 schließen — das wäre das erste Mal seit dem 9. Dez. Das Weihnachtshoch von $50,681 ist die nächste Hürde.",
  "c2_t": "Unten: $47,640 → $47,600 → $44,400",
  "c2_d": "Schluss unter $47,640 = neues Nach-Weihnachts-Tief. Unter $47,600 ist das Dez.-21-Tief bei rund $44,400 die nächste Unterstützung.",
  "c3_t": "Nächste Termine: Jahres- und Monatsschluss 31.12. · 1.1. Feiertag · FOMC 26.–27. Jan.",
  "c3_d": "Heute Abend (US-Handelszeit am 31. Dez.) ist die letzte reguläre Sitzung 2026, am 1. Jan. ist Feiertag. Der Markt preist 83–85% für eine Erhöhung am 26.–27. Jan. ein.",
  "foot": "Bildleitfaden · Keine Anlageberatung · Stand 2026-12-31 07:25 KST"
 },
 "figcap": "Abbildung 1. Prüfung am letzten Dezembertag — gegen 07:20 KST rund <strong>$49,700–50,000</strong>, Tagestief <strong>$47,640</strong> · Tageshoch <strong>$49,191</strong> · Liquidationskarte Longs unten <strong>$303M</strong> vs Shorter oben <strong>$204M</strong> ($6B Shorter bei $49.5K) · ETFs 5 Tage <strong>+$359.3M</strong> · 2026 <strong>−$7.0B</strong>. Zahlenstand 2026-12-31 07:25 KST.",
 "sum_k": "3-Sekunden-Zusammenfassung",
 "sum1_b": "Tagestief $47,640 (zweimal gehalten) → Hoch $49,191 → gegen 07:20 KST rund $49,700–50,000. +$936 in 30 Minuten nach der Post-Quanten-Nachricht.",
 "sum1_s": "Schluss über Realized Price (~$49.4k) und $50,000 wäre der erste seit dem 9. Dez.; unter $47,640 neues Nach-Weihnachts-Tief, unter $47,600 winkt $44,400.",
 "sum2_b": "Vor dem Sprung: 60% der nahen Liquidationen Longs unten ($303M) vs $204M Shorter oben, bei $49.5K lagen $6B Shorter.",
 "sum2_s": "OI rund 715k BTC (7 Tage −8,4%), Funding leicht positiv, ETFs 29. Dez. −$12.7M · 5 Tage +$359.3M · 2026 −$7.0B.",
 "sum3_b": "Fed-Protokoll deutet ‘mehr Erhöhungen’ an · 83–85% für Januar · 10-Jahres 5,07% · Fear &amp; Greed 10.",
 "sum3_s": "S&amp;P 500 −0,84%, Dollarindex 106,98, Miner verkauften 2026 rund 100.000 BTC, Bitcoin −44,5% in 2026.",
 "gloss_title": "Schwierige Begriffe, in einer Zeile einfach",
 "gloss": [
  [
   "Post-Quanten (Quantensicherheit)",
   "Neue Signaturen, die Quantencomputer nicht leicht brechen. Freiwillig: Nur wer will, wechselt auf neue Adressen"
  ],
  [
   "Spot-ETF",
   "Ein Bitcoin-Produkt, das man im Wertpapierdepot kauft. Nettozufluss = Geld kommt rein, Nettoabfluss = Geld geht raus"
  ],
  [
   "Realized Price",
   "Der durchschnittliche Kaufpreis aller Bitcoin. Darüber sind die meisten im Gewinn, darunter im Verlust"
  ],
  [
   "Kurzfristhalter (STH)",
   "Menschen, die kürzlich gekauft haben. Ihr Durchschnittspreis liegt bei rund $56.7k — viele im Verlust und verkaufen in Erholungen"
  ],
  [
   "Liquidationskarte",
   "Eine Karte der Kurse, an denen gehebelte Trader zwangsweise verkaufen oder zurückkaufen müssen. Der Kurs wird wie von einem Magneten angezogen"
  ],
  [
   "Open Interest (Futures & Optionen)",
   "Die Summe aller noch offenen Futures- und Optionskontrakte. Mehr heißt größere Kursschwankungen"
  ],
  [
   "Funding Rate",
   "Die Gebühr, die Longs und Shorts bei Futures einander zahlen. Positiv heißt: Longs zahlen"
  ],
  [
   "Fear &amp; Greed (10)",
   "Ein 0–100-Thermometer der Marktstimmung. 10 ist ‘extreme Angst’ — sehr verängstigt"
  ],
  [
   "FOMC-Protokoll",
   "Das Protokoll der Zinssitzung der US-Notenbank. Heute kam das hawkische Signal ‘weitere Erhöhungen könnten angemessen sein’"
  ],
  [
   "Neutralrate",
   "Der Zins, der die Wirtschaft weder anheizt noch bremst. Die Fed setzt ihn jetzt mit 3,4% an — das bedeutet mehr Zinsdruck"
  ],
  [
   "Realized P/L",
   "Gewinn und Verlust zu dem Preis, zu dem Coins tatsächlich bewegt wurden. Am 29. Dez. standen $684M Verluste gegen $144M Gewinne (4,75x)"
  ],
  [
   "Stablecoin-Reserven",
   "Dollar-gekoppelte Coins, die auf Börsen liegen. Mehr davon heißt mehr Bargeld, das auf einen Kauf wartet"
  ]
 ],
 "views_h": "5 Stimmen von Personen und Institutionen",
 "views_p": "Kernpunkte öffentlicher X-Posts vom 30.–31. Dezember 2026 — öffne auf jeder Karte <strong>Original auf X ansehen</strong>, um direkt zu prüfen.",
 "views_badge": "n=5 Stichprobe",
 "plain": "Einfach gesagt",
 "src": "Original auf X ansehen ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistisch · Quanten-Einigung",
   "date": "2026-12-31",
   "handle": "@Scaramucci",
   "role": "",
   "summary": "Zwei Gruppen von Bitcoin-Entwicklern, die Pläne Waystone und Hashstone, haben heute ihre größte Meinungsverschiedenheit zur Stärkung der Bitcoin-Kryptografie beigelegt. Über eine neue optionale Adressart, eine größere Verschlüsselungskurve und ein Signaturverfahren namens SHRINCS, das gegen Quantencomputer bestehen soll, waren sie sich bereits einig; gestritten wurde darüber, ob Nutzer der neuen Adressen weiterhin allein mit der heutigen Bitcoin-Signatur (secp256k1) signieren dürfen. Hashstone sagte ja, Waystone nein — heute sagte Waystone ja und empfahl die stärkeren Optionen nachdrücklich. ‘Keine eingefrorenen Coins. Keine Zwangsumzüge. Mehr Schutz für die, die ihn wollen.’ Prüfung, Code und Aktivierung stehen noch aus, ein Datum gibt es nicht. Zur Aussage von Antonio Sanso von der Ethereum Foundation, sein Team habe per KI einen schnelleren Angriff auf zwei Kurven gefunden, entgegnete er: Bitcoin nutze heute keine dieser Kurven, es sei nicht unabhängig geprüft, und ‘schneller als die alte Methode’ sei nicht ‘praktisch’.",
   "plain": "Die Angst war groß, dass Quantencomputer Bitcoin brechen könnten. Heute haben die zwei Entwicklerlager ihren Hauptstreitpunkt verkleinert: nichts wird eingefroren oder zwangsweise bewegt, und wer will, kann auf sicherere Adressen umziehen."
  },
  {
   "cls": "neu",
   "tag": "Neutral · On-Chain-Daten",
   "date": "2026-12-31",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "CryptoQuant-On-Chain-Daten. Stand 29. Dez. lagen Binance-BTC-Abflüsse im 7-Tage-Schnitt bei 4.346 BTC/Tag — der tiefste Stand seit dem 21. Okt. (4.232 BTC) und 30,0% unter der Vorwoche (6.212 BTC). Die Einzahlungen fielen ebenfalls auf 4.793 BTC/Tag (−32,4%), der Nettofluss lag bei +447 BTC/Tag (Einzahlungen etwas höher). Der 7-Tage-Schnitt der aktiven Adressen sank auf 573,5K, den tiefsten Stand seit dem 7. Jan. 2019 (548,0K), während die Transaktionen um 37,3% auf 729,7K/Tag stiegen und Transaktionen pro Adresse von 0,83 auf 1,27 zunahmen. In 13 früheren Abflusstälern stand Bitcoin 30 Tage später in 8 Fällen höher — kleine Stichprobe. BTC schloss am 29. Dez. bei $48,027 (+0,1% auf 7 Tage, −19,9% auf 30 Tage).",
   "plain": "In der Feiertagswoche sind Coin-Bewegungen zu und von Börsen und die Netzwerkaktivität auffällig ruhig. Ein neutraler Blick: zu ruhig für eine Richtungsaussage."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Institutionelle Optionen",
   "date": "2026-12-30",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnode: IBIT-Optionen entsprechen inzwischen dem gesamten Krypto-Optionsvolumen zusammen. Seit Anfang 2025 stiegen die Optionen von BlackRocks Spot-Bitcoin-ETF auf knapp 50% des gesamten Open Interest — vergleichbar mit Deribit, OKX, Bybit und Binance zusammen. Tieferer institutioneller Fluss dämpft tägliche Schwankungen in ruhigen Phasen.",
   "plain": "Der Optionsmarkt der Institutionen ist gewachsen. Wenn große Spieler dabei sind, schwankt der Kurs meist weniger — Bitcoin wird auch so ein Asset."
  },
  {
   "cls": "def",
   "tag": "Defensiv · Tagesbericht",
   "date": "2026-12-30",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "Über Nacht rutschte BTC auf $47,640 (knapp unter dem Montagstief von $47,646), sprang in 30 Minuten +1,6% zurück über $49,000, wurde aber knapp unter $49,200 abgewiesen und fiel auf rund $48,400 zurück (+1% zum Vortag). Das am US-Nachmittag veröffentlichte Dezember-FOMC-Protokoll war hawkisch: Fast alle Beamten halten weitere Erhöhungen für nötig, zwei fanden im Dezember auch 50bp vertretbar, und die Mehrheit sagte, der Inflationsfortschritt sei ins Stocken geraten. Die Neutralrate-Schätzung wurde auf 3,4% angehoben, der Dot Plot zeigt mindestens zwei weitere Erhöhungen 2027. Die US-10-Jahres-Rendite schloss bei 5,07%. US-Spot-Bitcoin-ETFs hatten am 29. Dez. einen kleinen Abfluss von $12,7M — Ende einer dreitägigen Zuflussserie; die letzten fünf Handelstage stehen bei +$581M. Futures kauften die Erholung, Spot-Verkäufer verkauften weiter; das gesamte Futures-Open-Interest sank auf rund 715k BTC, das Funding kühlte ab, bleibt aber leicht positiv. Die nahe Liquidationskarte ist long-lastig: 60% der Level sind Longs unter dem Preis ($303M, größter $47,891) gegen $204M Shorter darüber ($48,817 und $49,350–49,600). Der Kurs liegt unter dem Realized Price von rund $49,4k, der Durchschnittspreis von Kurzfristhaltern bei rund $56,7k, Fear &amp; Greed bei 10. Widerstand $48,800–49,200 dann $49,350–49,600; Unterstützung $47,900–48,000 dann $47,400–47,700.",
   "plain": "Die Fed-Protokolle sagten, die Zinsen könnten weiter steigen — die Erholung stoppte bei $49,200. Auch die ETFs drehten nach einem Tag auf leichten Abfluss."
  },
  {
   "cls": "def",
   "tag": "Defensiv · Institutioneller Index",
   "date": "2026-12-31",
   "handle": "@xwincapital",
   "role": "",
   "summary": "Der XWIN Capital Index (Stand 31. Dez., 04:00 JST) liegt bei 36/100, 1 Punkt unter den 37 vom Vortag, weiter im Band ‘leichte Abwärtsbewegung’ (20–39). Er sieht ‘Anzeichen einer Erholung der Börsenliquidität und der Großanleger-Struktur’, doch BTC- und ETH-Spot-ETFs drehten auf Nettoabflüsse und die Verlustlast der Halter bleibt. BTC $48,890 (+1,14%); Spot-ETFs am 29. Dez. −$12,7M (IBIT −$14,1M, FBTC +$13,5M), Ende von drei Sitzungen in Folge, letzte fünf Tage +$359,3M. Realized Price $49.380, adjustierter SOPR 0,969, realisierter Verlust am 29. Dez. $684M — 4,75x des realisierten Gewinns von $144M, Fear &amp; Greed 10–13, Open Interest $34,79B / 716.060 BTC (−8,4% auf 7 Tage). Andererseits wuchsen Binance' Stablecoin-Reserven in 30 Tagen um 8% auf über $34B, der Dezember-Nettozufluss lag bei $1,9B — der höchste seit März 2026.",
   "plain": "Ein vorsichtiger 36er: noch leichte Abwärtsbewegung, aber aufgestockte Stablecoin-Reserven auf Binance und abgebaute Hebel deuten auf einen sich wandelnden Angebots-Nachfrage-Rahmen für 2027."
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
   "Wie werden die Prozentsätze optimistisch, neutral und defensiv im Marktpuls berechnet?",
   "Wir haben 5 öffentliche Posts zur Marktrichtung auf X (Twitter) vom 30.–31. Dezember 2026 als Stichprobe genommen und als optimistisch 1 (20%), neutral·abwartend 2 (40%), vorsichtig·defensiv 2 (40%) eingestuft. Bei nur 5 Posts (n=5) gibt es keine statistische Repräsentativität; es ist ein Hinweisindikator für die Marktstimmung."
  ],
  [
   "Warum stieg oder fiel Bitcoin heute?",
   "Über Nacht zum 30. Dez. fiel Bitcoin auf $47,640, erholte sich auf $49,191 und sackte nach dem hawkischen FOMC-Protokoll um 04:00 KST am 31. Dez. auf rund $48,400. Gegen 07:15–07:20 KST veröffentlichten Bitcoin-Entwickler Entwürfe (draft BIPs) für den Post-Quanten-Plan Waystone und näherten sich bei ihrem Hauptstreitpunkt Hashstone an — der Kurs sprang auf $49,700–50,000 (+$2.000, rund +3%). Stützen: die Quanten-News, $47,640 hielt, 5-Tage-ETF +$359,3M, 24 von 25 Tagen Schluss unter Realized Price (historisches Bodenrevier), Binance-Stablecoin-Reserven +8%. Belastungen: FOMC-Protokoll mit Hinweis auf weitere Erhöhungen und 83–85% für Januar, 10-Jahres 5,07%, S&amp;P 500 −0,84%, 2026 ETF −$7B, Miner mit rund 100.000 BTC Verkäufen, Fear &amp; Greed 10. Widerstand $49,400–50,000 und $50,681; Unterstützung $47,640 und $47,600 (dann $44,400)."
  ],
  [
   "Kann ich allein anhand des Marktpulses handeln?",
   "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist Referenzmaterial. Prüfen Sie Ihre eigentliche Entscheidung zusammen mit den Langfrist-Indikatoren von BT Cycle — Bodensimilarität (bottom.html), Überhitzungsscore (peak.html) und Halving-Position (halving.html). Diese Seite ist keine Anlageberatung."
  ],
  [
   "Wo kann ich die zitierten Zahlen und Aussagen prüfen?",
   "Der Button ‘Original auf X ansehen’ auf jeder Karte führt direkt zum Post. Die Zahlen sind Stand der Posts, die bis 2026-12-31 07:25 KST öffentlich waren; Kurse und Flussdaten können sich danach ändern."
  ]
 ],
 "faq3_html": "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche Entscheidung mit den Langfrist-Indikatoren von BT Cycle — <a href=\"/de/bottom.html\">Bodenähnlichkeit</a>, <a href=\"/de/peak.html\">Überhitzungs-Score</a>, <a href=\"/de/halving.html\">Halving-Position</a> — gegenprüfen. Diese Seite ist keine Anlageberatung.",
 "disc_title": "Anlegerhinweis · Quellenangabe",
 "disc": "Diese Seite fasst 5 öffentlich auf X (Twitter) am 30.–31. Dezember 2026 veröffentlichte Posts zusammen. Sie ist keine Anlageberatung und keine Kauf- oder Verkaufsempfehlung. Eine Stichprobe von n=5 hat keine statistische Repräsentativität. Öffne den Link <strong>Original auf X ansehen</strong> auf jeder Karte, um Originaltext und Kontext zu prüfen. Zitierte Zahlen entsprechen den Originalposts und können sich ändern. Krypto-Assets sind hochriskant, ein Totalverlust ist möglich. <a href=\"/de/about.html#disclaimer\">Vollständiger Haftungsausschluss</a>",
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
 "foot_bottom_l": "Quellen des Marktpulses: 5 öffentliche X-Posts vom 30.–31. Dez. 2026 (Originallink auf jeder Karte) · Stichprobe n=5",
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
 "keywords": "ビットコイン市場パルス, ビットコイン心理, 今日ビットコインが動いた理由, X ツイッターの視点, ビットコイン市場温度, 耐量子, FOMC議事録, 10年債利回り, 現物ETF, 清算マップ, 恐怖貪欲指数, ステーブルコイン準備高",
 "author": "Chiyong Kim | BT Cycle 運営者",
 "tw_title": "ビットコイン市場パルス：今日なぜ動いた？ | BT Cycle",
 "tw_desc": "ビットコイン上昇・下落の理由と投資家心理を、むずかしい言葉なしで図と3行でやさしく見る毎朝のブリーフィングです。",
 "art_headline": "今日ビットコインはなぜ動いたか — Xの視点5件で見る市場パルス（2026-12-31）",
 "art_desc": "2026-12-30〜31にX（ツイッター）で公開された視点5件を楽観・中立・防御に分け、今日の市場温度・上下の理由・需給ポイントをまとめた市場心理スナップショット。",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-31",
 "h1": "今日のビットコイン、<span class=\"hl\">なぜ</span>動いた？",
 "lead": "X（ツイッター）に2026-12-30〜31に公開された市場の視点5件を集め、<strong>楽観・中立・防御</strong>に分けました。標本が小さい（n=5）ので、雰囲気を読む参考程度にご覧ください。初めて見る用語は下の<a class=\"pulse-term\" href=\"#easy-picture\">やさしい図解</a>で一行にまとめています。",
 "stamp1": "基準 2026-12-31 07:25 KST",
 "stamp2": "X 公開投稿サンプル n=5",
 "stamp3": "投資助言ではありません",
 "gauge_k": "今日の市場温度",
 "gauge_verdict": "<span class=\"hl\">中立・防御 各40%</span> — $50,000にタッチ、FOMC議事録のあと耐量子のニュース",
 "gauge_n": "標本 n=5 · 2026-12-30〜31",
 "gauge_aria": "市場の見方温度計：楽観1件20%、中立2件40%、防御2件40% — 中立と防御が40%で同率",
 "gauge_read": "12/30の夜間に<strong>$47,640</strong>まで下げたあと（月曜安値$47,646付近を2回防衛）、<strong>$49,191</strong>まで反発し、04:00 KSTのタカ派的なFOMC議事録で<strong>$48,400</strong>付近に押し戻されました。そこへ<strong>07:15 KST</strong>ごろ、開発者たちが耐量子計画ウェイストーンの草案BIPを公開しハッシュストーンとの最大の対立点を解消したと伝わると、<strong>07:20 KST</strong>には<strong>$49,700〜50,000</strong>まで急伸（1日<strong>+3%</strong>前後）。楽観（20%）は「<strong>耐量子の合意で大きな不確実性がひとつ減った。コイン凍結も強制移動もなし</strong>」という@Scaramucciの評価に、中立（40%）は「<strong>連休中はバイナンスの流出とネットワーク活動が2019年以来の低水準</strong>」というCryptoQuantのオンチェーンデータと「<strong>IBITのオプションが全暗号資産オプションに匹敵</strong>」というGlassnodeの点検に、防御（40%）は「<strong>タカ派議事録でETFの3日連続流入が終了、$49,200で拒否</strong>」というデイリーブリーフと「<strong>XWIN指数36/100（やや下落）</strong>」に立っています。",
 "l_opt": "楽観",
 "l_neu": "中立",
 "l_def": "防御",
 "l_opt_n": "1件",
 "l_neu_n": "2件",
 "l_def_n": "2件",
 "why_h": "今日なぜ上がった・下がった",
 "why_p": "上がった材料 · 戻された材料 · 需給 — 3枚でまとめました。",
 "up_badge": "↑ 上がった理由",
 "up_k": "耐量子の合意ニュース · $47,640を2回防衛 · 5日間ETF +$359.3M",
 "up_num": "+$2,000",
 "up_p": "12/30の夜に<strong>$47,640</strong>まで下げましたが（月曜安値<strong>$47,646</strong>付近）、30分で<strong>+1.6%</strong>反発し<strong>$49,191</strong>まで上昇。04:00 KSTのタカ派議事録で<strong>$48,400</strong>付近に押されたあと、<strong>07:15 KST</strong>ごろビットコイン開発者が<a class=\"pulse-term\" href=\"#pulseGlossary\">耐量子</a>計画ウェイストーン（Waystone）の草案BIPを公開し、競合案ハッシュストーン（Hashstone）との最大の対立点を解消したと伝わり、<strong>07:18〜07:20 KST</strong>に30分で<strong>+$936</strong>急伸、<strong>$49,700〜50,000</strong>まで上げました（1日<strong>+$2,000</strong>・+3%前後）。「コインを凍結・強制移動させず、希望者は新しいアドレスでより安全に」という発表で、Polymarketの「12/31に$50,000到達」の確率も1時間で<strong>10%→42%</strong>に跳ねました。米国の<a class=\"pulse-term\" href=\"#pulseGlossary\">現物ETF</a>は12/29に<strong>−$12.7M</strong>で3営業日連続流入が途切れましたが、直近5営業日は<strong>+$359.3M</strong>です。<a class=\"pulse-term\" href=\"#pulseGlossary\">実現価格</a>（約<strong>$49.4k</strong>）を25日中24日下回って引けたのは過去の弱気相場の底で出たシグナルで、バイナンスの<a class=\"pulse-term\" href=\"#pulseGlossary\">ステーブルコイン準備高</a>は30日で8%増え<strong>$34B</strong>を超えました。",
 "down_badge": "↓ 戻された理由",
 "down_k": "タカ派FOMC議事録 · 10年債5.07% · 2026年ETF −$7B",
 "down_num": "$47,640",
 "down_p": "12/31 04:00 KSTに公開された12月の<a class=\"pulse-term\" href=\"#pulseGlossary\">FOMC議事録</a>はタカ派でした。ほぼ全委員が追加利上げが適切になり得ると見て、2人は50bpも検討し、多数は物価の進展が止まったと判断しました。<a class=\"pulse-term\" href=\"#pulseGlossary\">中立金利</a>の推定は3.4%に上がり、ドットプロットは2027年に最低2回の追加利上げを示します。市場は1/26〜27会合の利上げ確率を<strong>83〜85%</strong>織り込んでいます。米10年債は<strong>5.07%</strong>、30年債は<strong>5.47%</strong>、ドル指数は<strong>106.98</strong>。S&amp;P 500 <strong>−0.84%</strong>（7,331.44）、ナスダック<strong>−0.83%</strong>（24,729.82）、ダウ<strong>−0.98%</strong>とリスク資産がそろって下がり、AIへの疑問やハッキング懸念（コインベースのクリスマスハッキング<strong>$87.5M</strong>）も重荷です。2026年のビットコインは<strong>−44.5%</strong>で2022年以来の最悪の年を迎えようとしており、<a class=\"pulse-term\" href=\"#pulseGlossary\">恐怖貪欲指数</a>は<strong>10（極度の恐怖）</strong>です。採掘コストがコイン価格を上回り、マイナーは2026年初以降に約<strong>100,000 BTC</strong>を売却しました（2025年通年30,600 BTC）。抵抗は<strong>$48,800〜49,200</strong>→<strong>$49,350〜49,600</strong>、支持は<strong>$47,900〜48,000</strong>→<strong>$47,400〜47,700</strong>です。",
 "flow_badge": "⇄ 需給ポイント",
 "flow_k": "直近の清算60%は下のロング$303M vs $49.5K上のショート$6B — 急騰はショートスクイーズ",
 "flow_num": "$303M",
 "flow_p": "06:05 KST時点の直近の<a class=\"pulse-term\" href=\"#pulseGlossary\">清算マップ</a>は下のロングが<strong>60%</strong>（<strong>$303M</strong>、最大クラスター<strong>$47,891</strong>）、上のショートは<strong>$204M</strong>（<strong>$48,817</strong>・<strong>$49,350〜49,600</strong>）でロング側が重い状態でした。ところが16:00 KSTごろ<strong>$49.5K</strong>付近にショート清算が<strong>$6B</strong>超積まれているとの観測があり、07:18 KSTの急騰で上のショートが強制買い戻しに巻き込まれました。12/29の1日清算<strong>$258M</strong>のうちビットコイン<strong>$71.7M</strong>は64.7%がロングでした。反発は先物買い・現物売りで、先物<a class=\"pulse-term\" href=\"#pulseGlossary\">未決済建玉</a>は約<strong>715k BTC</strong>（約$34.8B、7日<strong>−8.4%</strong>）、<a class=\"pulse-term\" href=\"#pulseGlossary\">ファンディングレート</a>はわずかにプラスです。バイナンスのBTC流出は7日平均<strong>4,346 BTC/日</strong>で10/21以来の低水準（前週比<strong>−30.0%</strong>）、入金は<strong>4,793 BTC/日</strong>（−32.4%）で純流れは<strong>+447 BTC/日</strong>。<a class=\"pulse-term\" href=\"#pulseGlossary\">ステーブルコイン準備高</a>は30日で8%増え<strong>$34B</strong>を超え（12月の純流入$1.9Bは2026年3月以来最高）、ETFは12/29 <strong>−$12.7M</strong>（IBIT −$14.1M・FBTC +$13.5M）、5営業日<strong>+$359.3M</strong>、2026年累計は約<strong>−$7.0B</strong>です。<a class=\"pulse-term\" href=\"#pulseGlossary\">短期保有者</a>の平均取得単価は<strong>$56.7k</strong>、<a class=\"pulse-term\" href=\"#pulseGlossary\">実現価格</a>は約<strong>$49.4k</strong>で、12/29の<a class=\"pulse-term\" href=\"#pulseGlossary\">実現損益</a>は損失$684M対利益$144M（4.75倍）でした。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日のやさしい図解",
 "easy_p": "難しい数字はいったん脇に置いて、<strong>図1枚＋やさしい言葉</strong>で先に見ます。",
 "easy_badge": "図の基準 2026-12-31 07:25 KST",
 "infog": {
  "kicker": "やさしいビットコイン図解",
  "title": "12月最後の日 — $47,640を守り$50,000にタッチ、今日見る数字3つ",
  "sub": "タカ派議事録に押されたあと、耐量子の合意ニュースで$50,000を再び叩いたビットコイン — 今日を3つの数字で。",
  "b1_h": "1. 価格: $47,640 → $49,191 → 07:20 KST 約$49,700〜50,000",
  "b1_note": "夜間に$47,640（約10時間で2回防衛）から反発し$49,191まで上昇、07:18 KSTのニュース後に$49,700〜50,000まで急伸しました。",
  "lad_high_e": "↑ 天井（07:20 ニュース高値）",
  "lad_high_v": "約$50,000",
  "lad_now_e": "● いま（07:25 KST）",
  "lad_now_v": "約$49,800",
  "lad_low_e": "↓ 底（今日の安値・2回防衛）",
  "lad_low_v": "$47,640",
  "b1_aria": "天井 約50,000ドル · いま 約49,800ドル · 底 47,640ドル",
  "b1_key": "ポイント: 実現価格（〜$49,400）と$50,000の上で引ければ12/9以来はじめて。$47,640の下で引くとクリスマス後の安値更新、$47,600を失うと12/21安値の約$44,400が見えてきます。",
  "b2_h": "2. 需給: 直近の清算は下のロング60%、その上の$49.5Kにショート$6B",
  "b2_note": "06:05 KST時点で下のロング$303M（60%）vs 上のショート$204M（40%）。16:00 KSTごろ$49.5K付近にショート清算約$6Bが積まれているとの観測があり、07:18の急騰がそこを狙いました。",
  "m_have": "下のロング $303M (60%)",
  "m_gap": "上のショート $204M (40%)",
  "m_have_w": "60%",
  "m_gap_w": "40%",
  "m_aria": "清算マップ: 下のロング303Mドル(60%)、上のショート204Mドル(40%) — 急騰前は下が大きく、$49.5K上にショート6Bが積まれていた",
  "cap_left": "↑ ショート清算（上 $49,500付近・約$6B観測）",
  "cap_right": "↓ ロング清算（下 最大$47,891・$303M）",
  "b3_h": "3. イベント: Fed議事録「追加利上げ」 vs ETF 5日+$359.3M・2026年−$7B",
  "b3_note": "12月FOMC議事録はほぼ全委員が追加利上げの可能性を見ており、1月の利上げ確率は83〜85%。ETFは12/29 −$12.7Mで3日連続流入が途切れましたが5営業日合計は+$359.3M、2026年は初の純流出の年（−$7B台）です。",
  "d_plus_e": "直近5営業日ETF（12/29 −$12.7M）",
  "d_plus_v": "+$359.3M",
  "d_minus_e": "2026年ETF純流出（初の赤字年）",
  "d_minus_v": "−$7.0B",
  "d_aria": "直近5営業日ETF +359.3Mドル · 2026年累計 −7.0Bドル",
  "b4_h": "だから今は、こう見ればいい",
  "c1_t": "上: $49,400 → $50,000 → $50,681",
  "c1_d": "実現価格（〜$49.4k）を取り戻し$50,000の上で引ければ12/9以来はじめて。クリスマス高値$50,681が次の関門です。",
  "c2_t": "下: $47,640 → $47,600 → $44,400",
  "c2_d": "$47,640の下で引くとクリスマス後の安値更新。$47,600を失うと12/21安値の約$44,400が次の支持線です。",
  "c3_t": "次の予定: 12/31 年末・月間引け · 1/1 休場 · 1/26〜27 FOMC",
  "c3_d": "今夜（韓国時間31日の夜）が2026年の米国最後の通常取引で、1/1は休場です。市場は1月26〜27日会合の利上げを83〜85%の確率で見ています。",
  "foot": "やさしい図解 · 投資助言ではありません · 2026-12-31 07:25 KST基準"
 },
 "figcap": "図1. 12月最後の日の点検 — 07:20 KST 約<strong>$49,700〜50,000</strong>、今日の安値<strong>$47,640</strong>・日中高値<strong>$49,191</strong> · 清算マップ下のロング<strong>$303M</strong> vs 上のショート<strong>$204M</strong>（$49.5K上にショート$6B） · ETF 5日<strong>+$359.3M</strong>・2026年<strong>−$7.0B</strong>。数値は2026-12-31 07:25 KST基準です。",
 "sum_k": "3秒まとめ",
 "sum1_b": "今日の安値$47,640（2回防衛）→ 日中高値$49,191 → 07:20 KST 約$49,700〜50,000。耐量子の合意ニュースで30分に+$936。",
 "sum1_s": "実現価格（〜$49.4k）と$50,000の上で引ければ12/9以来はじめて、$47,640の下で引くとクリスマス後の安値更新で、$47,600を失えば$44,400が見えます。",
 "sum2_b": "急騰前の清算マップは下のロング60%（$303M）vs 上のショート$204M、その上の$49.5Kにショート$6Bが積まれていました。",
 "sum2_s": "OI約715k BTC（7日−8.4%）、ファンディングわずかにプラス、ETF 12/29 −$12.7M・5日+$359.3M・2026年−$7.0B。",
 "sum3_b": "Fed議事録「追加利上げ」示唆 · 1月利上げ確率83〜85% · 10年債5.07% · 恐怖貪欲10。",
 "sum3_s": "S&amp;P 500 −0.84%、ドル指数106.98、マイナーは2026年に約100,000 BTC売却、2026年−44.5%。",
 "gloss_title": "難しい用語を一行でやさしく",
 "gloss": [
  [
   "耐量子（ポスト量子）",
   "量子コンピュータでも解きにくい新しい暗号署名でビットコインを守る技術。希望者だけが新しいアドレスに移る選択制です"
  ],
  [
   "現物ETF",
   "証券口座で買うビットコイン商品。純流入＝お金が入る、純流出＝お金が出る"
  ],
  [
   "実現価格",
   "全ビットコインの平均購入価格。今の価格がその上なら大半が利益、下なら損失の領域"
  ],
  [
   "短期保有者 (STH)",
   "最近ビットコインを買った人たち。平均取得単価が約$56.7kで損失が大きく、反発のたびに売りたがります"
  ],
  [
   "清算マップ",
   "レバレッジで買った人が強制的に売られたり買い戻されたりする価格帯の地図。価格はそこに磁石のように引かれます"
  ],
  [
   "未決済建玉（先物・オプション）",
   "まだ決済されていない先物・オプション契約の総量。大きいほど価格が大きく揺れます"
  ],
  [
   "ファンディングレート",
   "先物でロングとショートがやり取りする手数料。プラスならロング（上昇を見込む側）が払う"
  ],
  [
   "恐怖貪欲指数 (10)",
   "0〜100の市場心理温度。10は「極度の恐怖」でとても怖がっている状態"
  ],
  [
   "FOMC議事録",
   "米中央銀行（Fed）の金利会合の記録。今日は「追加利上げが適切になり得る」というタカ派シグナルが出ました"
  ],
  [
   "中立金利",
   "経済を熱くも冷たくもしない基準金利。Fedが3.4%に引き上げると金利の負担がさらに大きくなります"
  ],
  [
   "実現損益",
   "コインが実際に動いた価格で計算した損益。12/29は損失$684Mが利益$144Mの4.75倍でした"
  ],
  [
   "ステーブルコイン準備高",
   "取引所に積まれたドル連動コイン。多いほど買う準備のある待機資金が多いという意味です"
  ]
 ],
 "views_h": "人物・機関の見方 5",
 "views_p": "2026-12-30〜31のX公開投稿の要点 — 各カードの<strong>X原文を見る</strong>から直接確認してください。",
 "views_badge": "n=5 サンプル",
 "plain": "やさしく言うと",
 "src": "Xの原文を見る ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "楽観 · 耐量子の合意",
   "date": "2026-12-31",
   "handle": "@Scaramucci",
   "role": "",
   "summary": "ビットコインの暗号を強化する2つの開発者案「ウェイストーン（Waystone）」と「ハッシュストーン（Hashstone）」が、今日最大の対立点を解消しました。新しいアドレス種別（任意）・大きな暗号曲線・量子コンピュータに耐える署名方式SHRINCSにはすでに合意しており、新しいアドレスでも従来のビットコイン署名（secp256k1）を単独で使えるかどうかで割れていましたが、ウェイストーン側が今日これを認めて合意が成立しました。「コインの凍結なし、強制移動なし、希望者により多くの保護」と強調しています。ただしレビュー・コード・有効化までは時間が残り、日付はまだありません。イーサリアム財団のアントニオ・サンソがAIで楕円曲線への攻撃を速く見つけたという主張については、「ビットコインはその曲線を使っていないし、独立した検証も、実際に破られたという主張でもない」と線を引きました。",
   "plain": "量子コンピュータがビットコインを破るという恐怖が大きかったところ、開発者2陣営が今日、核心の対立点を狭めたというニュースです。コインを凍結したり強制移動したりせず、希望する人だけがより安全なアドレスに移れる計画です。"
  },
  {
   "cls": "neu",
   "tag": "中立 · オンチェーンデータ",
   "date": "2026-12-31",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "CryptoQuantのオンチェーンデータ。12/29時点でバイナンスのBTC流出は7日平均4,346 BTC/日と10/21（4,232 BTC）以来の低水準で、前週（6,212 BTC）より30.0%減りました。入金も4,793 BTC/日（−32.4%）に減り、純流れは+447 BTC/日（入金がやや多め）です。アクティブアドレスの7日平均は573.5Kで2019年1月7日（548.0K）以来の低水準ですが、取引件数は37.3%増えて729.7K/日、アドレスあたり取引は1.27件に増えました。過去の流出急減13回のうち8回は30日後に価格が高かったものの、標本が小さいと付け加えています。12/29終値は$48,027（7日+0.1%、30日−19.9%）です。",
   "plain": "年末の連休で取引所を行き来するコインとネットワーク活動が目立って静かになったというデータです。静かなぶん方向を決めるには早いという中立的な観測です。"
  },
  {
   "cls": "neu",
   "tag": "中立 · 機関オプション",
   "date": "2026-12-30",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnodeです。ブラックロックのビットコイン現物ETF（IBIT）のオプションが、いまや全暗号資産オプションの出来高を合わせたものと肩を並べています。2025年初以降、IBITオプションの未決済建玉は全体の約半分近くに上がり、デリビット・OKX・バイビット・バイナンスの4社を合計した規模に匹敵します。機関の資金が深くなると、静かな時期は日中の変動が小さくなる傾向があると説明しました。",
   "plain": "機関が使うオプション市場が大きくなったという話です。大きな買い手が増えると普段の価格変動は小さくなり、ビットコインもそういう資産になりつつあるという意味です。"
  },
  {
   "cls": "def",
   "tag": "防御 · デイリーブリーフ",
   "date": "2026-12-30",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "夜間に$47,640まで下げ（月曜安値$47,646のすぐ下）、30分で+1.6%反発して$49,000台に戻しましたが、$49,200のすぐ下で拒否されて$48,400付近に下がりました（前日比+1%）。米国時間の午後に出た12月FOMC議事録はタカ派でした。ほぼ全委員が追加利上げを見て、2人は50bpも検討し、物価の進展が止まったと見ました。中立金利の推定は3.4%に上がり、ドットプロットは2027年に最低2回の追加利上げを示します。米10年債は5.07%で引けました。米現物ETFは12/29 −$12.7Mで3日連続流入が途切れ、5営業日は+$581Mです。反発は先物買い・現物売りで、先物未決済建玉は約715k BTC、ファンディングはわずかにプラスです。直近の清算は60%が価格の下のロング（$303M、最大$47,891）、上のショートは$204M（$48,817・$49,350〜49,600）です。実現価格は約$49.4kの下、短期保有者の平均取得単価は約$56.7k、恐怖貪欲は10です。抵抗$48,800〜49,200→$49,350〜49,600、支持$47,900〜48,000→$47,400〜47,700。",
   "plain": "FRBの議事録が「利上げをさらに進める可能性」を示したことで、反発は$49,200で止まりました。ETFも1日で小幅な純流出に戻りました。"
  },
  {
   "cls": "def",
   "tag": "防御 · 機関指数",
   "date": "2026-12-31",
   "handle": "@xwincapital",
   "role": "",
   "summary": "XWINキャピタル指数（12/31 04:00 JST基準）は36/100で前日37より1ポイント下がり、依然「やや下落」（20〜39）の帯です。「取引所内の流動性回復と大口保有構造に改善の兆し」はあるものの、BTC・ETH現物ETFが純流出に戻り、保有者の損失負担が残るとみています。BTC $48,890（+1.14%）、12/29現物ETF −$12.7M（IBIT −$14.1M・FBTC +$13.5M）で3営業日連続流入が終了、直近5営業日+$359.3M。実現価格$49,380、調整SOPR 0.969、12/29の実現損失$684Mは実現利益$144Mの4.75倍、恐怖貪欲10〜13、未決済建玉$34.79B・716,060 BTC（7日−8.4%）です。一方、バイナンスのステーブルコイン準備高は30日で8%増え$34Bを超え、12月の純流入$1.9Bは2026年3月以来の高水準と伝えました。",
   "plain": "36点、まだ「やや下落」の帯です。ただバイナンスに積まれた待機資金（ステーブルコイン）が増え、レバレッジが整理されることで2027年に向けた需給構造が変わる兆しがあるという慎重な評価です。"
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
   "2026-12-30〜31にX（ツイッター）で公開された市場方向に関する投稿5件を標本に、楽観1件（20%）、中立・様子見2件（40%）、慎重・防御2件（40%）に分類しました。標本は5件（n=5）しかなく統計的な代表性はありません。市場の雰囲気を読む参考指標です。"
  ],
  [
   "今日ビットコインが上がったり下がったりした理由は？",
   "12/30の夜に$47,640まで下げたあと$49,191まで反発し、12/31 04:00 KSTのタカ派的なFOMC議事録で$48,400付近に下がりました。そこへ07:15〜07:20 KSTごろ、開発者が耐量子計画ウェイストーンの草案BIPを公開し競合案ハッシュストーンと核心の対立点を狭めたと伝わり、$49,700〜50,000まで急伸（+$2,000、+3%前後）しました。上げた根拠は耐量子の合意ニュース・$47,640の防衛・直近5営業日ETF +$359.3M・実現価格を25日中24日下回って引けたこと（歴史的な底値圏）・バイナンスのステーブルコイン準備高8%増。下げた根拠はFOMC議事録の追加利上げ示唆と1月利上げ確率83〜85%・10年債5.07%・S&amp;P 500 −0.84%・2026年ETF −$7B・マイナー約100,000 BTC売却・恐怖貪欲10です。抵抗は$49,400〜50,000と$50,681、支持は$47,640と$47,600（その下$44,400）です。"
  ],
  [
   "市場パルスだけを見て売買を判断してもいいですか？",
   "いいえ。市場パルスは短期的な見方とニュース材料を整理した参考資料です。実際の判断はBT Cycleの長期指標である底値類似度（bottom.html）、過熱スコア（peak.html）、半減期の位置（halving.html）と合わせてクロスチェックしてください。このページは投資助言ではありません。"
  ],
  [
   "引用した数値と発言の原文はどこで確認できますか？",
   "各視点カードの「X原文を見る」ボタンから該当のX投稿へ直接移動できます。数値は2026-12-31 07:25 KST時点で公開されていた投稿に示された値で、以降の価格・需給指標は変わる場合があります。"
  ]
 ],
 "faq3_html": "いいえ。市場パルスは短期の見方とニュース材料をまとめた参考資料です。実際の判断はBT Cycleの長期指標である<a href=\"/ja/bottom.html\">底値類似度</a>、<a href=\"/ja/peak.html\">過熱スコア</a>、<a href=\"/ja/halving.html\">半減期ポジション</a>と一緒にクロスチェックしてください。このページは投資助言ではありません。",
 "disc_title": "投資上の注意 · 出典表示",
 "disc": "このページは2026-12-30〜31にX（ツイッター）で公開された投稿5件を要約した情報提供資料であり、投資助言・売買の推奨ではありません。標本n=5は統計的な代表性がありません。各視点カードの<strong>X原文を見る</strong>リンクから原文と文脈を直接確認してください。引用した数値は元投稿に表示された値が基準で、以降変わる場合があります。暗号資産は元本全額を失う可能性がある高リスク資産です。<a href=\"/ja/about.html#disclaimer\">全文の免責事項</a>",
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
 "foot_bottom_l": "市場パルスの出典: 2026-12-30〜31のX公開投稿5件（各カードの原文リンク） · 標本 n=5",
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
 "keywords": "pulso del mercado bitcoin, sentimiento bitcoin, por qué se movió bitcoin hoy, vistas de X twitter, temperatura del mercado bitcoin, resistencia cuántica, actas del FOMC, rendimiento del bono a 10 años, ETF al contado, mapa de liquidaciones, índice miedo y codicia, reservas de stablecoins",
 "author": "Chiyong Kim | Operador de BT Cycle",
 "tw_title": "Pulso del mercado de Bitcoin: ¿por qué se movió hoy? | BT Cycle",
 "tw_desc": "Motivos de la subida y bajada de Bitcoin y el sentimiento de los inversores, explicados sin tecnicismos en una imagen y 3 líneas.",
 "art_headline": "Por qué se movió Bitcoin hoy — pulso de mercado con 5 vistas de X (2026-12-31)",
 "art_desc": "Una instantánea del sentimiento que divide 5 vistas públicas de X (Twitter) del 30–31 de diciembre de 2026 en optimistas, neutrales y defensivas, con la temperatura del mercado, los motivos del movimiento y los flujos.",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-31",
 "h1": "Bitcoin hoy: <span class=\"hl\">¿por qué</span> se movió?",
 "lead": "Reunimos 5 vistas públicas de mercado publicadas en X (Twitter) el 30–31 de diciembre de 2026 y las dividimos en <strong>optimistas, neutrales y defensivas</strong>. La muestra es pequeña (n=5), así que léalo solo como referencia del ánimo. Los términos desconocidos están explicados en una línea en la <a class=\"pulse-term\" href=\"#easy-picture\">guía visual fácil</a> de abajo.",
 "stamp1": "A 2026-12-31 07:25 KST",
 "stamp2": "Publicaciones públicas en X, muestra n=5",
 "stamp3": "No es asesoramiento de inversión",
 "gauge_k": "Temperatura del mercado de hoy",
 "gauge_verdict": "<span class=\"hl\">Neutral · Defensiva 40% cada una</span> — $50,000 tocados, y tras las actas del Fed la noticia cuántica",
 "gauge_n": "Muestra n=5 · 30–31 dic 2026",
 "gauge_aria": "Termómetro de miradas: optimista 1 publicación 20%, neutral 2 publicaciones 40%, defensivo 2 publicaciones 40% — neutral y defensivo empatan al 40%",
 "gauge_read": "Bitcoin cayó de madrugada a <strong>$47,640</strong> (defendiendo dos veces el mínimo del lunes en $47,646), rebotó a <strong>$49,191</strong> y cedió a unos <strong>$48,400</strong> tras las actas hawkish del FOMC de las 04:00 KST. Hacia las <strong>07:15 KST</strong> los desarrolladores publicaron borradores de BIP del plan post-cuántico Waystone y cerraron su mayor desacuerdo con Hashstone; a las <strong>07:20 KST</strong> el precio saltó a unos <strong>$49,700–50,000</strong> (un <strong>+3%</strong> en el día). Optimista (20%) se apoya en @Scaramucci: <strong>el acuerdo cuántico elimina una gran incertidumbre, sin congelar monedas ni moverlas a la fuerza</strong>; Neutral (40%) en los datos on-chain de CryptoQuant de que <strong>las salidas de Binance y la actividad de red están en el nivel más bajo desde 2019 en la semana festiva</strong>, y en la revisión de Glassnode de que <strong>las opciones de IBIT igualan ya a todas las opciones cripto juntas</strong>; Defensiva (40%) en el informe diario de que <strong>las actas hawkish cortaron tres días de entradas de ETF y $49,200 rechazó el rebote</strong>, y en el <strong>índice XWIN en 36/100 (caída leve)</strong>.",
 "l_opt": "Optimista",
 "l_neu": "Neutral",
 "l_def": "Defensivo",
 "l_opt_n": "1 publicación",
 "l_neu_n": "2 publicaciones",
 "l_def_n": "2 publicaciones",
 "why_h": "Por qué subió y bajó hoy",
 "why_p": "Lo que lo subió · lo que lo devolvió · el flujo — en tres tarjetas.",
 "up_badge": "↑ Por qué subió",
 "up_k": "Acuerdo post-cuántico · $47,640 aguantó dos veces · ETF 5 días +$359.3M",
 "up_num": "+$2,000",
 "up_p": "Bitcoin bajó de madrugada a <strong>$47,640</strong> (cerca del mínimo del lunes, <strong>$47,646</strong>) y saltó <strong>+1.6%</strong> en 30 minutos hasta <strong>$49,191</strong>. Tras las actas hawkish del FOMC a las 04:00 KST, que lo devolvieron a unos <strong>$48,400</strong>, hacia las <strong>07:15 KST</strong> los desarrolladores de Bitcoin publicaron borradores de BIP del plan <a class=\"pulse-term\" href=\"#pulseGlossary\">post-cuántico</a> Waystone y cerraron su mayor desacuerdo con el rival Hashstone; a las <strong>07:18–07:20 KST</strong> el precio saltó <strong>+$936</strong> en 30 minutos hasta <strong>$49,700–50,000</strong> (unos <strong>+$2,000</strong>, +3% en el día). Con la noticia de «nuevas direcciones opcionales, más seguridad, sin congelar monedas ni movimientos forzados», la probabilidad de Polymarket de «$50,000 el 31 dic» pasó de <strong>10% a 42%</strong> en una hora. Los <a class=\"pulse-term\" href=\"#pulseGlossary\">ETF al contado</a> de EE. UU. tuvieron <strong>−$12.7M</strong> el 29 de dic, cortando tres días seguidos de entradas, pero los últimos cinco días suman <strong>+$359.3M</strong>. Bitcoin cerró por debajo del <a class=\"pulse-term\" href=\"#pulseGlossary\">precio realizado</a> (unos <strong>$49.4k</strong>) en 24 de 25 días, una señal vista en fondos de mercados bajistas, y las <a class=\"pulse-term\" href=\"#pulseGlossary\">reservas de stablecoins</a> en Binance crecieron 8% en 30 días hasta más de <strong>$34B</strong>.",
 "down_badge": "↓ Por qué se devolvió",
 "down_k": "Actas hawkish del FOMC · bono a 10 años 5.07% · ETF 2026 −$7B",
 "down_num": "$47,640",
 "down_p": "Las <a class=\"pulse-term\" href=\"#pulseGlossary\">actas del FOMC</a> de diciembre publicadas a las 04:00 KST del 31 de dic fueron hawkish. Casi todos los funcionarios vieron probable otra subida, dos consideraron 50pb y la mayoría dijo que el avance de la inflación se estancó. La estimación de la <a class=\"pulse-term\" href=\"#pulseGlossary\">tasa neutral</a> subió a 3.4% y el diagrama de puntos apunta a al menos dos subidas más en 2027. El mercado descuenta un <strong>83–85%</strong> de probabilidad de subida en la reunión del 26–27 de enero. El bono a 10 años está en <strong>5.07%</strong>, el de 30 años en <strong>5.47%</strong> y el índice del dólar en <strong>106.98</strong>. El S&amp;P 500 cayó <strong>−0.84%</strong> (7,331.44), el Nasdaq <strong>−0.83%</strong> (24,729.82) y el Dow <strong>−0.98%</strong>, con dudas sobre la IA y miedo a hackeos (el de Coinbase en Navidad, <strong>$87.5M</strong>). Bitcoin está <strong>−44.5%</strong> en 2026, camino de su peor año desde 2022, y el índice de <a class=\"pulse-term\" href=\"#pulseGlossary\">Miedo y Codicia</a> está en <strong>10 (miedo extremo)</strong>. Con el minado más caro que la moneda, los mineros vendieron unos <strong>100,000 BTC</strong> desde inicios de 2026 (30,600 BTC en todo 2025). Resistencia <strong>$48,800–49,200</strong> y luego <strong>$49,350–49,600</strong>; soporte <strong>$47,900–48,000</strong> y luego <strong>$47,400–47,700</strong>.",
 "flow_badge": "⇄ Punto de flujo",
 "flow_k": "60% de las liquidaciones cercanas son largos abajo ($303M) frente a $6B de cortos sobre $49.5K — el salto fue un short squeeze",
 "flow_num": "$303M",
 "flow_p": "A las 06:05 KST el <a class=\"pulse-term\" href=\"#pulseGlossary\">mapa de liquidaciones</a> cercano estaba cargado de largos: <strong>60%</strong> de los niveles eran largos bajo el precio (<strong>$303M</strong>, mayor grupo <strong>$47,891</strong>) frente a <strong>$204M</strong> de cortos arriba (<strong>$48,817</strong>, <strong>$49,350–49,600</strong>). Pero hacia las 16:00 KST un modelo señalaba más de <strong>$6B</strong> de liquidaciones de cortos cerca de <strong>$49.5K</strong>, y el salto de las 07:18 KST forzó a esos cortos a recomprar. De los <strong>$258M</strong> liquidados el 29 de dic, los <strong>$71.7M</strong> de bitcoin fueron 64.7% largos. El rebote fue compra de futuros mientras el contado seguía vendiendo; el <a class=\"pulse-term\" href=\"#pulseGlossary\">interés abierto</a> de futuros es de unos <strong>715k BTC</strong> (unos $34.8B, <strong>−8.4%</strong> en 7 días) y la <a class=\"pulse-term\" href=\"#pulseGlossary\">tasa de financiación</a> ligeramente positiva. Las salidas de BTC de Binance promediaron <strong>4,346 BTC/día</strong> en 7 días, lo más bajo desde el 21 de oct (−30.0% frente a la semana anterior), con depósitos de <strong>4,793 BTC/día</strong> (−32.4%) y flujo neto de <strong>+447 BTC/día</strong>. Las <a class=\"pulse-term\" href=\"#pulseGlossary\">reservas de stablecoins</a> subieron 8% en 30 días a más de <strong>$34B</strong> ($1.9B de entrada neta en diciembre, la mayor desde marzo de 2026). ETFs: 29 dic <strong>−$12.7M</strong> (IBIT −$14.1M, FBTC +$13.5M), cinco días <strong>+$359.3M</strong>, acumulado 2026 unos <strong>−$7.0B</strong>. El coste medio de los <a class=\"pulse-term\" href=\"#pulseGlossary\">tenedores a corto plazo</a> es unos <strong>$56.7k</strong>, el <a class=\"pulse-term\" href=\"#pulseGlossary\">precio realizado</a> unos <strong>$49.4k</strong>, y el <a class=\"pulse-term\" href=\"#pulseGlossary\">P/L realizado</a> del 29 dic mostró $684M de pérdidas frente a $144M de ganancias (4.75x).",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "La guía fácil en imágenes de hoy",
 "easy_p": "Deje los números difíciles por un momento y mire primero <strong>una imagen + palabras sencillas</strong>.",
 "easy_badge": "Gráfico a 2026-12-31 07:25 KST",
 "infog": {
  "kicker": "Bitcoin en palabras simples",
  "title": "Último día de diciembre — aguantó $47,640 y tocó $50,000: tres números para hoy",
  "sub": "Bitcoin, presionado por las actas hawkish y luego lanzado a probar $50,000 por la noticia post-cuántica — hoy en tres números simples.",
  "b1_h": "1. Precio: $47,640 → $49,191 → unos $49,700–50,000 a las 07:20 KST",
  "b1_note": "Rebotó desde $47,640 (defendido dos veces en unas 10 horas) hasta $49,191 y saltó a $49,700–50,000 tras la noticia de las 07:18 KST.",
  "lad_high_e": "↑ Techo (máximo de la noticia, 07:20)",
  "lad_high_v": "unos $50,000",
  "lad_now_e": "● Ahora (07:25 KST)",
  "lad_now_v": "unos $49,800",
  "lad_low_e": "↓ Suelo (mínimo de hoy · defendido dos veces)",
  "lad_low_v": "$47,640",
  "b1_aria": "Techo unos 50,000 dólares · ahora unos 49,800 dólares · suelo 47,640 dólares",
  "b1_key": "Punto clave: cerrar sobre el precio realizado (~$49,400) y sobre $50,000 sería el primero desde el 9 de dic. Cerrar bajo $47,640 es un nuevo mínimo post-navidad; perder $47,600 deja a la vista el mínimo del 21 dic cerca de $44,400.",
  "b2_h": "2. Flujos: 60% de las liquidaciones cercanas son largos abajo, con $6B de cortos sobre $49.5K",
  "b2_note": "A las 06:05 KST: $303M de largos abajo (60%) frente a $204M de cortos arriba (40%). Hacia las 16:00 KST un modelo marcaba más de $6B de liquidaciones de cortos cerca de $49.5K — y el salto de las 07:18 fue directo a por ellos.",
  "m_have": "Largos abajo $303M (60%)",
  "m_gap": "Cortos arriba $204M (40%)",
  "m_have_w": "60%",
  "m_gap_w": "40%",
  "m_aria": "Mapa de liquidaciones: $303M de largos abajo (60%), $204M de cortos arriba (40%) — antes del salto había más largos abajo, con $6B de cortos en $49.5K",
  "cap_left": "↑ Liquidaciones de cortos (arriba, cerca de $49,500 · unos $6B señalados)",
  "cap_right": "↓ Liquidaciones de largos (abajo, mayor $47,891 · $303M)",
  "b3_h": "3. Eventos: actas del Fed «más subidas» frente a ETF +$359.3M en 5 días, −$7B en 2026",
  "b3_note": "Las actas del FOMC de diciembre vieron posible otra subida en casi todos los funcionarios, y el mercado da 83–85% a enero. Los ETF tuvieron −$12.7M el 29 dic, cortando tres días de entradas, pero suman +$359.3M en cinco días y unos −$7B en 2026 — el primer año de salida neta.",
  "d_plus_e": "Últimas cinco sesiones de ETF (29 dic −$12.7M)",
  "d_plus_v": "+$359.3M",
  "d_minus_e": "Salida neta de ETF en 2026 (primer año en rojo)",
  "d_minus_v": "−$7.0B",
  "d_aria": "Últimas cinco sesiones de ETF +359.3M dólares · acumulado 2026 −7.0B dólares",
  "b4_h": "Así se lee ahora",
  "c1_t": "Arriba: $49,400 → $50,000 → $50,681",
  "c1_d": "Recuperar el precio realizado (~$49.4k) y cerrar sobre $50,000 sería la primera vez desde el 9 de dic. El máximo de Navidad de $50,681 es la siguiente puerta.",
  "c2_t": "Abajo: $47,640 → $47,600 → $44,400",
  "c2_d": "Cerrar bajo $47,640 es un nuevo mínimo post-navidad. Perder $47,600 deja como siguiente soporte el mínimo del 21 dic cerca de $44,400.",
  "c3_t": "Próximo: cierre anual y mensual 31 dic · cerrado 1 ene · FOMC 26–27 ene",
  "c3_d": "Esta noche (horario de EE. UU. del 31 dic) es la última sesión regular de 2026 y el 1 de enero es festivo. El mercado da 83–85% a una subida el 26–27 de enero.",
  "foot": "Guía visual · No es asesoramiento de inversión · A 2026-12-31 07:25 KST"
 },
 "figcap": "Figura 1. Revisión del último día de diciembre — unos <strong>$49,700–50,000</strong> a las 07:20 KST, mínimo de hoy <strong>$47,640</strong> · máximo diurno <strong>$49,191</strong> · mapa de liquidaciones largos abajo <strong>$303M</strong> frente a cortos arriba <strong>$204M</strong> ($6B de cortos en $49.5K) · ETF 5 días <strong>+$359.3M</strong> · 2026 <strong>−$7.0B</strong>. Cifras a 2026-12-31 07:25 KST.",
 "sum_k": "Resumen en 3 segundos",
 "sum1_b": "Mínimo de hoy $47,640 (defendido dos veces) → máximo $49,191 → unos $49,700–50,000 a las 07:20 KST. +$936 en 30 minutos con la noticia post-cuántica.",
 "sum1_s": "Cerrar sobre el precio realizado (~$49.4k) y $50,000 sería el primero desde el 9 de dic; bajo $47,640 es nuevo mínimo post-navidad, y perder $47,600 abre $44,400.",
 "sum2_b": "Antes del salto: 60% de las liquidaciones cercanas eran largos abajo ($303M) frente a $204M de cortos arriba, con $6B de cortos en $49.5K.",
 "sum2_s": "OI unos 715k BTC (−8.4% en 7 días), financiación ligeramente positiva, ETF 29 dic −$12.7M · 5 días +$359.3M · 2026 −$7.0B.",
 "sum3_b": "Actas del Fed insinúan «más subidas» · 83–85% para enero · 10 años 5.07% · Miedo y Codicia 10.",
 "sum3_s": "S&amp;P 500 −0.84%, índice del dólar 106.98, mineros vendieron unos 100,000 BTC en 2026, bitcoin −44.5% en 2026.",
 "gloss_title": "Términos difíciles, en una línea fácil",
 "gloss": [
  [
   "Resistencia cuántica (post-cuántica)",
   "Firmas nuevas que las computadoras cuánticas no rompen fácil. Es opcional: solo quien quiera pasa a direcciones nuevas"
  ],
  [
   "ETF al contado",
   "Un producto de Bitcoin que compras en una cuenta de bolsa. Entrada neta = entra dinero, salida neta = sale dinero"
  ],
  [
   "Precio realizado",
   "El precio medio de compra de todo el Bitcoin. Por encima, la mayoría gana; por debajo, pierde"
  ],
  [
   "Tenedor a corto plazo (STH)",
   "Quienes compraron hace poco. Su coste medio es unos $56.7k, con pérdidas grandes y ganas de vender en cada rebote"
  ],
  [
   "Mapa de liquidaciones",
   "Un mapa de los precios donde los apalancados son forzados a vender o recomprar. El precio se siente atraído como un imán"
  ],
  [
   "Interés abierto (futuros y opciones)",
   "El total de contratos de futuros y opciones aún sin cerrar. Más grande = más volatilidad"
  ],
  [
   "Tasa de financiación",
   "La comisión que largos y cortos se intercambian en futuros. Positiva = pagan los largos"
  ],
  [
   "Miedo y Codicia (10)",
   "Un termómetro de 0 a 100 del ánimo del mercado. 10 es ‘miedo extremo’ — mucho miedo"
  ],
  [
   "Actas del FOMC",
   "El registro de la reunión de tasas del banco central de EE. UU. Hoy trajo la señal hawkish de que «más subidas pueden ser apropiadas»"
  ],
  [
   "Tasa neutral",
   "La tasa que ni calienta ni enfría la economía. El Fed ahora la sitúa en 3.4%, lo que implica más presión de tasas"
  ],
  [
   "P/L realizado",
   "Ganancia y pérdida al precio al que las monedas realmente se movieron. El 29 dic hubo $684M de pérdidas frente a $144M de ganancias (4.75x)"
  ],
  [
   "Reservas de stablecoins",
   "Monedas vinculadas al dólar guardadas en las bolsas. Cuantas más, más efectivo esperando para comprar"
  ]
 ],
 "views_h": "5 miradas de personas e instituciones",
 "views_p": "Puntos clave de publicaciones públicas de X del 30–31 de diciembre de 2026 — abra <strong>Ver original en X</strong> en cada tarjeta para comprobarlo directamente.",
 "views_badge": "Muestra n=5",
 "plain": "En palabras simples",
 "src": "Ver original en X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimista · Acuerdo cuántico",
   "date": "2026-12-31",
   "handle": "@Scaramucci",
   "role": "",
   "summary": "Dos grupos de desarrolladores de Bitcoin, los planes Waystone y Hashstone, cerraron hoy su mayor desacuerdo sobre cómo reforzar la criptografía de Bitcoin. Ya coincidían en un nuevo tipo de dirección opcional, una curva de cifrado mayor y un esquema de firma llamado SHRINCS hecho para resistir computadoras cuánticas; la disputa era si quienes usen las nuevas direcciones podrían firmar solo con la criptografía actual de Bitcoin (secp256k1). Hashstone decía sí y Waystone no — hoy Waystone dijo sí y recomendó con fuerza las opciones más fuertes. «Sin monedas congeladas. Sin movimientos forzados. Más protección para quien la quiera.» Quedan por delante revisión, código y activación, sin fecha aún. Sobre que Antonio Sanso, de la Ethereum Foundation, dijo que su equipo usó IA para hallar un ataque más rápido a dos curvas, respondió: Bitcoin no usa hoy ninguna de esas curvas, no está verificado de forma independiente y «más rápido que el método antiguo» no es «práctico».",
   "plain": "Había mucho miedo de que las computadoras cuánticas rompieran Bitcoin. Hoy los dos grupos de desarrolladores redujeron su principal desacuerdo: no se congelan monedas ni se mueven a la fuerza, y quien quiera puede pasar a direcciones más seguras."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Datos on-chain",
   "date": "2026-12-31",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "Datos on-chain de CryptoQuant. Al 29 de dic, las salidas de BTC de Binance promediaron 4,346 BTC/día en 7 días — lo más bajo desde el 21 de oct (4,232 BTC) y 30.0% menos que la semana previa (6,212 BTC). Los depósitos también cayeron a 4,793 BTC/día (−32.4%), con un flujo neto de +447 BTC/día (depósitos algo mayores). El promedio de 7 días de direcciones activas bajó a 573.5K, lo más bajo desde el 7 de enero de 2019 (548.0K), mientras las transacciones subieron 37.3% a 729.7K/día y las transacciones por dirección pasaron de 0.83 a 1.27. En 13 episodios previos de mínimos de salidas, Bitcoin estuvo más alto 30 días después en 8 — muestra pequeña. BTC cerró en $48,027 el 29 de dic (+0.1% en 7 días, −19.9% en 30 días).",
   "plain": "En la semana festiva, los movimientos de monedas hacia y desde las bolsas y la actividad de la red están llamativamente tranquilos. Una lectura neutral: demasiado silencio para definir dirección."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Opciones institucionales",
   "date": "2026-12-30",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnode: las opciones de IBIT ya igualan el volumen de todas las opciones cripto juntas. Desde inicios de 2025, las opciones del ETF de bitcoin al contado de BlackRock subieron a cerca del 50% del interés abierto total, a la par de Deribit, OKX, Bybit y Binance juntos. Un flujo institucional más profundo tiende a amortiguar los vaivenes diarios en momentos tranquilos.",
   "plain": "El mercado de opciones que usan las instituciones ha crecido. Cuando entran jugadores grandes, el precio suele moverse menos — Bitcoin también se está volviendo ese tipo de activo."
  },
  {
   "cls": "def",
   "tag": "Defensiva · Informe diario",
   "date": "2026-12-30",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "De madrugada BTC bajó a $47,640 (justo bajo el mínimo del lunes de $47,646), saltó +1.6% en 30 minutos de vuelta sobre $49,000, pero fue rechazado justo bajo $49,200 y volvió a unos $48,400 (+1% en el día). Las actas del FOMC de diciembre, publicadas por la tarde en EE. UU., fueron hawkish: casi todos los funcionarios ven necesarias más subidas, a dos les pareció razonable 50pb en diciembre y la mayoría dijo que el avance de la inflación se estancó. La estimación de tasa neutral subió a 3.4% y el diagrama de puntos apunta a al menos dos subidas más en 2027. El bono a 10 años cerró en 5.07%. Los ETF de bitcoin al contado de EE. UU. tuvieron una pequeña salida de $12.7M el 29 de dic, cortando tres días de entradas; los últimos cinco días suman +$581M. Los futuros compraron el rebote mientras el contado seguía vendiendo; el interés abierto de futuros bajó a unos 715k BTC, la financiación se enfrió pero sigue levemente positiva. El mapa de liquidaciones cercano está cargado de largos: 60% de los niveles son largos bajo el precio ($303M, mayor $47,891) frente a $204M de cortos arriba ($48,817 y $49,350–49,600). El precio está bajo el precio realizado cerca de $49.4k, el coste medio de los tenedores a corto plazo es unos $56.7k y el Miedo y Codicia está en 10. Resistencia $48,800–49,200 y luego $49,350–49,600; soporte $47,900–48,000 y luego $47,400–47,700.",
   "plain": "Las actas del Fed dijeron que las tasas pueden subir más, y el rebote se frenó en $49,200. Los ETF también pasaron a una pequeña salida tras un día."
  },
  {
   "cls": "def",
   "tag": "Defensiva · Índice institucional",
   "date": "2026-12-31",
   "handle": "@xwincapital",
   "role": "",
   "summary": "El índice XWIN Capital (31 dic, base 04:00 JST) está en 36/100, un punto por debajo de 37 y aún en la banda de «caída leve» (20–39). Ve «señales de mejora en la liquidez de las bolsas y en la estructura de grandes tenedores», pero señala que los ETF al contado de BTC y ETH volvieron a salidas netas y que la carga de pérdidas de los tenedores sigue. BTC $48,890 (+1.14%); ETF al contado el 29 dic −$12.7M (IBIT −$14.1M, FBTC +$13.5M), fin de tres sesiones seguidas, últimos cinco días +$359.3M. Precio realizado $49,380, SOPR ajustado 0.969, pérdida realizada del 29 dic $684M — 4.75x la ganancia realizada de $144M, Miedo y Codicia 10–13, interés abierto $34.79B / 716,060 BTC (−8.4% en 7 días). En cambio, las reservas de stablecoins de Binance crecieron 8% en 30 días a más de $34B, y la entrada neta de diciembre fue $1.9B, la mayor desde marzo de 2026.",
   "plain": "Un 36 cauteloso: sigue en caída leve, pero más reservas de stablecoins en Binance y apalancamiento depurado apuntan a un cambio de oferta y demanda de cara a 2027."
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
   "¿Cómo se calculan los porcentajes optimista, neutral y defensiva del pulso de mercado?",
   "Tomamos como muestra 5 publicaciones públicas sobre dirección del mercado en X (Twitter) del 30–31 de diciembre de 2026 y las clasificamos como optimista 1 (20%), neutral·expectante 2 (40%), cautelosa·defensiva 2 (40%). Con solo 5 publicaciones (n=5) no hay representatividad estadística; es un indicador de referencia del ánimo del mercado."
  ],
  [
   "¿Por qué subió o bajó Bitcoin hoy?",
   "De madrugada del 30 de dic bajó a $47,640, rebotó a $49,191 y cedió a unos $48,400 con las actas hawkish del FOMC a las 04:00 KST del 31 de dic. Hacia las 07:15–07:20 KST los desarrolladores publicaron borradores de BIP del plan post-cuántico Waystone y acercaron posturas con Hashstone, y el precio saltó a $49,700–50,000 (+$2,000, unos +3%). A favor: la noticia cuántica, $47,640 aguantando, ETF 5 días +$359.3M, 24 de 25 días cerrando bajo el precio realizado (zona histórica de fondo), reservas de stablecoins de Binance +8%. En contra: actas del FOMC que insinúan más subidas y 83–85% para enero, 10 años 5.07%, S&amp;P 500 −0.84%, ETF 2026 −$7B, mineros vendiendo unos 100,000 BTC, Miedo y Codicia 10. Resistencia $49,400–50,000 y $50,681; soporte $47,640 y $47,600 (luego $44,400)."
  ],
  [
   "¿Puedo decidir mis operaciones solo con el pulso del mercado?",
   "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — similitud de suelo (bottom.html), puntuación de sobrecalentamiento (peak.html) y posición del halving (halving.html). Esta página no es asesoramiento de inversión."
  ],
  [
   "¿Dónde puedo comprobar las cifras y declaraciones originales?",
   "El botón «Ver original en X» de cada tarjeta lleva directo a la publicación. Las cifras son las que mostraban las publicaciones públicas a 2026-12-31 07:25 KST; los precios y datos de flujo pueden cambiar después."
  ]
 ],
 "faq3_html": "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — <a href=\"/es/bottom.html\">similitud con el suelo</a>, <a href=\"/es/peak.html\">puntuación de sobrecalentamiento</a>, <a href=\"/es/halving.html\">posición del halving</a> — y esta página no es asesoramiento de inversión.",
 "disc_title": "Aviso al inversor · Fuentes",
 "disc": "Esta página es información que resume 5 publicaciones públicas en X (Twitter) del 30–31 de diciembre de 2026 y no es asesoramiento de inversión ni recomendación de compra o venta. Una muestra de n=5 no tiene representatividad estadística. Abra el enlace <strong>Ver original en X</strong> de cada tarjeta para comprobar el texto y el contexto originales. Las cifras citadas son las que muestran las publicaciones y pueden cambiar después. Los criptoactivos son de alto riesgo y puede perder todo el capital. <a href=\"/es/about.html#disclaimer\">Aviso legal completo</a>",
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
 "foot_bottom_l": "Fuentes del pulso: 5 publicaciones públicas de X del 30–31 dic 2026 (enlace original en cada tarjeta) · muestra n=5",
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
 "keywords": "比特币市场脉搏, 比特币情绪, 今天比特币为什么动, X 推特观点, 比特币市场温度, 抗量子, FOMC 会议纪要, 10年期美债收益率, 现货 ETF, 清算地图, 恐惧贪婪指数, 稳定币储备",
 "author": "Chiyong Kim | BT Cycle 运营者",
 "tw_title": "比特币市场脉搏：今天为什么动了？ | BT Cycle",
 "tw_desc": "比特币涨跌原因与投资者情绪，不用难词，用一张图和 3 句话轻松看懂的每日简报。",
 "art_headline": "今天比特币为什么动了 — 用 5 条 X 观点看市场脉搏（2026-12-31）",
 "art_desc": "把 2026-12-30~31 在 X（推特）公开的 5 条观点分为乐观、中性、防御，总结今天的市场温度、涨跌原因与供需要点的市场情绪快照。",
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
 "eyebrow": "Bitcoin Market Pulse · 2026-12-31",
 "h1": "今天的比特币，<span class=\"hl\">为什么</span>动了？",
 "lead": "我们把 2026-12-30~31 在 X（推特）公开的 5 条市场观点收集起来，分成<strong>乐观、中性、防御</strong>。样本很小（n=5），请只当作感受市场气氛的参考。不熟悉的术语在下方的<a class=\"pulse-term\" href=\"#easy-picture\">简单图解</a>里用一句话解释。",
 "stamp1": "基准 2026-12-31 07:25 KST",
 "stamp2": "X 公开帖样本 n=5",
 "stamp3": "不是投资建议",
 "gauge_k": "今日市场温度",
 "gauge_verdict": "<span class=\"hl\">中性·防御 各40%</span> — 触及 $50,000，FOMC 纪要后迎来抗量子消息",
 "gauge_n": "样本 n=5 · 2026-12-30~31",
 "gauge_aria": "市场观点温度计：乐观 1 条 20%，中性 2 条 40%，防御 2 条 40% — 中性和防御各 40% 持平",
 "gauge_read": "12/30 夜间比特币一度跌到 <strong>$47,640</strong>（两次守住周一低点 $47,646 附近），反弹到 <strong>$49,191</strong>，又在 04:00 KST 偏鹰的 FOMC 纪要后回落到 <strong>$48,400</strong> 附近。随后在 <strong>07:15 KST</strong> 左右，开发者公开了抗量子方案 Waystone 的 BIP 草案并弥合了与 Hashstone 的最大分歧，<strong>07:20 KST</strong> 便急升到 <strong>$49,700~50,000</strong>（当天约 <strong>+3%</strong>）。乐观（20%）来自 @Scaramucci 的判断：“<strong>抗量子共识消除了一个重大不确定性，不冻结、不强制转移</strong>”；中性（40%）来自 CryptoQuant 的链上数据“<strong>假期周币安流出与网络活动为 2019 年以来最低</strong>”和 Glassnode 的检查“<strong>IBIT 期权已与全部加密货币期权总和相当</strong>”；防御（40%）来自每日简报“<strong>鹰派纪要结束 ETF 三日连流入，$49,200 被拒</strong>”和“<strong>XWIN 指数 36/100（小幅下跌）</strong>”。",
 "l_opt": "乐观",
 "l_neu": "中性",
 "l_def": "防御",
 "l_opt_n": "1 条",
 "l_neu_n": "2 条",
 "l_def_n": "2 条",
 "why_h": "今天为什么涨跌",
 "why_p": "上涨的理由 · 回落的理由 · 资金流向 — 用 3 张卡片说清。",
 "up_badge": "↑ 上涨的理由",
 "up_k": "抗量子共识消息 · $47,640 两次守住 · 5日 ETF +$359.3M",
 "up_num": "+$2,000",
 "up_p": "12/30 夜间跌到 <strong>$47,640</strong>（接近周一低点 <strong>$47,646</strong>）后，30 分钟内反弹 <strong>+1.6%</strong> 到 <strong>$49,191</strong>。04:00 KST 的鹰派 FOMC 纪要把它压回 <strong>$48,400</strong> 附近，随后在 <strong>07:15 KST</strong> 左右，比特币开发者公开了<a class=\"pulse-term\" href=\"#pulseGlossary\">抗量子</a>方案 Waystone 的 BIP 草案，并与竞争方案 Hashstone 弥合最大分歧，<strong>07:18~07:20 KST</strong> 30 分钟内急升 <strong>+$936</strong>，达到 <strong>$49,700~50,000</strong>（当天 <strong>+$2,000</strong>、约 +3%）。“不冻结、不强制转移，愿意的人可换到更安全地址”的消息一出，Polymarket“12/31 到 $50,000”的概率一小时内从 <strong>10% 跳到 42%</strong>。美国<a class=\"pulse-term\" href=\"#pulseGlossary\">现货 ETF</a> 12/29 为 <strong>−$12.7M</strong>，结束三连净流入，但最近五个交易日仍为 <strong>+$359.3M</strong>。比特币连续 25 天中有 24 天收在<a class=\"pulse-term\" href=\"#pulseGlossary\">实现价格</a>（约 <strong>$49.4k</strong>）之下，这是过去熊市底部出现过的信号；币安<a class=\"pulse-term\" href=\"#pulseGlossary\">稳定币储备</a>30 天增长 8%，超过 <strong>$34B</strong>。",
 "down_badge": "↓ 回落的理由",
 "down_k": "鹰派 FOMC 纪要 · 10年期 5.07% · 2026年 ETF −$7B",
 "down_num": "$47,640",
 "down_p": "12/31 04:00 KST 公布的 12 月<a class=\"pulse-term\" href=\"#pulseGlossary\">FOMC 会议纪要</a>偏鹰。几乎所有委员认为可能需要进一步加息，两位考虑过 50bp，多数认为通胀进展停滞。<a class=\"pulse-term\" href=\"#pulseGlossary\">中性利率</a>估计上调到 3.4%，点阵图指向 2027 年至少再加息两次。市场对 1/26~27 会议的加息概率定价为 <strong>83~85%</strong>。美国 10 年期国债收益率 <strong>5.07%</strong>、30 年期 <strong>5.47%</strong>、美元指数 <strong>106.98</strong>。标普 500 <strong>−0.84%</strong>（7,331.44）、纳斯达克 <strong>−0.83%</strong>（24,729.82）、道指 <strong>−0.98%</strong>，风险资产一同回落，AI 疑虑和黑客担忧（Coinbase 圣诞被黑 <strong>$87.5M</strong>）也构成压力。比特币 2026 年 <strong>−44.5%</strong>，将迎 2022 年以来最差的一年，<a class=\"pulse-term\" href=\"#pulseGlossary\">恐惧贪婪指数</a>为 <strong>10（极度恐惧）</strong>。挖矿成本高于币价，矿工 2026 年初以来卖出约 <strong>100,000 BTC</strong>（2025 全年 30,600 BTC）。阻力 <strong>$48,800~49,200</strong> → <strong>$49,350~49,600</strong>，支撑 <strong>$47,900~48,000</strong> → <strong>$47,400~47,700</strong>。",
 "flow_badge": "⇄ 资金流要点",
 "flow_k": "近端清算 60% 是下方多单 $303M，而 $49.5K 上方有 $6B 空单 — 急升是空头挤压",
 "flow_num": "$303M",
 "flow_p": "06:05 KST 时近端<a class=\"pulse-term\" href=\"#pulseGlossary\">清算地图</a>多头偏重：<strong>60%</strong> 的清算位在价格下方多单（<strong>$303M</strong>，最大集群 <strong>$47,891</strong>），上方空单 <strong>$204M</strong>（<strong>$48,817</strong>、<strong>$49,350~49,600</strong>）。但 16:00 KST 左右有模型显示 <strong>$49.5K</strong> 附近堆积了超过 <strong>$6B</strong> 的空头清算，07:18 KST 的急升正好把上方空单扫进强制回补。12/29 单日清算 <strong>$258M</strong> 中，比特币 <strong>$71.7M</strong> 有 64.7% 是多单。反弹是期货买、现货卖；期货<a class=\"pulse-term\" href=\"#pulseGlossary\">未平仓合约</a>约 <strong>715k BTC</strong>（约 $34.8B，7 天 <strong>−8.4%</strong>），<a class=\"pulse-term\" href=\"#pulseGlossary\">资金费率</a>小幅为正。币安 BTC 流出 7 日均值 <strong>4,346 BTC/日</strong>，为 10/21 以来最低（较前周 <strong>−30.0%</strong>），流入 <strong>4,793 BTC/日</strong>（−32.4%），净流 <strong>+447 BTC/日</strong>。<a class=\"pulse-term\" href=\"#pulseGlossary\">稳定币储备</a>30 天增长 8%，超过 <strong>$34B</strong>（12 月净流入 $1.9B，2026 年 3 月以来最高）；ETF 12/29 <strong>−$12.7M</strong>（IBIT −$14.1M、FBTC +$13.5M），5 个交易日 <strong>+$359.3M</strong>，2026 年累计约 <strong>−$7.0B</strong>。<a class=\"pulse-term\" href=\"#pulseGlossary\">短期持有者</a>平均成本 <strong>$56.7k</strong>，<a class=\"pulse-term\" href=\"#pulseGlossary\">实现价格</a>约 <strong>$49.4k</strong>，12/29 <a class=\"pulse-term\" href=\"#pulseGlossary\">已实现盈亏</a>是亏损 $684M 对盈利 $144M（4.75 倍）。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日轻松图解",
 "easy_p": "先把难懂的数字放一放，先用<strong>一张图 + 大白话</strong>来看。",
 "easy_badge": "图解基准 2026-12-31 07:25 KST",
 "infog": {
  "kicker": "简单的比特币图解",
  "title": "12月最后一天 — 守住 $47,640 并触及 $50,000，今天看三个数字",
  "sub": "被鹰派纪要压低、又因抗量子共识消息冲回 $50,000 的比特币 — 用三个数字看懂今天。",
  "b1_h": "1. 价格: $47,640 → $49,191 → 07:20 KST 约 $49,700~50,000",
  "b1_note": "夜间从 $47,640（约 10 小时内两次守住）反弹到 $49,191，07:18 KST 消息后急升到 $49,700~50,000。",
  "lad_high_e": "↑ 顶部（07:20 消息高点）",
  "lad_high_v": "约 $50,000",
  "lad_now_e": "● 现在（07:25 KST）",
  "lad_now_v": "约 $49,800",
  "lad_low_e": "↓ 底部（今日低点 · 两次守住）",
  "lad_low_v": "$47,640",
  "b1_aria": "顶部约 50,000 美元 · 现在约 49,800 美元 · 底部 47,640 美元",
  "b1_key": "要点：收在实现价格（约 $49,400）和 $50,000 之上就是 12/9 以来首次。收在 $47,640 之下是圣诞节后新低；失守 $47,600 则 12/21 低点约 $44,400 进入视野。",
  "b2_h": "2. 供需: 近端清算 60% 是下方多单，其上的 $49.5K 有 $6B 空单",
  "b2_note": "06:05 KST 时下方多单 $303M（60%）、上方空单 $204M（40%）。16:00 KST 左右有模型提示 $49.5K 附近堆积约 $6B 空头清算，07:18 急升正冲着它去。",
  "m_have": "下方多单 $303M (60%)",
  "m_gap": "上方空单 $204M (40%)",
  "m_have_w": "60%",
  "m_gap_w": "40%",
  "m_aria": "清算地图: 下方多单 303M 美元(60%)、上方空单 204M 美元(40%) — 急升前下方更大，$49.5K 之上堆积 6B 空单",
  "cap_left": "↑ 空头清算（上方 $49,500 附近 · 观测约 $6B）",
  "cap_right": "↓ 多头清算（下方 最大 $47,891 · $303M）",
  "b3_h": "3. 事件: Fed 纪要“进一步加息” vs ETF 5日 +$359.3M、2026年 −$7B",
  "b3_note": "12 月 FOMC 纪要中几乎所有委员都看到进一步加息的可能，1 月加息概率为 83~85%。ETF 12/29 −$12.7M 结束三日连流入，但五个交易日合计 +$359.3M，2026 年为首个净流出年（−$7B 级别）。",
  "d_plus_e": "最近五个交易日 ETF（12/29 −$12.7M）",
  "d_plus_v": "+$359.3M",
  "d_minus_e": "2026 年 ETF 净流出（首个亏损年）",
  "d_minus_v": "−$7.0B",
  "d_aria": "最近五个交易日 ETF +359.3M 美元 · 2026 累计 −7.0B 美元",
  "b4_h": "所以现在这样看",
  "c1_t": "上方: $49,400 → $50,000 → $50,681",
  "c1_d": "收复实现价格（约 $49.4k）并收在 $50,000 之上，就是 12/9 以来首次。圣诞高点 $50,681 是下一道关口。",
  "c2_t": "下方: $47,640 → $47,600 → $44,400",
  "c2_d": "收在 $47,640 之下就是圣诞节后新低。失守 $47,600，12/21 低点约 $44,400 是下一道支撑。",
  "c3_t": "接下来: 12/31 年末·月线收盘 · 1/1 休市 · 1/26~27 FOMC",
  "c3_d": "今晚（韩国时间 31 日夜间）是 2026 年美国最后一个常规交易日，1/1 休市。市场认为 1 月 26~27 日会议加息概率为 83~85%。",
  "foot": "简单图解 · 不构成投资建议 · 基准 2026-12-31 07:25 KST"
 },
 "figcap": "图1. 12月最后一天检查 — 07:20 KST 约 <strong>$49,700~50,000</strong>，今日低点 <strong>$47,640</strong>·日间高点 <strong>$49,191</strong> · 清算地图下方多单 <strong>$303M</strong> vs 上方空单 <strong>$204M</strong>（$49.5K 上方空单 $6B） · ETF 5日 <strong>+$359.3M</strong>·2026年 <strong>−$7.0B</strong>。数字基准 2026-12-31 07:25 KST。",
 "sum_k": "3 秒总结",
 "sum1_b": "今日低点 $47,640（两次守住）→ 日间高点 $49,191 → 07:20 KST 约 $49,700~50,000。抗量子共识消息让 30 分钟涨 +$936。",
 "sum1_s": "收在实现价格（约 $49.4k）和 $50,000 之上就是 12/9 以来首次；收在 $47,640 之下是圣诞节后新低，失守 $47,600 则看到 $44,400。",
 "sum2_b": "急升前清算地图是下方多单 60%（$303M）vs 上方空单 $204M，其上 $49.5K 堆积 $6B 空单。",
 "sum2_s": "未平仓约 715k BTC（7天 −8.4%）、资金费率小幅为正、ETF 12/29 −$12.7M·5日 +$359.3M·2026年 −$7.0B。",
 "sum3_b": "Fed 纪要暗示“进一步加息” · 1月加息概率 83~85% · 10年期 5.07% · 恐惧贪婪 10。",
 "sum3_s": "标普 500 −0.84%、美元指数 106.98、矿工 2026 年卖出约 100,000 BTC、2026年 −44.5%。",
 "gloss_title": "难懂的术语，一句话讲清",
 "gloss": [
  [
   "抗量子（后量子）",
   "量子计算机也难以破解的新加密签名。可选制：愿意的人把币转到新地址"
  ],
  [
   "现货 ETF",
   "在证券账户里买的比特币产品。净流入＝钱进来，净流出＝钱出去"
  ],
  [
   "实现价格",
   "全部比特币的平均买入价。价格在其上方多数人盈利，下方则是亏损区"
  ],
  [
   "短期持有者（STH）",
   "最近才买入的人。平均成本约 $56.7k，亏损大，反弹时想卖"
  ],
  [
   "清算地图",
   "杠杆交易者被强制卖出或买回的价格带地图。价格像磁铁一样被吸过去"
  ],
  [
   "未平仓合约（期货·期权）",
   "还没结算的期货·期权合约总量。越大价格波动越大"
  ],
  [
   "资金费率",
   "期货中多头和空头互相支付的费用。为正说明多头（看涨的一方）在付钱"
  ],
  [
   "恐惧贪婪指数（10）",
   "0~100 的市场情绪温度。10 是“极度恐惧”，非常害怕的状态"
  ],
  [
   "FOMC 会议纪要",
   "美国央行（Fed）利率会议的记录。今天出现“可能需要进一步加息”的鹰派信号"
  ],
  [
   "中性利率",
   "既不刺激也不抑制经济的利率。Fed 把它上调到 3.4%，意味着利率压力更大"
  ],
  [
   "已实现盈亏",
   "按币实际移动的价格计算的盈亏。12/29 亏损 $684M，是盈利 $144M 的 4.75 倍"
  ],
  [
   "稳定币储备",
   "交易所里堆积的美元挂钩币。越多说明等待买入的资金越多"
  ]
 ],
 "views_h": "人物与机构的 5 个观点",
 "views_p": "2026-12-30~31 X 公开帖子的要点 — 通过每张卡片的<strong>查看 X 原文</strong>直接核实。",
 "views_badge": "n=5 样本",
 "plain": "简单来说",
 "src": "查看 X 原文 ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "乐观 · 抗量子共识",
   "date": "2026-12-31",
   "handle": "@Scaramucci",
   "role": "",
   "summary": "强化比特币密码的两套开发者方案 Waystone 与 Hashstone 今天弥合了最大的分歧。他们早已就新的可选地址类型、更大的加密曲线和专为抵御量子计算机设计的签名方案 SHRINCS 达成一致；分歧在于使用新地址的人能否单独使用比特币当前的签名（secp256k1）。Hashstone 说可以，Waystone 说不可以——今天 Waystone 也同意了，并强烈建议使用更强的选项。“不冻结硬币，不强制转移，给愿意的人更多保护。”不过审查、代码和激活仍需时间，尚无日期。对于以太坊基金会的 Antonio Sanso 称其团队用 AI 找到对两条曲线更快的攻击，他回应说比特币今天并不使用那两条曲线，也没有独立验证，“比旧方法更快”不等于“可行”。",
   "plain": "大家一直很怕量子计算机能破解比特币。今天两个开发者阵营缩小了核心分歧：不冻结也不强制转移硬币，愿意的人可以转到更安全的地址。"
  },
  {
   "cls": "neu",
   "tag": "中立 · 链上数据",
   "date": "2026-12-31",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "CryptoQuant 链上数据。截至 12/29，币安 BTC 流出 7 日均值为每日 4,346 BTC，是 10/21（4,232 BTC）以来最低，比前周的 6,212 BTC 低 30.0%。流入也降到每日 4,793 BTC（−32.4%），净流为 +447 BTC/日（流入略多）。活跃地址 7 日均值降到 573.5K，为 2019 年 1 月 7 日（548.0K）以来最低，但交易笔数增长 37.3% 至每日 729.7K，单地址交易从 0.83 升至 1.27。过去 13 次流出低谷中，有 8 次 30 天后价格更高——样本很小。BTC 12/29 收于 $48,027（7天 +0.1%、30天 −19.9%）。",
   "plain": "假期周里流入和流出交易所的币以及网络活动都明显安静下来。属于中立观察：太安静，还谈不上方向。"
  },
  {
   "cls": "neu",
   "tag": "中立 · 机构期权",
   "date": "2026-12-30",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnode：贝莱德比特币现货 ETF（IBIT）的期权如今已与全部加密货币期权成交量总和相当。自 2025 年初以来，IBIT 期权的未平仓合约升至总量的近 50%，可与 Deribit、OKX、Bybit、币安四家之和相比。机构资金越深，平静时期日内波动往往越小。",
   "plain": "机构使用的期权市场变大了。大玩家进场后价格通常更少波动——比特币也正在成为这类资产。"
  },
  {
   "cls": "def",
   "tag": "防御 · 每日简报",
   "date": "2026-12-30",
   "handle": "@PatrickBTCNews",
   "role": "",
   "summary": "夜间 BTC 跌到 $47,640（略低于周一低点 $47,646），30 分钟内反弹 +1.6% 重回 $49,000 上方，但在 $49,200 下方被拒，回落到约 $48,400（较前日 +1%）。美国时间下午公布的 12 月 FOMC 纪要偏鹰：几乎所有委员认为还需加息，两位觉得 12 月加 50bp 也有道理，多数认为通胀进展停滞。中性利率估计上调到 3.4%，点阵图显示 2027 年至少再加两次。美国 10 年期国债收于 5.07%。美国现货比特币 ETF 12/29 小幅净流出 $12.7M，结束三日连流入；最近五个交易日为 +$581M。反弹是期货买、现货卖；期货未平仓降到约 715k BTC，资金费降温但仍略为正。近端清算地图多头偏重：60% 在价格下方多单（$303M，最大 $47,891），上方空单 $204M（$48,817 和 $49,350~49,600）。价格在实现价格约 $49.4k 之下，短期持有者平均成本约 $56.7k，恐惧贪婪 10。阻力 $48,800~49,200 → $49,350~49,600，支撑 $47,900~48,000 → $47,400~47,700。",
   "plain": "美联储纪要表示利率可能还要提高，反弹在 $49,200 被拦下。ETF 也一天后转回小幅净流出。"
  },
  {
   "cls": "def",
   "tag": "防御 · 机构指数",
   "date": "2026-12-31",
   "handle": "@xwincapital",
   "role": "",
   "summary": "XWIN 资本指数（12/31 04:00 JST 基准）为 36/100，比前日 37 降 1 点，仍在“小幅下跌”（20~39）区间。指数认为“交易所内流动性恢复和大户持仓结构有改善迹象”，但 BTC、ETH 现货 ETF 转为净流出，持有者亏损负担仍在。BTC $48,890（+1.14%）；12/29 现货 ETF −$12.7M（IBIT −$14.1M、FBTC +$13.5M），三日连流入结束，最近五个交易日 +$359.3M。实现价格 $49,380，调整 SOPR 0.969，12/29 已实现亏损 $684M 是实现盈利 $144M 的 4.75 倍，恐惧贪婪 10~13，未平仓 $34.79B·716,060 BTC（7天 −8.4%）。另一方面，币安稳定币储备 30 天增长 8% 超过 $34B，12 月净流入 $1.9B 为 2026 年 3 月以来最高。",
   "plain": "36 分，仍属“小幅下跌”。但币安里等待入场的资金（稳定币）在增加、杠杆在出清，指向 2027 年供需结构正在变化，是谨慎的评价。"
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
   "以 2026-12-30~31 在 X（推特）公开的 5 条市场方向相关帖子为样本，分为乐观 1 条（20%）、中性·观望 2 条（40%）、谨慎·防御 2 条（40%）。样本只有 5 条（n=5），没有统计代表性，是感受市场气氛的参考指标。"
  ],
  [
   "今天比特币为什么涨跌？",
   "12/30 夜间跌到 $47,640 后反弹到 $49,191，12/31 04:00 KST 偏鹰的 FOMC 纪要又压回 $48,400 附近。随后 07:15~07:20 KST，开发者公开抗量子方案 Waystone 的 BIP 草案并缩小了与 Hashstone 的核心分歧，价格急升到 $49,700~50,000（+$2,000，约 +3%）。上涨依据：抗量子共识消息、$47,640 守住、最近五个交易日 ETF +$359.3M、25 天中有 24 天收在实现价格之下（历史底部区间）、币安稳定币储备 +8%。下跌压力：FOMC 纪要暗示进一步加息与 1 月加息概率 83~85%、10 年期 5.07%、标普 500 −0.84%、2026 年 ETF −$7B、矿工卖出约 100,000 BTC、恐惧贪婪 10。阻力 $49,400~50,000 与 $50,681；支撑 $47,640 与 $47,600（其下 $44,400）。"
  ],
  [
   "只看市场脉搏就能决定买卖吗？",
   "不行。市场脉搏是整理短期观点和新闻材料的参考资料。实际判断请结合 BT Cycle 的长期指标——低点相似度（bottom.html）、过热分数（peak.html）和减半位置（halving.html）一起交叉确认。本页不是投资建议。"
  ],
  [
   "引用的数字和说法的原文在哪里看？",
   "每张观点卡片的“查看 X 原文”按钮可直达该 X 帖子。数字以 2026-12-31 07:25 KST 时公开的帖子所示为准，之后价格和供需指标可能变化。"
  ]
 ],
 "faq3_html": "不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——<a href=\"/zh/bottom.html\">底部相似度</a>、<a href=\"/zh/peak.html\">过热分数</a>、<a href=\"/zh/halving.html\">减半位置</a>——一起交叉确认，本页不是投资建议。",
 "disc_title": "投资提示 · 来源声明",
 "disc": "本页是 2026-12-30~31 在 X（推特）公开的 5 条帖子的摘要信息，不构成投资建议或买卖推荐。样本 n=5 没有统计代表性。请通过每张卡片的<strong>查看 X 原文</strong>链接核实原文和语境。引用数字以原帖所示为准，之后可能变化。加密资产是高风险资产，可能损失全部本金。<a href=\"/zh/about.html#disclaimer\">完整免责声明</a>",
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
 "foot_bottom_l": "市场脉搏来源：2026-12-30~31 X 公开帖子 5 条（各卡片原文链接）· 样本 n=5",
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
                "datePublished": "2026-12-31",
                "dateModified": "2026-12-31",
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
    """순수 HTML/CSS '12월 마지막 날 — $47,640 지키고 $50,000 터치, 오늘 볼 숫자 세 가지' 인포그래픽 (6개국어 공통 구조, 2026-12-31)."""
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
<meta property="article:published_time" content="2026-12-31T07:25:00+09:00">
<meta property="article:modified_time" content="2026-12-31T07:25:00+09:00">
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
