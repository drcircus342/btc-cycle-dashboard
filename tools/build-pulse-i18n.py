#!/usr/bin/env python3
"""시장 펄스(pulse.html) 5개 외국어판 생성기 (en·de·ja·es·zh) — 2027-01-01 갱신.

한국어 pulse.html(기준 2027-01-01 07:20 KST)의 구조·수치·X 원문 URL 5건·
기준 시각·면책 고지를 그대로 옮기고, '오늘의 쉬운 그림 해설'(새해 첫날 — 밤사이 $51,657 찍고 $49,400, 오늘 볼 숫자 세 가지)은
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
    "https://x.com/Scaramucci/status/2138674527018082639",
    "https://x.com/glassnode/status/2138613637875167647",
    "https://x.com/CryptoOnchain/status/2138666836988183006",
    "https://x.com/mayomi15319/status/2138582964384780493",
    "https://x.com/xwincapital/status/2138662273308925975",
]

# ---------------------------------------------------------------------------
# 언어별 문구
# ---------------------------------------------------------------------------
T = {}

T["en"] = {
 "title": "Why did Bitcoin move today? Market pulse at a glance | BT Cycle",
 "desc": "Today's reasons Bitcoin rose or fell, and investor sentiment — explained in one picture and 3 lines every morning. Optimistic 40% · Neutral 40% · Defensive 20%.",
 "keywords": "bitcoin market pulse, bitcoin sentiment, why did bitcoin move today, X twitter views, bitcoin market temperature, quantum resistance, Waystone, short squeeze, liquidation map, spot ETF, fear and greed index, MVRV, SOPR",
 "author": "Chiyong Kim | BT Cycle operator",
 "tw_title": "Bitcoin Market Pulse: why Bitcoin moved today | BT Cycle",
 "tw_desc": "Bitcoin's rise and fall reasons and investor sentiment, explained without jargon in one picture and 3 lines every morning.",
 "art_headline": "Why Bitcoin moved today — market pulse from 5 X views (2027-01-01)",
 "art_desc": "A market-sentiment snapshot that splits 5 public X (Twitter) views from Dec 31, 2026–Jan 1, 2027 into optimistic, neutral and defensive, with today's market temperature, reasons for the move and flow points.",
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
 "eyebrow": "Bitcoin Market Pulse · 2027-01-01",
 "h1": "Today’s Bitcoin: <span class=\"hl\">why</span> did it move?",
 "lead": "We gathered 5 public market views posted on X (Twitter) on Dec 31, 2026–Jan 1, 2027 and split them into <strong>optimistic, neutral and defensive</strong>. The sample is small (n=5), so please read it only as a reference for the mood. Unfamiliar terms are explained in one line in the <a class=\"pulse-term\" href=\"#easy-picture\">easy picture guide</a> below.",
 "stamp1": "As of 2027-01-01 07:20 KST",
 "stamp2": "X public posts sample n=5",
 "stamp3": "Not investment advice",
 "gauge_k": "Today’s market temperature",
 "gauge_verdict": "<span class=\"hl\">Optimistic · Neutral 40% each</span> — $51,657 overnight, $331M of shorts wiped, now $49,400",
 "gauge_n": "Sample n=5 · Dec 31, 2026–Jan 1, 2027",
 "gauge_aria": "Market view thermometer: optimistic 2 posts 40%, neutral 2 posts 40%, defensive 1 post 20% — optimistic and neutral tied at 40%",
 "gauge_read": "From about <strong>$48,200</strong> on the morning of Dec 31, bitcoin surged overnight to a multi-week high of <strong>$51,657</strong> (OKX intraday $51,726) after developer Matt Corallo announced a compromise on the post-quantum upgrade Waystone and three draft BIPs were published — forcing shorts to buy back (24h: <strong>$331M</strong> of BTC shorts liquidated vs $137M of longs; $818M across crypto). It then gave most of it back as the US 10-year yield rose to <strong>5.15–5.16%</strong>, oil climbed on Iran tension and US stocks fell, losing <strong>$50,000</strong> and trading at <strong>about $49,434 (+1.2%) at 07:16 KST</strong>. Optimistic (40%) rests on @Scaramucci's read that <strong>post-quantum migration is being built with a large safety margin for the next 50 years</strong> and @glassnode's note that <strong>bitcoin rose while the S&amp;P 500 fell</strong>; Neutral (40%) on @CryptoOnchain's view that <strong>$50K is capping price while exchange reserves recover and macro stays cautious</strong> and @mayomi15319's summary of <strong>CryptoQuant's 2027 high of 74–99K — cheap, but the bottoming phase has just begun</strong>; Defensive (20%) on the <strong>XWIN index at 39/100 (mild decline, improving)</strong>.",
 "l_opt": "Optimistic",
 "l_neu": "Neutral",
 "l_def": "Defensive",
 "l_opt_n": "2 posts",
 "l_neu_n": "2 posts",
 "l_def_n": "1 post",
 "why_h": "Why it rose and fell today",
 "why_p": "The reasons it rose, the reasons it gave back, and flows — in three cards.",
 "up_badge": "↑ Why it rose",
 "up_k": "Waystone compromise · $331M of shorts liquidated · Dec 30 ETF +$53.2M",
 "up_num": "$51,657",
 "up_p": "From about <strong>$48,200</strong> on the morning of Dec 31, bitcoin jumped roughly <strong>+7%</strong> overnight to <strong>$51,657</strong> (a multi-week high; OKX intraday $51,726). The trigger was Bitcoin developer Matt Corallo announcing a compromise on the <a class=\"pulse-term\" href=\"#pulseGlossary\">post-quantum</a> upgrade ‘Waystone’: wallets using its new address type may rely on Bitcoin's existing signature (secp256k1) alone, narrowing the biggest disagreement with the rival ‘Hashstone’ plan. Three draft <a class=\"pulse-term\" href=\"#pulseGlossary\">BIPs</a> (Waystone, Wayscript and Schnorr signatures for secp521r1) were published a month ahead of schedule. It is still only a draft with no activation date, but traders loved it. Shorts were forced to buy back: <strong>$331M</strong> of BTC shorts were liquidated in 24 hours against <strong>$137M</strong> of longs, and <strong>$818M</strong> across all crypto (CoinGlass counts $425M of BTC liquidations, 82.4% shorts, about $350M). US <a class=\"pulse-term\" href=\"#pulseGlossary\">spot ETFs</a> took <strong>+$53.2M</strong> on Dec 30, back to inflow after −$12.7M a day earlier (FBTC +$56.7M, IBIT −$8.7M; five sessions Dec 23–30 <strong>+$489.8M</strong>). The <a class=\"pulse-term\" href=\"#pulseGlossary\">Fear &amp; Greed</a> index rose from 10 to <strong>19</strong> — still extreme fear, but off the worst. <a class=\"pulse-term\" href=\"#pulseGlossary\">MVRV</a> reclaimed 1.0 at 1.01 (realized price $49,286), 7-day <a class=\"pulse-term\" href=\"#pulseGlossary\">spot CVD</a> turned positive at <strong>+$609.3M</strong>, and addresses holding 10–10,000 BTC added more than <strong>80,000 BTC</strong> since Dec 17 (Santiment).",
 "down_badge": "↓ Why it gave back",
 "down_k": "10-year at 5.16% · oil and Iran tension · third failed hold above realized price · 2026 ETF −$7.3B",
 "down_num": "$49,400",
 "down_p": "The surge did not last. As the year-end mood turned, US stocks closed lower for a fourth day (S&amp;P 500 <strong>−0.9%</strong>; +6.1% in 2026) and the US 10-year yield climbed to <strong>5.15–5.16%</strong> (+9bp). A new 15% US tariff on refined copper from 2027 and reports of possible US strikes on Iran pushed oil up (WTI <strong>$80.6</strong>). Bitcoin gave up <strong>$50,000</strong>, slid to about <strong>$49,200</strong> by 05:36 KST and trades at <strong>$49,434 (+1.2%) at 07:16 KST</strong> — above yesterday, but with most of the overnight rally gone. After holding above its <a class=\"pulse-term\" href=\"#pulseGlossary\">realized price</a> (about $49.4k) all night, it fell back below it — the <strong>third failed hold since Christmas</strong>. The same day five US agencies (NSA, NIST, CISA, ODNI, ONCD) urged faster migration away from <a class=\"pulse-term\" href=\"#pulseGlossary\">elliptic-curve cryptography</a> after AI-lab mathematical findings (Bitcoin's 256-bit secp256k1 falls in that class; NIST is deprecating curves under 384 bits immediately). The December FOMC minutes' signal of more hikes still stands. Bitcoin closed 2026 at <strong>$51,003</strong>, <strong>−41.7%</strong> for the year, and US spot ETFs saw about <strong>−$7.3–8B</strong>, their first annual net outflow since launch. Bloomberg Intelligence's Mike McGlone floated a $10,000 bear case. Resistance <strong>$49,740–50,160</strong> then <strong>$51,540–51,660</strong>; support <strong>$48,700–48,960</strong> then <strong>$48,170–48,450</strong>.",
 "flow_badge": "⇄ Flow point",
 "flow_k": "73% of nearby liquidations are shorts above ($520M) · biggest cluster $51,540 · funding slightly positive",
 "flow_num": "$520M",
 "flow_p": "The <a class=\"pulse-term\" href=\"#pulseGlossary\">liquidation map</a> flipped completely. At 05:36 KST, <strong>73%</strong> of nearby liquidation levels sit in shorts above price (<strong>$520M</strong>) against <strong>$191M</strong> of longs below, with the biggest short cluster at <strong>$51,540</strong>. Back above <strong>$50,200</strong> shorts are in the line of fire up to about <strong>$51,500</strong>; below <strong>$48,700</strong> the 24-hour low is next. Futures pushed the move again: <a class=\"pulse-term\" href=\"#pulseGlossary\">open interest</a> rose to about <strong>$23.2B</strong> (XWIN; 24h volume $64.18B, spot only 11%) and the <a class=\"pulse-term\" href=\"#pulseGlossary\">funding rate</a> is <strong>+0.0065%</strong>, slightly positive but calm (CryptoQuant daily +0.0059%). Spot selling eased, but spot buyers did not lead. Over 7 days, though, spot CVD is <strong>+$609.3M</strong> and futures CVD +$2.15B — both positive for the first time after 30 days of net selling. ETFs: Dec 30 <strong>+$53.2M</strong>, five sessions Dec 23–30 <strong>+$489.8M</strong>. <a class=\"pulse-term\" href=\"#pulseGlossary\">SOPR</a> improved from 0.969 (Dec 29) to <strong>0.989</strong> (Dec 30); long-term holders' average cost is <strong>$46,252</strong> (back in profit) versus <strong>$56,653</strong> for <a class=\"pulse-term\" href=\"#pulseGlossary\">short-term holders</a>, leaving rebound selling around $55–57k. Strategy made no purchases Dec 21–27 and used $242.6M to buy back preferred STRC (holds 855,000 BTC). US markets are closed today (Jan 1); ETF flows resume, then Jan 8 jobs, Jan 13 CPI and Jan 27 FOMC are the next gates.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Today’s easy picture guide",
 "easy_p": "Put the hard numbers down for a moment and look first at <strong>one picture + plain words</strong>.",
 "easy_badge": "Picture as of 2027-01-01 07:20 KST",
 "infog": {
  "kicker": "Bitcoin in plain words",
  "title": "New Year's Day — $51,657 overnight, back to $49,400: three numbers to watch today",
  "sub": "Bitcoin spiked to $51,657 as the post-quantum compromise wiped out shorts, then slipped back to $49,400 — today in three simple numbers.",
  "b1_h": "1. Price: about $48,200 → $51,657 → about $49,400",
  "b1_note": "From about $48,200 on the morning of Dec 31 it surged overnight to $51,657 (OKX $51,726) on the Waystone news, then lost $50,000 and slid back to $49,400.",
  "lad_high_e": "↑ Ceiling (overnight high)",
  "lad_high_v": "$51,657",
  "lad_now_e": "● Now (07:20 KST)",
  "lad_now_v": "about $49,400",
  "lad_low_e": "↓ Floor (Dec 31 morning · before the news)",
  "lad_low_v": "about $48,200",
  "b1_aria": "Ceiling 51,657 dollars · now about 49,400 dollars · floor about 48,200 dollars",
  "b1_key": "Key point: it held above realized price (~$49.4k) all night but fell back below it — the third failed hold since Christmas. Above $50,160–50,200 shorts get squeezed, with $51,540–51,660 as the next gate; below $48,700 comes the 24-hour low.",
  "b2_h": "2. Flows: 73% of the liquidation map is shorts above — biggest $51,540",
  "b2_note": "$331M of shorts were liquidated overnight (vs $137M of longs), and 73% of nearby liquidations ($520M) now sit in shorts above price. Another push up could force another short squeeze.",
  "m_have": "Shorts above $520M (73%)",
  "m_gap": "Longs below $191M (27%)",
  "m_have_w": "73%",
  "m_gap_w": "27%",
  "m_aria": "Liquidation map: $520M of shorts above (73%), $191M of longs below (27%) — biggest short cluster at $51,540",
  "cap_left": "↑ Short liquidations (above · biggest $51,540)",
  "cap_right": "↓ Long liquidations (below · $191M)",
  "b3_h": "3. Money: ETFs +$53.2M on Dec 30 — but −$7.34B in 2026, the first net-outflow year",
  "b3_note": "US spot ETFs took +$53.2M on Dec 30, back to inflow after a day (FBTC +$56.7M, IBIT −$8.7M; five sessions Dec 23–30 +$489.8M), while 2026 as a whole saw −$7.34B — the first annual net outflow.",
  "d_plus_e": "Dec 30 spot ETF (Dec 29 −$12.7M)",
  "d_plus_v": "+$53.2M",
  "d_minus_e": "2026 ETF total (first outflow year)",
  "d_minus_v": "−$7.34B",
  "d_aria": "Dec 30 spot ETF +53.2M dollars · 2026 cumulative −7.34B dollars",
  "b4_h": "So here's how to read it now",
  "c1_t": "Up: $49,740–50,160 → $50,200 → $51,540–51,660",
  "c1_d": "Above $50,200 shorts are at risk, with forced buying up to about $51.5k. $51,540–51,660 is strong resistance.",
  "c2_t": "Down: $48,700–48,960 → $48,170–48,450",
  "c2_d": "Below $48,700 the 24-hour low is the next support. Failing to reclaim realized price (~$49.4k) keeps the weak tone going.",
  "c3_t": "Next: US closed Jan 1 → ETF flows Jan 4 → jobs Jan 8 → CPI Jan 13 → FOMC Jan 27",
  "c3_d": "US markets are shut today for New Year's Day so ETF data rests. 2027 forecasts range from CryptoQuant's 74–99K up to $150K.",
  "foot": "Plain-language infographic · Not investment advice · As of 2027-01-01 07:20 KST"
 },
 "figcap": "Figure 1. New Year's Day check — hit <strong>$51,657</strong> overnight and <strong>about $49,434 at 07:16 KST</strong>, starting point <strong>about $48,200</strong> · liquidation map shorts above <strong>$520M (73%)</strong> vs longs below <strong>$191M</strong> · ETFs Dec 30 <strong>+$53.2M</strong> · 2026 <strong>−$7.34B</strong>. Figures as of 2027-01-01 07:20 KST.",
 "sum_k": "3-second summary",
 "sum1_b": "From about $48,200 on Dec 31 morning → $51,657 overnight (multi-week high) → about $49,400 now. Waystone compromise wiped out $331M of shorts.",
 "sum1_s": "Gave up $50,000 but still +1.2% on the day. Above $50,200 shorts get squeezed; below $48,700 the 24-hour low is next support.",
 "sum2_b": "73% of the liquidation map is now shorts above ($520M) — biggest cluster $51,540. Only $191M of longs below.",
 "sum2_s": "Funding +0.0065% and calm, open interest about $23.2B. ETFs Dec 30 +$53.2M, Dec 23–30 +$489.8M, 2026 −$7.34B.",
 "sum3_b": "Back below realized price (~$49.4k) — third failed hold since Christmas. 10-year 5.16%, oil and Iran tension, Fear &amp; Greed 19.",
 "sum3_s": "2026 closed −41.7% at $51,003. US closed Jan 1; Jan 8 jobs, Jan 13 CPI, Jan 27 FOMC.",
 "gloss_title": "Hard terms, one line each",
 "gloss": [
  [
   "Post-quantum (quantum resistance)",
   "New signatures that quantum computers cannot easily break. Waystone's compromise lets new addresses still use today's signatures alone"
  ],
  [
   "Elliptic-curve cryptography (secp256k1)",
   "The 256-bit curve Bitcoin signatures use. US agencies now urge moving quickly to bigger curves such as P-384 and P-521"
  ],
  [
   "SHRINCS",
   "A hash-based signature scheme built to resist quantum computers. Transaction size and other challenges remain"
  ],
  [
   "BIP (Bitcoin Improvement Proposal)",
   "A formal proposal to change Bitcoin's rules. Drafts still need review, testing and activation"
  ],
  [
   "Spot ETF",
   "A Bitcoin product you buy in a brokerage account. Net inflow = money coming in, net outflow = money leaving"
  ],
  [
   "Realized price",
   "The average purchase price of all Bitcoin. Above it most holders are in profit, below it they are at a loss (about $49.4k today)"
  ],
  [
   "Short squeeze (forced liquidation)",
   "When people who sold with borrowed money (shorts) are forced to buy back as price rises. $331M of shorts were liquidated overnight"
  ],
  [
   "Liquidation map",
   "A map of prices where leveraged traders get forced to sell or buy back. Price tends to get pulled toward these zones"
  ],
  [
   "Funding rate",
   "The fee longs and shorts pay each other in futures. When positive, longs (the bulls) pay"
  ],
  [
   "Fear & Greed index (19)",
   "A 0–100 gauge of market emotion. 19 is ‘extreme fear’ (up from 10 yesterday)"
  ],
  [
   "MVRV (1.01)",
   "Market value ÷ on-chain average cost. Above 1 the market as a whole is in profit. MVRV Z-Score (−0.93) divides that by its historical range — below 0 means cheaper than the past average"
  ],
  [
   "SOPR (0.989)",
   "Whether coins sold for more than they cost. Below 1 more is sold at a loss, but it is moving back toward 1"
  ],
  [
   "Spot CVD",
   "The running difference between spot buys and sells. Positive means spot buyers were stronger"
  ],
  [
   "Long/short-term holder cost basis",
   "Long-term holders $46,252 (back in profit) vs short-term holders $56,653 (at a loss). Selling pressure remains near $55–57k"
  ]
 ],
 "views_h": "5 views from people and institutions",
 "views_p": "Key points from public X posts of Dec 31, 2026–Jan 1, 2027 — open <strong>View original on X</strong> on each card to check directly.",
 "views_badge": "n=5 sample",
 "plain": "In plain words",
 "src": "View original on X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistic · Quantum safety margin",
   "date": "2027-01-01",
   "handle": "@Scaramucci",
   "role": "",
   "summary": "A government security advisory reads scary as a headline, but Blockstream CEO Adam Back's read is the opposite: ‘build in far more safety margin than you think you need so there is time to adapt if the math ever shifts.’ With a larger curve (P-521) plus a quantum-resistant backstop (SHRINCS) on the new address type, ‘Bitcoin you put away today should still be safe a decade or more from now’ — ‘not a project scrambling to survive but engineers planning for the next 50 years.’ In the last 2026 episode of All Things Markets, released the same day, Adam Back discussed why he is buying more, the real threat from AI and quantum computing, and where he sees Bitcoin in 2027.",
   "plain": "With quantum fears running high, a core Bitcoin developer explaining that the network is already preparing with a wide safety margin gave long-term holders a reason for optimism."
  },
  {
   "cls": "opt",
   "tag": "Optimistic · Relative strength vs stocks",
   "date": "2026-12-31",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnode: ‘Bitcoin relative strength is back. Bitcoin lagged stocks for most of this quarter. Over the last two days, it rose while the S&amp;P 500 fell. Two sessions isn't much but strength like this at the top of the range is what bulls want to see.’",
   "plain": "Bitcoin held up and rose on days stocks fell. Two days is little to go on, but it is a welcome signal from the bottom of the range."
  },
  {
   "cls": "neu",
   "tag": "Neutral · $50K resistance and macro",
   "date": "2027-01-01",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "CryptoQuant-affiliated @CryptoOnchain: ‘Despite panic selling easing, BTC struggles to break the $50K resistance as rising 10-year Treasury yields and Fed tightening fears weigh on risk assets. With exchange reserves retracing recent declines, market sentiment remains cautious ahead of potential macro shifts.’ Its Dec 31 daily brief was also ‘NEUTRAL’: funding +0.0059% (7-day average +0.0058%), 24h liquidations short $35.0M vs long $8.5M, Coinbase premium −0.1019 (7-day average −0.0862). It flagged headline CPI at 3.68% (prior 3.91%) as a risk.",
   "plain": "A neutral diagnosis: the bad news has calmed down, but there is not yet enough evidence that things have improved."
  },
  {
   "cls": "neu",
   "tag": "Neutral · CryptoQuant 2027 outlook",
   "date": "2026-12-31",
   "handle": "@mayomi15319",
   "role": "",
   "summary": "A summary of CryptoQuant's Dec 30 2027 bitcoin high forecast: conservative 74K, base 84K, optimistic 99K. On-chain now: realized price $49.4K, MVRV Z-Score (how cheap versus its historical average) −0.93 — undervalued territory similar to the 2018 and 2022 bear-market lows. But the time spent below realized price averaged 253 days in past cycles and is just 25 days now; three months after the first break below it, returns averaged −22%, and +31% after 12 months. ‘Entering an undervalued zone and starting a bull market are different things, and the Fed's extra tightening is still a factor,’ so time to build a base is needed.",
   "plain": "‘Cheap by history, yes — but past bottoms took 253 days on average and we are on day 25.’ A long-horizon neutral view."
  },
  {
   "cls": "def",
   "tag": "Defensive · Institutional index",
   "date": "2027-01-01",
   "handle": "@xwincapital",
   "role": "",
   "summary": "The XWIN CAPITAL INDEX (2027-01-01) is 39/100, up 3 points from 36 but still in the ‘mild decline’ band (20–39). ‘Large holders' accumulation and a recovery in spot demand have begun; the question is whether the short-covering bounce can turn into a sustained uptrend.’ Market summary: BTC broke $51,000 intraday; Dec 30 spot ETF +$53.2M (FBTC +$56.7M, IBIT −$8.7M); about $424.8M liquidated in 24h, 82.4% shorts; MVRV 1.01, realized price $49,286; adjusted SOPR 0.969 (Dec 29) → 0.989 (Dec 30); 7-day spot CVD +$609.3M; US 10-year 5.15%, dollar index 107.10; Fear &amp; Greed 19; DVOL 59.0; dominance 53.0%. Per Santiment, addresses holding 10–10,000 BTC added more than 80,000 BTC since Dec 17, and Strategy made no purchases Dec 21–27, using $242.6M to buy back preferred STRC (holds 855,000 BTC).",
   "plain": "39 is still a ‘mild decline’ score, but leverage is being cleaned out and large holders are quietly buying — an improving decline."
  }
 ],
 "cross_h": "Short-term views are noise — judge with the long-term indicators",
 "cross_lead": "Today’s X views are <strong>optimistic 40% · neutral 40% · defensive 20%</strong> — optimistic and neutral are tied. Cross-check where we stand on BT Cycle’s three long-term indicators.",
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
   "We sampled the 5 public posts about market direction on X (Twitter) from Dec 31, 2026–Jan 1, 2027, and classified them as optimistic 2 (40%), neutral·watching 2 (40%), cautious·defensive 1 (20%). With only 5 posts (n=5), there is no statistical representativeness; it is a reference indicator for reading the market mood."
  ],
  [
   "Why did Bitcoin rise or fall today?",
   "From about $48,200 on the morning of Dec 31, bitcoin surged overnight to $51,657 (OKX intraday $51,726) after developer Matt Corallo announced a compromise on the post-quantum upgrade Waystone (new addresses may use existing signatures alone) and three draft BIPs were published a month early. In 24 hours $331M of BTC shorts were liquidated (vs $137M of longs; $818M across crypto), US spot ETFs took +$53.2M on Dec 30, and Fear &amp; Greed rose from 10 to 19. On the other side, the 10-year yield at 5.15–5.16%, higher oil (WTI $80.6) on Iran tension and lower US stocks took back most of the rally; bitcoin lost $50,000 and fell back below realized price (about $49.4k) for the third time since Christmas. It now trades near $49,400 (+1.2%). Resistance $49,740–50,160 and $51,540–51,660; support $48,700–48,960 and $48,170–48,450."
  ],
  [
   "Can I decide to trade based on the market pulse alone?",
   "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — bottom similarity (bottom.html), overheat score (peak.html) and halving position (halving.html). This page is not investment advice."
  ],
  [
   "Where can I check the original figures and quotes?",
   "Each view card's ‘View original on X’ button takes you straight to the post. Figures are as shown in public posts as of 2027-01-01 07:20 KST and may change afterwards."
  ]
 ],
 "faq3_html": "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — <a href=\"/en/bottom.html\">bottom similarity</a>, <a href=\"/en/peak.html\">overheat score</a> and <a href=\"/en/halving.html\">halving position</a>. This page is not investment advice.",
 "disc_title": "Investor notice · Sources",
 "disc": "This page is information summarising 5 posts publicly available on X (Twitter) on Dec 31, 2026–Jan 1, 2027 and is not investment advice nor a recommendation to buy or sell. A sample of n=5 has no statistical representativeness. Open the <strong>View original on X</strong> link on each view card to check the original text and context. Quoted figures are as shown in the original posts and may change afterwards. Crypto assets are high-risk and you can lose your entire principal. <a href=\"/en/about.html#disclaimer\">Full disclaimer</a>",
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
 "foot_bottom_l": "Market pulse sources: 5 public X posts of Dec 31, 2026–Jan 1, 2027 (original link on each card) · sample n=5",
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
 "desc": "Warum Bitcoin heute stieg oder fiel und wie Anleger gestimmt sind — jeden Morgen in einem Bild und 3 Zeilen einfach erklärt. Optimistisch 40% · Neutral 40% · Defensiv 20%.",
 "keywords": "Bitcoin Marktpuls, Bitcoin Stimmung, warum Bitcoin heute fiel, X Twitter Stimmen, Bitcoin Markttemperatur, Quantensicherheit, Waystone, Short Squeeze, Liquidationskarte, Spot-ETF, Fear and Greed Index, MVRV, SOPR",
 "author": "Chiyong Kim | Betreiber von BT Cycle",
 "tw_title": "Bitcoin-Marktpuls: Warum Bitcoin heute bewegte | BT Cycle",
 "tw_desc": "Gründe für Bitcoins Anstieg und Rückfall und die Anlegerstimmung, ohne Fachjargon in einem Bild und 3 Zeilen erklärt.",
 "art_headline": "Warum Bitcoin sich heute bewegte — Marktpuls aus 5 X-Stimmen (2027-01-01)",
 "art_desc": "Ein Stimmungs-Schnappschuss, der 5 öffentliche X-Stimmen (Twitter) vom 31. Dez. 2026–1. Jan. 2027 in optimistisch, neutral und defensiv teilt — mit heutiger Markttemperatur, Gründen für die Bewegung und Zuflusspunkten.",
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
 "eyebrow": "Bitcoin Market Pulse · 2027-01-01",
 "h1": "Bitcoin heute: <span class=\"hl\">Warum</span> bewegte er sich?",
 "lead": "Wir haben 5 öffentliche Marktstimmen gesammelt, die am 31. Dez. 2026–1. Jan. 2027 auf X (Twitter) veröffentlicht wurden, und sie in <strong>optimistisch, neutral und defensiv</strong> geteilt. Die Stichprobe ist klein (n=5), bitte lesen Sie sie nur als Stimmungsbarometer. Unbekannte Begriffe werden unten im <a class=\"pulse-term\" href=\"#easy-picture\">Bildleitfaden</a> in einer Zeile erklärt.",
 "stamp1": "Stand 2027-01-01 07:20 KST",
 "stamp2": "Öffentliche X-Posts, Stichprobe n=5",
 "stamp3": "Keine Anlageberatung",
 "gauge_k": "Heutige Markttemperatur",
 "gauge_verdict": "<span class=\"hl\">Optimistisch · Neutral je 40%</span> — $51.657 über Nacht, $331 M Shorts liquidiert, jetzt $49.400",
 "gauge_n": "Stichprobe n=5 · 31. Dez. 2026–1. Jan. 2027",
 "gauge_aria": "Stimmungs-Thermometer: optimistisch 2 Posts 40%, neutral 2 Posts 40%, defensiv 1 Post 20% — optimistisch und neutral gleichauf bei 40%",
 "gauge_read": "Von rund <strong>$48.200</strong> am Morgen des 31. Dez. stieg Bitcoin über Nacht auf ein Mehrwochenhoch von <strong>$51.657</strong> (OKX intraday $51.726), nachdem Entwickler Matt Corallo einen Kompromiss beim Post-Quanten-Upgrade Waystone verkündet hatte und drei BIP-Entwürfe erschienen — Shorts mussten zurückkaufen (24 Std.: <strong>$331 M</strong> BTC-Shorts liquidiert gegen $137 M Longs; $818 M im gesamten Krypto-Markt). Danach gab der Kurs den größten Teil wieder ab, als die US-10-Jahres-Rendite auf <strong>5,15–5,16%</strong> stieg, Öl wegen der Iran-Spannungen kletterte und US-Aktien fielen: $50.000 gingen verloren, um <strong>07:16 KST stand Bitcoin bei rund $49.434 (+1,2%)</strong>. Optimistisch (40%) stützt sich auf @Scaramuccis Einschätzung, dass <strong>die Post-Quanten-Migration mit großer Sicherheitsmarge für die nächsten 50 Jahre gebaut wird</strong>, und auf @glassnodes Hinweis, dass <strong>Bitcoin stieg, während der S&amp;P 500 fiel</strong>; Neutral (40%) auf @CryptoOnchains Sicht, dass <strong>$50K den Kurs deckeln, während sich die Börsenreserven erholen und die Makrolage vorsichtig bleibt</strong>, und auf @mayomi15319s Zusammenfassung von <strong>CryptoQuants 2027er-Hoch von 74–99K — billig, aber die Bodenbildung hat gerade erst begonnen</strong>; Defensiv (20%) auf dem <strong>XWIN-Index bei 39/100 (schwacher Abwärtstrend, verbessernd)</strong>.",
 "l_opt": "Optimistisch",
 "l_neu": "Neutral",
 "l_def": "Defensiv",
 "l_opt_n": "2 Posts",
 "l_neu_n": "2 Posts",
 "l_def_n": "1 Post",
 "why_h": "Warum stieg und fiel es heute",
 "why_p": "Gründe für den Anstieg · Gründe für den Rückzug · Kapitalfluss — in drei Karten.",
 "up_badge": "↑ Grund für den Anstieg",
 "up_k": "Waystone-Kompromiss · $331 M Shorts liquidiert · 30. Dez. ETF +$53,2 M",
 "up_num": "$51,657",
 "up_p": "Von rund <strong>$48.200</strong> am Morgen des 31. Dez. sprang Bitcoin über Nacht um rund <strong>+7%</strong> auf <strong>$51.657</strong> (Mehrwochenhoch; OKX intraday $51.726). Auslöser war Bitcoin-Entwickler Matt Corallo mit einem Kompromiss beim <a class=\"pulse-term\" href=\"#pulseGlossary\">Post-Quanten</a>-Upgrade ‘Waystone’: Wallets des neuen Adresstyps dürfen allein die bestehende Bitcoin-Signatur (secp256k1) nutzen, womit der größte Streitpunkt mit dem Rivalen ‘Hashstone’ entfällt. Drei <a class=\"pulse-term\" href=\"#pulseGlossary\">BIP</a>-Entwürfe (Waystone, Wayscript, Schnorr-Signaturen für secp521r1) wurden einen Monat früher als geplant veröffentlicht. Es ist noch ein Entwurf ohne Aktivierungsdatum, aber Händler feierten es. Shorts mussten zurückkaufen: <strong>$331 M</strong> BTC-Shorts wurden in 24 Stunden liquidiert gegen <strong>$137 M</strong> Longs, im gesamten Krypto-Markt <strong>$818 M</strong> (CoinGlass zählt $425 M BTC-Liquidationen, 82,4% Shorts, rund $350 M). US-<a class=\"pulse-term\" href=\"#pulseGlossary\">Spot-ETFs</a> nahmen am 30. Dez. <strong>+$53,2 M</strong> auf — zurück im Zufluss nach −$12,7 M am Vortag (FBTC +$56,7 M, IBIT −$8,7 M; fünf Handelstage 23.–30. Dez. <strong>+$489,8 M</strong>). Der <a class=\"pulse-term\" href=\"#pulseGlossary\">Fear &amp; Greed</a>-Index stieg von 10 auf <strong>19</strong> — noch extreme Angst, aber nicht mehr am Tiefpunkt. <a class=\"pulse-term\" href=\"#pulseGlossary\">MVRV</a> eroberte mit 1,01 die 1,0 zurück (Realized Price $49.286), der 7-Tage-<a class=\"pulse-term\" href=\"#pulseGlossary\">Spot-CVD</a> drehte auf <strong>+$609,3 M</strong>, und Adressen mit 10–10.000 BTC legten seit dem 17. Dez. mehr als <strong>80.000 BTC</strong> zu (Santiment).",
 "down_badge": "↓ Grund für den Rückzug",
 "down_k": "10-Jahres-Rendite 5,16% · Öl und Iran-Spannung · drittes Scheitern über Realized Price · 2026 ETF −$7,3 Mrd.",
 "down_num": "$49,400",
 "down_p": "Der Anstieg hielt nicht. Zum Jahresende drehte die Stimmung: US-Aktien schlossen den vierten Tag in Folge tiefer (S&amp;P 500 <strong>−0,9%</strong>; 2026 +6,1%), die US-10-Jahres-Rendite kletterte auf <strong>5,15–5,16%</strong> (+9 bp). Neue US-Zölle von 15% auf raffiniertes Kupfer ab 2027 und Berichte über mögliche US-Angriffe auf Iran trieben das Öl nach oben (WTI <strong>$80,6</strong>). Bitcoin gab <strong>$50.000</strong> auf, rutschte bis 05:36 KST auf rund <strong>$49.200</strong> und steht um <strong>07:16 KST bei $49.434 (+1,2%)</strong> — höher als gestern, aber der Großteil der Nacht-Rally ist weg. Die ganze Nacht hielt Bitcoin über dem <a class=\"pulse-term\" href=\"#pulseGlossary\">Realized Price</a> (rund $49,4k), fiel nun wieder darunter — das <strong>dritte Scheitern seit Weihnachten</strong>. Am selben Tag mahnten fünf US-Behörden (NSA, NIST, CISA, ODNI, ONCD) nach mathematischen Funden von KI-Laboren einen schnelleren Abschied von der <a class=\"pulse-term\" href=\"#pulseGlossary\">Elliptische-Kurven-Kryptografie</a> an (Bitcoins 256-Bit-secp256k1 gehört dazu; NIST stuft Kurven unter 384 Bit sofort herab). Das Signal der Dezember-<a class=\"pulse-term\" href=\"#pulseGlossary\">FOMC-Protokolle</a> nach weiteren Zinserhöhungen gilt weiter. Bitcoin schloss 2026 bei <strong>$51.003</strong>, <strong>−41,7%</strong> im Jahr, und US-Spot-ETFs verzeichneten rund <strong>−$7,3–8 Mrd.</strong> — der erste Jahresabfluss seit Start. Bloomberg-Intelligence-Experte Mike McGlone nannte ein Bären-Szenario von $10.000. Widerstand <strong>$49.740–50.160</strong>, dann <strong>$51.540–51.660</strong>; Unterstützung <strong>$48.700–48.960</strong>, dann <strong>$48.170–48.450</strong>.",
 "flow_badge": "⇄ Kapitalfluss",
 "flow_k": "73% der nahen Liquidationen sind Shorts darüber ($520 M) · größter Cluster $51.540 · Funding leicht positiv",
 "flow_num": "$520M",
 "flow_p": "Die <a class=\"pulse-term\" href=\"#pulseGlossary\">Liquidationskarte</a> hat sich komplett gedreht. Um 05:36 KST liegen <strong>73%</strong> der nahen Liquidationsstufen in Shorts über dem Kurs (<strong>$520 M</strong>) gegenüber <strong>$191 M</strong> Longs darunter; der größte Short-Cluster liegt bei <strong>$51.540</strong>. Über <strong>$50.200</strong> geraten Shorts bis rund <strong>$51.500</strong> ins Visier; unter <strong>$48.700</strong> kommt das 24-Stunden-Tief. Wieder waren Futures der Treiber: Das <a class=\"pulse-term\" href=\"#pulseGlossary\">Open Interest</a> stieg auf rund <strong>$23,2 Mrd.</strong> (XWIN; 24-Std.-Umsatz $64,18 Mrd., Spot nur 11%), die <a class=\"pulse-term\" href=\"#pulseGlossary\">Funding Rate</a> liegt bei <strong>+0,0065%</strong> — leicht positiv, aber ruhig (CryptoQuant täglich +0,0059%). Der Spot-Verkauf ließ nach, doch Spot-Käufer führten nicht. Über 7 Tage sind Spot-CVD <strong>+$609,3 M</strong> und Futures-CVD +$2,15 Mrd. — nach 30 Tagen Nettoverkauf erstmals beide positiv. ETFs: 30. Dez. <strong>+$53,2 M</strong>, fünf Tage 23.–30. Dez. <strong>+$489,8 M</strong>. <a class=\"pulse-term\" href=\"#pulseGlossary\">SOPR</a> verbesserte sich von 0,969 (29. Dez.) auf <strong>0,989</strong> (30. Dez.); Langfristhalter liegen mit durchschnittlich <strong>$46.252</strong> wieder im Gewinn, <a class=\"pulse-term\" href=\"#pulseGlossary\">Kurzfristhalter</a> mit <strong>$56.653</strong> im Minus — Rückschlagverkäufe um $55–57k bleiben. Strategy kaufte vom 21.–27. Dez. nicht und verwendete $242,6 M für Rückkäufe der Vorzugsaktie STRC (Bestand 855.000 BTC). Die US-Märkte sind heute (1. Jan.) geschlossen; danach ETF-Zuflüsse, 8. Jan. Arbeitsmarkt, 13. Jan. CPI, 27. Jan. FOMC.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Heutige Bild-Erklärung — ganz einfach",
 "easy_p": "Die schwierigen Zahlen kurz beiseitelegen und zuerst <strong>ein Bild + einfache Worte</strong> ansehen.",
 "easy_badge": "Bildstand 2027-01-01 07:20 KST",
 "infog": {
  "kicker": "Bitcoin im Klartext",
  "title": "Neujahrstag — $51.657 über Nacht, zurück auf $49.400: drei Zahlen für heute",
  "sub": "Bitcoin schoss auf $51.657, als der Post-Quanten-Kompromiss Shorts auslöschte, und fiel dann auf $49.400 zurück — heute in drei einfachen Zahlen.",
  "b1_h": "1. Kurs: rund $48.200 → $51.657 → rund $49.400",
  "b1_note": "Von rund $48.200 am Morgen des 31. Dez. stieg Bitcoin über Nacht auf $51.657 (OKX $51.726), gab dann $50.000 auf und fiel auf $49.400 zurück.",
  "lad_high_e": "↑ Decke (Nacht-Hoch)",
  "lad_high_v": "$51.657",
  "lad_now_e": "● Jetzt (07:20 KST)",
  "lad_now_v": "rund $49.400",
  "lad_low_e": "↓ Boden (31. Dez. morgens · vor der News)",
  "lad_low_v": "rund $48.200",
  "b1_aria": "Decke 51.657 Dollar · jetzt rund 49.400 Dollar · Boden rund 48.200 Dollar",
  "b1_key": "Kernpunkt: Die Nacht über hielt es über dem Realized Price (~$49,4k), nun fiel es wieder darunter — das dritte Scheitern seit Weihnachten. Über $50.160–50.200 werden Shorts ausgelöst, nächstes Tor $51.540–51.660; unter $48.700 kommt das 24-Stunden-Tief.",
  "b2_h": "2. Fluss: 73% der Liquidationskarte sind Shorts darüber — größter Cluster $51.540",
  "b2_note": "Über Nacht wurden $331 M Shorts liquidiert (gegen $137 M Longs); jetzt liegen 73% der nahen Liquidationen ($520 M) in Shorts über dem Kurs. Ein weiterer Schub nach oben könnte wieder einen Short Squeeze auslösen.",
  "m_have": "Shorts darüber $520 M (73%)",
  "m_gap": "Longs darunter $191 M (27%)",
  "m_have_w": "73%",
  "m_gap_w": "27%",
  "m_aria": "Liquidationskarte: Shorts darüber 520 M Dollar (73%), Longs darunter 191 M Dollar (27%) — größter Short-Cluster bei 51.540 Dollar",
  "cap_left": "↑ Short-Liquidationen (darüber · größter $51.540)",
  "cap_right": "↓ Long-Liquidationen (darunter · $191 M)",
  "b3_h": "3. Geld: ETFs +$53,2 M am 30. Dez. — 2026 aber −$7,34 Mrd., erstes Abflussjahr",
  "b3_note": "US-Spot-ETFs nahmen am 30. Dez. +$53,2 M auf (FBTC +$56,7 M, IBIT −$8,7 M; fünf Tage 23.–30. Dez. +$489,8 M), während 2026 insgesamt −$7,34 Mrd. brachten — der erste Jahresabfluss.",
  "d_plus_e": "Spot-ETF 30. Dez. (29. Dez. −$12,7 M)",
  "d_plus_v": "+$53,2 M",
  "d_minus_e": "ETF 2026 gesamt (erstes Verlustjahr)",
  "d_minus_v": "−$7,34 Mrd.",
  "d_aria": "Spot-ETF am 30. Dezember +53,2 M Dollar · 2026 kumuliert −7,34 Mrd. Dollar",
  "b4_h": "So liest man das jetzt",
  "c1_t": "Oben: $49.740–50.160 → $50.200 → $51.540–51.660",
  "c1_d": "Über $50.200 geraten Shorts in Gefahr, mit Zwangsrückkäufen bis rund $51,5k. $51.540–51.660 ist starker Widerstand.",
  "c2_t": "Unten: $48.700–48.960 → $48.170–48.450",
  "c2_d": "Unter $48.700 ist das 24-Stunden-Tief die nächste Unterstützung. Ohne Rückeroberung des Realized Price (~$49,4k) bleibt es schwach.",
  "c3_t": "Nächstes: 1. Jan. US-Börsen zu → 4. Jan. ETF-Daten → 8. Jan. Jobs → 13. Jan. CPI → 27. Jan. FOMC",
  "c3_d": "Heute (Neujahr) sind die US-Märkte geschlossen, ETF-Daten ruhen. Die 2027er-Prognosen reichen von CryptoQuants 74–99K bis $150K.",
  "foot": "Bildleitfaden · Keine Anlageberatung · Stand 2027-01-01 07:20 KST"
 },
 "figcap": "Abbildung 1. Neujahrs-Check — über Nacht <strong>$51.657</strong>, um <strong>07:16 KST rund $49.434</strong>, Startpunkt <strong>rund $48.200</strong> · Liquidationskarte Shorts darüber <strong>$520 M (73%)</strong> vs. Longs darunter <strong>$191 M</strong> · ETFs 30. Dez. <strong>+$53,2 M</strong> · 2026 <strong>−$7,34 Mrd.</strong>. Stand 2027-01-01 07:20 KST.",
 "sum_k": "3-Sekunden-Zusammenfassung",
 "sum1_b": "31. Dez. morgens rund $48.200 → über Nacht $51.657 (Mehrwochenhoch) → jetzt rund $49.400. Der Waystone-Kompromiss löschte $331 M Shorts aus.",
 "sum1_s": "$50.000 abgegeben, aber +1,2% im Plus. Über $50.200 werden Shorts ausgelöst, unter $48.700 folgt das 24-Stunden-Tief.",
 "sum2_b": "73% der Liquidationskarte sind jetzt Shorts darüber ($520 M) — größter Cluster $51.540. Darunter nur $191 M Longs.",
 "sum2_s": "Funding +0,0065% ruhig, Open Interest rund $23,2 Mrd. ETFs 30. Dez. +$53,2 M, 23.–30. Dez. +$489,8 M, 2026 −$7,34 Mrd.",
 "sum3_b": "Wieder unter dem Realized Price (~$49,4k) — drittes Scheitern seit Weihnachten. 10-Jahres-Rendite 5,16%, Öl und Iran, Fear &amp; Greed 19.",
 "sum3_s": "2026 schloss −41,7% bei $51.003. 1. Jan. US zu; 8. Jan. Jobs, 13. Jan. CPI, 27. Jan. FOMC.",
 "gloss_title": "Schwierige Begriffe, in einer Zeile einfach",
 "gloss": [
  [
   "Post-Quanten (Quantensicherheit)",
   "Neue Signaturen, die Quantencomputer nicht leicht brechen können. Waystones Kompromiss lässt neue Adressen auch allein die heutige Signatur nutzen"
  ],
  [
   "Elliptische-Kurven-Kryptografie (secp256k1)",
   "Die 256-Bit-Kurve der Bitcoin-Signaturen. US-Behörden drängen nun auf schnellen Wechsel zu größeren Kurven wie P-384 und P-521"
  ],
  [
   "SHRINCS",
   "Ein hash-basiertes Signaturschema gegen Quantencomputer. Größere Transaktionen und andere Hürden bleiben"
  ],
  [
   "BIP (Bitcoin Improvement Proposal)",
   "Ein formeller Vorschlag, Bitcoins Regeln zu ändern. Entwürfe müssen noch geprüft, getestet und aktiviert werden"
  ],
  [
   "Spot-ETF",
   "Ein Bitcoin-Produkt, das man im Wertpapierkonto kauft. Nettozufluss = Geld kommt herein, Nettoabfluss = Geld geht hinaus"
  ],
  [
   "Realized Price",
   "Der durchschnittliche Kaufpreis aller Bitcoin. Darüber sind die meisten im Gewinn, darunter im Verlust (heute rund $49,4k)"
  ],
  [
   "Kurzfristhalter (STH)",
   "Leute, die kürzlich gekauft haben. Ihr Durchschnittskosten liegt bei $56.653 — Verluste machen Verkäufe bei Erholung wahrscheinlich"
  ],
  [
   "Liquidationskarte",
   "Eine Karte der Kurse, an denen gehebelte Händler zwangsweise verkaufen oder zurückkaufen müssen. Der Kurs wird dorthin gezogen"
  ],
  [
   "Funding Rate",
   "Die Gebühr, die Longs und Shorts in Futures einander zahlen. Ist sie positiv, zahlen die Longs (die Optimisten)"
  ],
  [
   "Fear &amp; Greed (19)",
   "Ein 0–100-Maß für die Marktstimmung. 19 ist ‘extreme Angst’ (gestern 10)"
  ],
  [
   "MVRV (1,01)",
   "Marktwert ÷ durchschnittliche On-Chain-Kosten. Über 1 ist der Markt im Gewinn. Der MVRV Z-Score (−0,93) teilt das durch die historische Schwankungsbreite — unter 0 heißt billiger als im historischen Schnitt"
  ],
  [
   "SOPR (0,989)",
   "Ob Coins teurer verkauft wurden, als sie kosteten. Unter 1 wird mehr mit Verlust verkauft — der Wert nähert sich aber der 1"
  ],
  [
   "Spot-CVD",
   "Die laufende Differenz zwischen Spot-Käufen und -Verkäufen. Positiv heißt: Spot-Käufer waren stärker"
  ],
  [
   "Lang-/Kurzfristhalter-Kostenbasis",
   "Langfristhalter $46.252 (wieder im Gewinn), Kurzfristhalter $56.653 (im Minus). Verkaufsdruck bleibt um $55–57k"
  ]
 ],
 "views_h": "5 Stimmen von Personen und Institutionen",
 "views_p": "Kernpunkte öffentlicher X-Posts vom 31. Dez. 2026–1. Jan. 2027 — öffnen Sie <strong>Original auf X ansehen</strong> auf jeder Karte, um direkt zu prüfen.",
 "views_badge": "n=5 Stichprobe",
 "plain": "Einfach gesagt",
 "src": "Original auf X ansehen ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistisch · Quanten-Sicherheitsmarge",
   "date": "2027-01-01",
   "handle": "@Scaramucci",
   "role": "",
   "summary": "Eine Behördenwarnung klingt in der Überschrift beängstigend, doch Blockstream-CEO Adam Back liest sie umgekehrt: ‘Man braucht viel mehr Sicherheitsmarge, als man denkt, damit Zeit bleibt, sich anzupassen, falls sich die Mathematik verschiebt.’ Mit größerer Kurve (P-521) plus quantensicherem Rückhalt (SHRINCS) im neuen Adresstyp ‘sollte Bitcoin, das Sie heute zurücklegen, in einem Jahrzehnt oder länger noch sicher sein’ — ‘kein Projekt, das ums Überleben kämpft, sondern Ingenieure, die für die nächsten 50 Jahre planen.’ In der letzten All-Things-Markets-Folge 2026, am selben Tag erschienen, sprach Adam Back darüber, warum er mehr kauft, die echte Gefahr durch KI und Quantencomputer und seine Bitcoin-Prognose für 2027.",
   "plain": "Bei großer Quantenangst erklärte ein Kernentwickler von Bitcoin, das Netzwerk bereite sich mit breiter Sicherheitsmarge vor — Grund für Optimismus bei Langfristanlegern."
  },
  {
   "cls": "opt",
   "tag": "Optimistisch · Relative Stärke gegen Aktien",
   "date": "2026-12-31",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnode: ‘Die relative Stärke von Bitcoin ist zurück. Fast das ganze Quartal hinkte Bitcoin den Aktien hinterher. In den letzten zwei Tagen stieg es, während der S&amp;P 500 fiel. Zwei Sitzungen sind nicht viel, aber solche Stärke am oberen Rand der Spanne ist es, was Bullen sehen wollen.’",
   "plain": "Bitcoin hielt an Tagen, an denen Aktien fielen, und stieg. Zwei Tage sind wenig, aber ein willkommenes Signal vom unteren Rand der Spanne."
  },
  {
   "cls": "neu",
   "tag": "Neutral · $50K-Widerstand und Makro",
   "date": "2027-01-01",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "Das CryptoQuant-nahe Konto @CryptoOnchain: ‘Auch wenn der Panikverkauf nachlässt, kämpft BTC gegen den $50K-Widerstand, weil steigende 10-Jahres-Renditen und Zinserhöhungsängste die Risikoanlagen belasten. Während sich die Börsenreserven von ihrem jüngsten Rückgang erholen, bleibt die Stimmung vor möglichen Makro-Wechseln vorsichtig.’ Der Tagesbericht vom 31. Dez. war ebenfalls ‘NEUTRAL’: Funding +0,0059% (7-Tage-Schnitt +0,0058%), 24-Std.-Liquidationen Shorts $35,0 M vs. Longs $8,5 M, Coinbase-Prämie −0,1019 (7-Tage-Schnitt −0,0862). Die Headline-CPI von 3,68% (zuvor 3,91%) nannte es als Risiko.",
   "plain": "Eine neutrale Diagnose: Die schlechten Nachrichten haben sich beruhigt, aber Belege für eine Besserung fehlen noch."
  },
  {
   "cls": "neu",
   "tag": "Neutral · CryptoQuant-Ausblick 2027",
   "date": "2026-12-31",
   "handle": "@mayomi15319",
   "role": "",
   "summary": "Eine Zusammenfassung von CryptoQuants am 30. Dez. veröffentlichter Hochprognose für Bitcoin 2027: konservativ 74K, Basis 84K, optimistisch 99K. On-Chain aktuell: Realized Price $49,4K, MVRV Z-Score (wie günstig im Vergleich zum historischen Schnitt) −0,93 — Unterbewertungszone ähnlich den Bärenmarkttiefs 2018 und 2022. Doch die Zeit unter dem Realized Price betrug früher im Schnitt 253 Tage, jetzt erst 25 Tage; drei Monate nach dem ersten Bruch darunter lagen die Renditen im Schnitt bei −22%, nach 12 Monaten bei +31%. ‘In einer Unterbewertungszone zu sein und dass ein Bullenmarkt beginnt, sind zweierlei, und die zusätzliche Straffung der Fed bleibt ein Faktor’ — Zeit für eine Bodenbildung sei nötig.",
   "plain": "‘Historisch günstig, ja — aber frühere Böden brauchten im Schnitt 253 Tage, und wir stehen erst bei Tag 25.’ Eine neutrale Langfristmeinung."
  },
  {
   "cls": "def",
   "tag": "Defensiv · Institutioneller Index",
   "date": "2027-01-01",
   "handle": "@xwincapital",
   "role": "",
   "summary": "Der XWIN CAPITAL INDEX (2027-01-01) liegt bei 39/100, drei Punkte über den 36 des Vortags, aber weiter im Bereich ‘schwacher Abwärtstrend’ (20–39). ‘Die Akkumulation großer Halter und eine Erholung der Spot-Nachfrage haben begonnen; entscheidend ist, ob der von Short-Eindeckungen getragene Sprung in einen nachhaltigen Aufwärtstrend übergeht.’ Marktüberblick: BTC durchbrach intraday $51.000; Spot-ETF am 30. Dez. +$53,2 M (FBTC +$56,7 M, IBIT −$8,7 M); rund $424,8 M in 24 Std. liquidiert, 82,4% Shorts; MVRV 1,01, Realized Price $49.286; adjustierter SOPR 0,969 (29. Dez.) → 0,989 (30. Dez.); 7-Tage-Spot-CVD +$609,3 M; US-10-Jahres-Rendite 5,15%, Dollarindex 107,10; Fear &amp; Greed 19; DVOL 59,0; Dominanz 53,0%. Laut Santiment legten Adressen mit 10–10.000 BTC seit dem 17. Dez. mehr als 80.000 BTC zu, und Strategy kaufte vom 21.–27. Dez. nicht, sondern steckte $242,6 M in Rückkäufe der Vorzugsaktie STRC (Bestand 855.000 BTC).",
   "plain": "39 ist noch ‘schwacher Abwärtstrend’, aber Hebel wird abgebaut und große Halter kaufen leise — ein Abwärtstrend, der sich verbessert."
  }
 ],
 "cross_h": "Kurzfristige Stimmen sind Lärm — urteilen Sie mit den Langfrist-Indikatoren",
 "cross_lead": "Die heutigen X-Stimmen sind <strong>optimistisch 40% · neutral 40% · defensiv 20%</strong> — optimistisch und neutral gleichauf. Prüfen Sie unsere Position mit den drei Langfrist-Indikatoren von BT Cycle.",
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
   "Wie werden die Prozente optimistisch, neutral und defensiv im Marktpuls berechnet?",
   "Wir haben die 5 öffentlichen Posts zur Marktrichtung auf X (Twitter) vom 31. Dez. 2026–1. Jan. 2027 als Stichprobe genommen und sie als optimistisch 2 (40%), neutral·abwartend 2 (40%), vorsichtig·defensiv 1 (20%) eingeordnet. Bei nur 5 Posts (n=5) gibt es keine statistische Repräsentativität; es ist ein Referenzmaß für die Marktstimmung."
  ],
  [
   "Warum stieg oder fiel Bitcoin heute?",
   "Von rund $48.200 am Morgen des 31. Dez. sprang Bitcoin über Nacht auf $51.657 (OKX intraday $51.726), nachdem Entwickler Matt Corallo einen Kompromiss beim Post-Quanten-Upgrade Waystone (neue Adressen dürfen allein die bestehende Signatur nutzen) verkündet und drei BIP-Entwürfe einen Monat früher erschienen waren. In 24 Stunden wurden $331 M BTC-Shorts liquidiert (gegen $137 M Longs; $818 M im Krypto-Markt), US-Spot-ETFs nahmen am 30. Dez. +$53,2 M auf, Fear &amp; Greed stieg von 10 auf 19. Dagegen nahmen die 10-Jahres-Rendite von 5,15–5,16%, steigendes Öl (WTI $80,6) wegen Iran und fallende US-Aktien den größten Teil zurück; Bitcoin verlor $50.000 und fiel zum dritten Mal seit Weihnachten unter den Realized Price (rund $49,4k). Jetzt rund $49.400 (+1,2%). Widerstand $49.740–50.160 und $51.540–51.660; Unterstützung $48.700–48.960 und $48.170–48.450."
  ],
  [
   "Kann ich allein anhand des Marktpulses handeln?",
   "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist Referenzmaterial. Prüfen Sie Ihre eigentliche Entscheidung zusammen mit den Langfrist-Indikatoren von BT Cycle — Bodensimilarität (bottom.html), Überhitzungsscore (peak.html) und Halving-Position (halving.html). Diese Seite ist keine Anlageberatung."
  ],
  [
   "Wo kann ich die ursprünglichen Zahlen und Zitate prüfen?",
   "Der Knopf ‘Original auf X ansehen’ auf jeder Karte führt direkt zum Beitrag. Die Zahlen entsprechen den öffentlichen Posts mit Stand 2027-01-01 07:20 KST und können sich danach ändern."
  ]
 ],
 "faq3_html": "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche Entscheidung mit den Langfrist-Indikatoren von BT Cycle — <a href=\"/de/bottom.html\">Bodenähnlichkeit</a>, <a href=\"/de/peak.html\">Überhitzungs-Score</a>, <a href=\"/de/halving.html\">Halving-Position</a> — gegenprüfen. Diese Seite ist keine Anlageberatung.",
 "disc_title": "Anlegerhinweis · Quellenangabe",
 "disc": "Diese Seite fasst 5 Beiträge zusammen, die am 31. Dez. 2026–1. Jan. 2027 öffentlich auf X (Twitter) erschienen, und ist keine Anlageberatung und keine Kauf- oder Verkaufsempfehlung. Eine Stichprobe von n=5 ist nicht statistisch repräsentativ. Öffnen Sie den Link <strong>Original auf X ansehen</strong> auf jeder Karte, um Originaltext und Kontext zu prüfen. Zitierte Zahlen entsprechen den Originalbeiträgen und können sich danach ändern. Krypto-Assets sind hochriskant, ein Totalverlust ist möglich. <a href=\"/de/about.html#disclaimer\">Vollständiger Haftungsausschluss</a>",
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
 "foot_bottom_l": "Marktpuls-Quellen: 5 öffentliche X-Posts vom 31. Dez. 2026–1. Jan. 2027 (Originallink auf jeder Karte) · Stichprobe n=5",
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
 "desc": "今日ビットコインが上がった・下がった理由と投資家心理を、毎朝1枚の図と3行でやさしく解説。楽観 40%·中立 40%·防御 20%.",
 "keywords": "ビットコイン市場パルス, ビットコイン心理, 今日ビットコインが動いた理由, X ツイッターの視点, ビットコイン市場温度, 耐量子, ウェイストーン, ショートスクイーズ, 清算マップ, 現物ETF, 恐怖貪欲指数, MVRV, SOPR",
 "author": "Chiyong Kim | BT Cycle 運営者",
 "tw_title": "ビットコイン市場パルス：今日なぜ動いた？ | BT Cycle",
 "tw_desc": "ビットコイン上昇・下落の理由と投資家心理を、むずかしい言葉なしで図と3行でやさしく見る毎朝のブリーフィングです。",
 "art_headline": "今日ビットコインはなぜ動いたか — Xの視点5件で見る市場パルス（2027-01-01）",
 "art_desc": "2026-12-31〜2027-01-01にX（ツイッター）で公開された視点5件を楽観・中立・防御に分け、今日の市場温度・上下の理由・需給ポイントをまとめた市場心理スナップショット。",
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
 "eyebrow": "Bitcoin Market Pulse · 2027-01-01",
 "h1": "今日のビットコイン、<span class=\"hl\">なぜ</span>動いた？",
 "lead": "X（ツイッター）に2026-12-31〜2027-01-01に公開された市場の視点5件を集め、<strong>楽観・中立・防御</strong>に分けました。標本が小さい（n=5）ので、雰囲気を読む参考程度にご覧ください。初めて見る用語は下の<a class=\"pulse-term\" href=\"#easy-picture\">やさしい図解</a>で一行にまとめています。",
 "stamp1": "基準 2027-01-01 07:20 KST",
 "stamp2": "X 公開投稿サンプル n=5",
 "stamp3": "投資助言ではありません",
 "gauge_k": "今日の市場温度",
 "gauge_verdict": "<span class=\"hl\">楽観・中立 各40%</span> — 夜間に$51,657、ショート$331M清算のあと$49,400",
 "gauge_n": "標本 n=5 · 2026-12-31〜2027-01-01",
 "gauge_aria": "市場の見方温度計：楽観2件40%、中立2件40%、防御1件20% — 楽観と中立が40%で同率",
 "gauge_read": "12/31の朝<strong>約$48,200</strong>だったビットコインは、開発者マット・コラロが耐量子アップグレード「ウェイストーン」の妥協案を発表しBIP草案3件が公開されたことで、夜間に<strong>$51,657</strong>（数週間ぶり高値、OKX日中$51,726）まで急伸し、ショートが強制買い戻しに追い込まれました（24時間でビットコインのショート<strong>$331M</strong>が清算、ロング$137M、暗号資産全体$818M）。その後は米10年債利回り<strong>5.15〜5.16%</strong>、イラン情勢で原油上昇、米株下落に押されて<strong>$50,000</strong>を手放し、<strong>07:16 KSTに約$49,434（+1.2%）</strong>まで戻しました。楽観（40%）は「<strong>耐量子移行は今後50年を見据え大きな安全余裕で進む</strong>」という@Scaramucciの評価と「<strong>S&amp;P 500が下がる日にビットコインは上がった</strong>」という@glassnodeの指摘に、中立（40%）は「<strong>$50Kが抵抗で、取引所残高は戻り始めマクロは慎重</strong>」という@CryptoOnchainの見方と「<strong>クリプトクアントの2027年高値74〜99K、割安だが底固めは始まったばかり</strong>」という@mayomi15319の要約に、防御（20%）は「<strong>XWIN指数39/100（弱い下落・改善中）</strong>」に立っています。",
 "l_opt": "楽観",
 "l_neu": "中立",
 "l_def": "防御",
 "l_opt_n": "2件",
 "l_neu_n": "2件",
 "l_def_n": "1件",
 "why_h": "今日なぜ上がった・下がった",
 "why_p": "上がった材料 · 戻された材料 · 需給 — 3枚でまとめました。",
 "up_badge": "↑ 上がった理由",
 "up_k": "ウェイストーン妥協案 · ショート$331M清算 · 12/30 ETF +$53.2M",
 "up_num": "$51,657",
 "up_p": "12/31の朝<strong>約$48,200</strong>だったビットコインは、夜間に<strong>約+7%</strong>上がって<strong>$51,657</strong>（数週間ぶり高値、OKX日中$51,726）まで急伸しました。引き金はビットコイン開発者マット・コラロ（Matt Corallo）による<a class=\"pulse-term\" href=\"#pulseGlossary\">耐量子</a>アップグレード「ウェイストーン（Waystone）」の妥協案です。新しいアドレス型のウォレットが既存のビットコイン署名（secp256k1）だけを使えるようにし、競合案「ハッシュストーン（Hashstone）」との最大の対立点が縮まりました。同じ日にウェイストーン・ウェイスクリプト・secp521r1署名の<a class=\"pulse-term\" href=\"#pulseGlossary\">BIP</a>草案3件が予定より1か月早く公開されています。まだ草案で有効化の日付はありませんが、トレーダーは大きく歓迎しました。ショートは強制買い戻しに追い込まれ、24時間でビットコインのショート<strong>$331M</strong>が清算、ロングは<strong>$137M</strong>、暗号資産全体では<strong>$818M</strong>でした（CoinGlass集計ではビットコイン清算$425Mのうち82.4%がショート、約$350M）。米国の<a class=\"pulse-term\" href=\"#pulseGlossary\">現物ETF</a>は12/30に<strong>+$53.2M</strong>と前日（−$12.7M）から1日で流入に戻り（FBTC +$56.7M・IBIT −$8.7M、12/23〜30の5営業日合計<strong>+$489.8M</strong>）、<a class=\"pulse-term\" href=\"#pulseGlossary\">恐怖貪欲指数</a>は10から<strong>19</strong>へ上がりました。まだ「極度の恐怖」ですが最悪からは戻っています。<a class=\"pulse-term\" href=\"#pulseGlossary\">MVRV</a>は1.01で1.0を回復（実現価格$49,286）、直近7日の<a class=\"pulse-term\" href=\"#pulseGlossary\">現物CVD</a>は<strong>+$609.3M</strong>に転じ、10〜10,000BTC保有アドレスは12/17以降<strong>80,000BTC</strong>以上増えました（Santiment）。",
 "down_badge": "↓ 戻された理由",
 "down_k": "10年債5.16%・原油とイラン緊張 · 実現価格の下に3度目の反落 · 2026年ETF −$73億",
 "down_num": "$49,400",
 "down_p": "急騰は長続きしませんでした。年末にかけて米国株は4日続落し（S&amp;P 500 <strong>−0.9%</strong>、2026年+6.1%）、米10年債利回りは<strong>5.15〜5.16%</strong>（+9bp）へ上昇しました。2027年から精製銅に15%の関税が決まり、米国のイラン空爆検討報道も重なって原油（WTI <strong>$80.6</strong>）が上がりました。ビットコインは<strong>$50,000</strong>を手放し、05:36 KSTごろに<strong>約$49,200</strong>まで下げ、<strong>07:16 KSTは$49,434（+1.2%）</strong>。前日よりは高いものの、夜間の上昇分の大部分は返しました。一晩中<a class=\"pulse-term\" href=\"#pulseGlossary\">実現価格</a>（約$49.4k）の上で耐えましたが再び下回り、クリスマス以降<strong>3度目の防衛失敗</strong>です。同じ日、米NSA・NIST・CISAなど5機関がAI研究所の数学的発見を受けて<a class=\"pulse-term\" href=\"#pulseGlossary\">楕円曲線暗号</a>から早く移るよう共同声明を出しました（256ビットsecp256k1を使うビットコインも対象、NISTは384ビット未満の曲線を即時非推奨に）。12月<a class=\"pulse-term\" href=\"#pulseGlossary\">FOMC議事録</a>の追加利上げの信号も残っています。2026年のビットコインは<strong>$51,003</strong>で終え年間<strong>−41.7%</strong>、米現物ETFは<strong>約−$73億〜80億</strong>と上場以来初の年間純流出でした。ブルームバーグ・インテリジェンスのマイク・マクグローンは「$10,000まで」の弱気シナリオを出しています。抵抗は<strong>$49,740〜50,160</strong>→<strong>$51,540〜51,660</strong>、支持は<strong>$48,700〜48,960</strong>→<strong>$48,170〜48,450</strong>です。",
 "flow_badge": "⇄ 需給ポイント",
 "flow_k": "清算マップの73%が上のショート（$520M）· 最大$51,540 · ファンディング小幅プラス",
 "flow_num": "$520M",
 "flow_p": "<a class=\"pulse-term\" href=\"#pulseGlossary\">清算マップ</a>が大きく反転しました。05:36 KST時点で直近の清算の<strong>73%</strong>が価格の上のショート（<strong>$520M</strong>）にあり、下のロングは<strong>$191M</strong>です。最大のショート群は<strong>$51,540</strong>にあります。<strong>$50,200</strong>を再び上回れば最大<strong>$51,500</strong>付近までショートが危険になり、<strong>$48,700</strong>を下回れば24時間安値が次の支持です。今回も押し上げたのは先物でした。<a class=\"pulse-term\" href=\"#pulseGlossary\">未決済建玉</a>は<strong>約$23.2B</strong>（XWIN集計、24時間取引高$641.8億・現物比率11%）に増え、<a class=\"pulse-term\" href=\"#pulseGlossary\">ファンディングレート</a>は<strong>+0.0065%</strong>と小幅プラスながら落ち着いています（クリプトクアント日次+0.0059%）。現物の売りは減りましたが、現物の買いが反発を主導したわけではありません。ただし7日間では現物CVD <strong>+$609.3M</strong>・先物CVD +$21.5億と、30日間の売り優勢から初めて転じました。ETFは12/30 <strong>+$53.2M</strong>、12/23〜30の5営業日<strong>+$489.8M</strong>。<a class=\"pulse-term\" href=\"#pulseGlossary\">SOPR</a>は0.969（12/29）→<strong>0.989</strong>（12/30）に改善し、長期保有者の平均取得原価は<strong>$46,252</strong>（利益に回復）、<a class=\"pulse-term\" href=\"#pulseGlossary\">短期保有者</a>は<strong>$56,653</strong>で$55〜57k付近の戻り売り圧力が残ります。ストラテジー（Strategy）は12/21〜27に追加購入せず、$242.6Mを優先株STRCの買い戻しに使いました（保有855,000BTC）。米国市場は今日（1/1）休場で、ETF資金の再開・1/8雇用統計・1/13 CPI・1/27 FOMCが次の関門です。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日のやさしい図解",
 "easy_p": "難しい数字はいったん脇に置いて、<strong>図1枚＋やさしい言葉</strong>で先に見ます。",
 "easy_badge": "図の基準 2027-01-01 07:20 KST",
 "infog": {
  "kicker": "やさしいビットコイン図解",
  "title": "元日 — 夜間に$51,657、$49,400に戻った、今日見る数字3つ",
  "sub": "耐量子の妥協案ニュースでショートが巻き戻り$51,657まで急伸、その後$49,400に戻したビットコイン — 今日の3つの数字。",
  "b1_h": "1. 価格：約$48,200 → $51,657 → 約$49,400",
  "b1_note": "12/31の朝 約$48,200から、夜間にウェイストーン妥協案のニュースで$51,657（OKX $51,726）まで急伸し、その後$50,000を手放して$49,400に戻しました。",
  "lad_high_e": "↑ 天井（夜間の高値）",
  "lad_high_v": "$51,657",
  "lad_now_e": "● 今（07:20 KST）",
  "lad_now_v": "約$49,400",
  "lad_low_e": "↓ 底（12/31の朝・ニュース前）",
  "lad_low_v": "約$48,200",
  "b1_aria": "天井 51,657ドル · 今 約49,400ドル · 底 約48,200ドル",
  "b1_key": "ポイント：一晩中 実現価格（約$49.4k）の上で耐えましたが再び下回りました（クリスマス以降3度目）。$50,160〜50,200の上なら上のショートが巻き戻り、次の関門は$51,540〜51,660。$48,700の下なら24時間安値が次の支持です。",
  "b2_h": "2. 需給：清算マップの73%が上のショート — 最大$51,540",
  "b2_note": "夜間にショート$331Mが強制清算（ロング$137M）。今は直近の清算の73%（$520M）が上のショートに積まれています。もう一段上がれば再びショートの買い戻しが出やすい水準です。",
  "m_have": "上のショート $520M (73%)",
  "m_gap": "下のロング $191M (27%)",
  "m_have_w": "73%",
  "m_gap_w": "27%",
  "m_aria": "清算マップ：上のショート520Mドル(73%)、下のロング191Mドル(27%) — 最大のショート群は51,540ドル",
  "cap_left": "↑ ショート清算（上・最大$51,540）",
  "cap_right": "↓ ロング清算（下・$191M）",
  "b3_h": "3. 資金：ETFは12/30 +$53.2M — 2026年は−$73.4億で初の純流出",
  "b3_note": "12/30の米現物ETFは+$53.2Mと1日で流入に戻り（FBTC +$56.7M・IBIT −$8.7M、12/23〜30の5営業日+$489.8M）、2026年通年は−$73.4億で初の年間純流出です。",
  "d_plus_e": "12/30 現物ETF（前日 −$12.7M）",
  "d_plus_v": "+$53.2M",
  "d_minus_e": "2026年ETF累計（初の純流出年）",
  "d_minus_v": "−$73.4億",
  "d_aria": "12月30日の現物ETF +53.2Mドル · 2026年累計 −73.4億ドル",
  "b4_h": "だから今は、こう見ればいい",
  "c1_t": "上：$49,740〜50,160 → $50,200 → $51,540〜51,660",
  "c1_d": "$50,200の上に出ると上のショートが危険になり、最大$51.5kまで買い戻しが出ることがあります。$51,540〜51,660は強い抵抗です。",
  "c2_t": "下：$48,700〜48,960 → $48,170〜48,450",
  "c2_d": "$48,700の下なら24時間安値が次の支持。実現価格（約$49.4k）を回復できないと弱さが続きます。",
  "c3_t": "次の予定：1/1 米休場 → 1/4 ETF再開 → 1/8 雇用 → 1/13 CPI → 1/27 FOMC",
  "c3_d": "今日の元日は米国休場でETFデータも休み。2027年の見通しはクリプトクアントの74〜99Kから最大150Kまで分かれています。",
  "foot": "やさしい図解 · 投資助言ではありません · 2027-01-01 07:20 KST基準"
 },
 "figcap": "図1. 元日のチェック — 夜間に<strong>$51,657</strong>、<strong>07:16 KST 約$49,434</strong>、出発点<strong>約$48,200</strong> · 清算マップは上のショート<strong>$520M(73%)</strong> vs 下のロング<strong>$191M</strong> · ETF 12/30 <strong>+$53.2M</strong>·2026年<strong>−$73.4億</strong>。数値は2027-01-01 07:20 KST基準です。",
 "sum_k": "3秒まとめ",
 "sum1_b": "12/31の朝 約$48,200 → 夜間に$51,657（数週間ぶり高値）→ 今 約$49,400。ウェイストーン妥協案でショート$331M清算。",
 "sum1_s": "$50,000を手放したが前日比+1.2%。$50,200の上ならショート巻き戻り、$48,700の下なら24時間安値が次の支持。",
 "sum2_b": "清算マップは73%が上のショート（$520M）— 最大$51,540。下のロングは$191Mだけ。",
 "sum2_s": "ファンディング+0.0065%で落ち着き、未決済建玉 約$23.2B。ETF 12/30 +$53.2M、12/23〜30 +$489.8M、2026年 −$73.4億。",
 "sum3_b": "実現価格（約$49.4k）の下に逆戻り — クリスマス以降3度目の失敗。10年債5.16%、原油・イラン、恐怖貪欲19。",
 "sum3_s": "2026年は−41.7%（$51,003）で終了。1/1 米休場、1/8 雇用・1/13 CPI・1/27 FOMC。",
 "gloss_title": "難しい用語を一行でやさしく",
 "gloss": [
  [
   "耐量子（ポスト量子）",
   "量子コンピュータが解きにくい新しい暗号署名でビットコインを守る技術。ウェイストーンは新アドレスで既存の署名も使える妥協案です"
  ],
  [
   "楕円曲線暗号（secp256k1）",
   "ビットコイン署名に使う256ビットの曲線暗号。米当局はより大きな曲線（P-384・P-521）へ早く移るよう勧告しました"
  ],
  [
   "SHRINCS",
   "量子コンピュータに強いハッシュベースの署名方式。取引サイズが大きくなるなど課題が残ります"
  ],
  [
   "BIP（ビットコイン改善提案）",
   "ビットコインのルールを変える公式の提案書。草案段階で、検討・テスト・有効化まで時間がかかります"
  ],
  [
   "現物ETF",
   "証券口座で買えるビットコイン商品。純流入＝お金が入る、純流出＝お金が出ていく"
  ],
  [
   "実現価格",
   "全ビットコインの平均取得価格。今の価格がこの上なら多くが利益、下なら損失（今日は約$49.4k）"
  ],
  [
   "ショートスクイーズ（強制清算）",
   "借りて売った人（ショート）が価格上昇で強制的に買い戻す現象。今夜$331Mのショートが清算されました"
  ],
  [
   "清算マップ",
   "レバレッジをかけた人が強制売買される価格帯の地図。価格がこの水準に引き寄せられます"
  ],
  [
   "ファンディングレート",
   "先物でロングとショートが払い合う手数料。プラスならロング（上がると見る側）が払います"
  ],
  [
   "恐怖貪欲指数（19）",
   "0〜100の市場心理温度。19は「極度の恐怖」（昨日10から上昇）"
  ],
  [
   "MVRV（1.01）",
   "時価総額 ÷ オンチェーン平均取得価格。1を上回れば市場全体が利益圏。MVRV Z-Score（−0.93）はそれを過去の変動幅で割った値で、0未満は過去平均より割安という意味です"
  ],
  [
   "SOPR（0.989）",
   "買った値段より高く売れたかを見る指標。1未満は損切りが優勢ですが1に近づいています"
  ],
  [
   "現物CVD",
   "取引所での買いと売りの累積差。プラスなら現物の買いが優勢だったという意味です"
  ],
  [
   "長期・短期保有者の平均取得価格",
   "長期保有者$46,252（利益に回復）vs 短期保有者$56,653（損失）。$55〜57k付近の戻り売り圧力が残ります"
  ]
 ],
 "views_h": "人物・機関の見方 5",
 "views_p": "2026-12-31〜2027-01-01のX公開投稿の要点 — 各カードの<strong>Xの原文を見る</strong>から直接確認できます。",
 "views_badge": "n=5 サンプル",
 "plain": "やさしく言うと",
 "src": "Xの原文を見る ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "楽観 · 耐量子の安全余裕",
   "date": "2027-01-01",
   "handle": "@Scaramucci",
   "role": "",
   "summary": "政府のセキュリティ勧告は見出しだけなら怖いものですが、ブロックストリーム（Blockstream）CEOのアダム・バック氏の解釈は逆です。「数学が変わっても適応する時間を稼ぐため、必要だと思う以上の安全余裕を取って設計する」というもの。より大きな曲線（P-521）に耐量子の保険（SHRINCS）を載せた新アドレス型なら「今日しまっておくビットコインは10年以上安全」であり、「生き残りに慌てるプロジェクトではなく、今後50年を設計するエンジニアたち」だと評価しました。同じ日に公開された『All Things Markets』2026年最後の回で、アダム・バック氏はさらに買う理由、AIと量子コンピュータの実質的な脅威、2027年の見通しを語っています。",
   "plain": "量子コンピュータへの恐怖が高まる中、ビットコインの中核開発者が「大きな安全余裕で前もって備えている」と説明し、長期保有者に楽観の根拠を示しました。"
  },
  {
   "cls": "opt",
   "tag": "楽観 · 株式に対する相対的な強さ",
   "date": "2026-12-31",
   "handle": "@glassnode",
   "role": "",
   "summary": "グラスノードです。「ビットコインの相対的な強さが戻った。今四半期のほとんどビットコインは株式に後れを取っていたが、直近2日はS&amp;P 500が下がる間にビットコインが上がった。2日は長くないが、レンジの上端でこうした強さは強気派が見たい姿だ」と短くコメントしました。",
   "plain": "株式が下がる日にビットコインが耐えて上がったという意味です。2日だけでは断定できませんが、底値圏で出る嬉しいシグナルという評価です。"
  },
  {
   "cls": "neu",
   "tag": "中立 · $50Kの抵抗とマクロ",
   "date": "2027-01-01",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "クリプトクアント系の@CryptoOnchainは「パニック売りは落ち着いたが、10年債利回りの上昇とFRBの引き締め懸念がリスク資産を押さえ、ビットコインは$50Kの抵抗を突破できていない。最近減った取引所残高が再び増えるなか、市場心理はマクロの変化を前に慎重だ」と伝えました。12/31のデイリーブリーフも「NEUTRAL（中立）」で、ファンディング+0.0059%（7日平均+0.0058%）、24時間清算はショート$35.0M対ロング$8.5M、コインベースプレミアム−0.1019（7日平均−0.0862）でした。ヘッドラインCPI 3.68%（直前3.91%）も重荷として挙げています。",
   "plain": "「悪いニュースは落ち着いたが、良くなった証拠はまだ足りない」という中立的な診断です。"
  },
  {
   "cls": "neu",
   "tag": "中立 · クリプトクアント2027年見通し",
   "date": "2026-12-31",
   "handle": "@mayomi15319",
   "role": "",
   "summary": "クリプトクアントが12/30に出した2027年のビットコイン高値見通しをまとめた投稿です。保守的74K・基本84K・楽観的99K。現在のオンチェーンは実現価格$49.4K、MVRV Z-Score（過去平均と比べてどれだけ割安か）−0.93で、2018年・2022年の弱気相場の底と似た割安圏だとしています。ただ過去の実現価格を下回る期間は平均253日だったのに対し今はまだ25日で、実現価格を初めて割った後の3か月リターンは平均−22%、12か月後は+31%だったと付け加えました。「割安圏に入ったことと、すぐ上昇相場が始まることは別であり、来年はFRBの追加引き締めという変数も残る」として、底固めの時間が必要だとの見方です。",
   "plain": "「歴史的に割安なのは確かだが、過去の底固めは平均253日（約8か月）かかり今は25日目」という長期目線の中立意見です。"
  },
  {
   "cls": "def",
   "tag": "防御 · 機関指数",
   "date": "2027-01-01",
   "handle": "@xwincapital",
   "role": "",
   "summary": "XWIN CAPITAL INDEX（2027-01-01）は39/100で前日36より3ポイント上がりましたが、依然「弱い下落」（20〜39）の圏内です。「大口保有者の蓄積と現物需要の回復が始まった。ショートカバーを伴う反発から持続的な上昇トレンドに移行できるかが焦点」としています。市場要約：ビットコインは日中$51,000を突破、12/30現物ETF +$53.2M（FBTC +$56.7M・IBIT −$8.7M）、24時間清算 約$424.8Mのうち82.4%がショート、MVRV 1.01・実現価格$49,286、調整SOPR 0.969（12/29）→0.989（12/30）、7日現物CVD +$609.3M、米10年債5.15%・ドル指数107.10、恐怖貪欲19、DVOL 59.0、ドミナンス53.0%。Santiment集計で10〜10,000BTC保有アドレスは12/17以降80,000BTC以上増え、ストラテジーは12/21〜27に追加購入せず$242.6Mを優先株STRCの買い戻しに使いました（保有855,000BTC）。",
   "plain": "39点はまだ「弱い下落」ですが、レバレッジが整理され大口が静かに買い始める「改善する下落」という意味です。"
  }
 ],
 "cross_h": "短期の見方はノイズ、判断は長期指標と一緒に",
 "cross_lead": "今日のXの見方は<strong>楽観40% · 中立40% · 防御20%</strong>で、楽観と中立が同率です。BT Cycleの長期指標3種で今の位置をクロスチェックしてください。",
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
   "2026-12-31〜2027-01-01にX（ツイッター）で公開された市場方向に関する投稿5件を標本に、楽観2件（40%）、中立・様子見2件（40%）、慎重・防御1件（20%）に分類しました。標本は5件（n=5）のみで統計的な代表性はなく、市場の雰囲気を読む参考指標です。"
  ],
  [
   "今日ビットコインはなぜ上下したのですか？",
   "12/31の朝 約$48,200だったビットコインは、開発者マット・コラロが耐量子アップグレード「ウェイストーン」の妥協案（新アドレスで既存署名を単独使用可能）を発表しBIP草案3件が1か月早く公開されたことで、夜間に$51,657（OKX日中$51,726）まで急伸しました。24時間でビットコインのショート$331Mが清算され（ロング$137M、暗号資産全体$818M）、12/30の米現物ETFは+$53.2Mの純流入、恐怖貪欲指数は10から19へ上昇しました。一方、米10年債5.15〜5.16%、原油高（WTI $80.6）・イラン緊張・米株安で上昇分の大半を返し$50,000を手放し、実現価格（約$49.4k）の下に3度目の逆戻りとなりました。現在は約$49,400（+1.2%）。抵抗は$49,740〜50,160と$51,540〜51,660、支持は$48,700〜48,960と$48,170〜48,450です。"
  ],
  [
   "市場パルスだけを見て売買を判断してもいいですか？",
   "いいえ。市場パルスは短期的な見方とニュース材料を整理した参考資料です。実際の判断はBT Cycleの長期指標である底値類似度（bottom.html）、過熱スコア（peak.html）、半減期の位置（halving.html）と合わせてクロスチェックしてください。このページは投資助言ではありません。"
  ],
  [
   "引用した数値や発言の原文はどこで確認できますか？",
   "各視点カードの「Xの原文を見る」ボタンから該当投稿へ直接移動できます。数値は2027-01-01 07:20 KST時点で公開された投稿に示された値で、その後変わる場合があります。"
  ]
 ],
 "faq3_html": "いいえ。市場パルスは短期の見方とニュース材料をまとめた参考資料です。実際の判断はBT Cycleの長期指標である<a href=\"/ja/bottom.html\">底値類似度</a>、<a href=\"/ja/peak.html\">過熱スコア</a>、<a href=\"/ja/halving.html\">半減期ポジション</a>と一緒にクロスチェックしてください。このページは投資助言ではありません。",
 "disc_title": "投資上の注意 · 出典表示",
 "disc": "このページは2026-12-31〜2027-01-01にX（ツイッター）で公開された投稿5件を要約した情報提供資料であり、投資助言や売買の勧誘ではありません。標本n=5に統計的な代表性はありません。各カードの<strong>Xの原文を見る</strong>リンクから原文と文脈を直接確認してください。引用した数値は元投稿に表示された値が基準で、以降変わる場合があります。暗号資産は元本全額を失う可能性がある高リスク資産です。<a href=\"/ja/about.html#disclaimer\">全文の免責事項</a>",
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
 "foot_bottom_l": "市場パルスの出典：2026-12-31〜2027-01-01のX公開投稿5件（各カードの原文リンク）· 標本 n=5",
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
 "desc": "Por qué subió o bajó Bitcoin hoy y cómo está el ánimo de los inversores — cada mañana en una imagen y 3 líneas, explicado fácil. Optimista 40% · Neutral 40% · Defensivo 20%.",
 "keywords": "pulso del mercado bitcoin, sentimiento bitcoin, por qué se movió bitcoin hoy, miradas X twitter, temperatura del mercado bitcoin, resistencia cuántica, Waystone, short squeeze, mapa de liquidaciones, ETF al contado, índice miedo y codicia, MVRV, SOPR",
 "author": "Chiyong Kim | Operador de BT Cycle",
 "tw_title": "Pulso del mercado de Bitcoin: ¿por qué se movió hoy? | BT Cycle",
 "tw_desc": "Motivos de la subida y bajada de Bitcoin y el sentimiento de los inversores, explicados sin tecnicismos en una imagen y 3 líneas.",
 "art_headline": "Por qué se movió Bitcoin hoy — pulso del mercado con 5 miradas de X (2027-01-01)",
 "art_desc": "Una foto del sentimiento que divide 5 publicaciones públicas de X (Twitter) del 31 dic 2026 al 1 ene 2027 en optimistas, neutrales y defensivas, con la temperatura del mercado, las razones del movimiento y los puntos de flujo.",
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
 "eyebrow": "Bitcoin Market Pulse · 2027-01-01",
 "h1": "Bitcoin hoy: <span class=\"hl\">¿por qué</span> se movió?",
 "lead": "Reunimos 5 miradas públicas del mercado publicadas en X (Twitter) del 31 dic 2026 al 1 ene 2027 y las dividimos en <strong>optimistas, neutrales y defensivas</strong>. La muestra es pequeña (n=5), tómelo solo como referencia del ánimo. Los términos nuevos están explicados en una línea en la <a class=\"pulse-term\" href=\"#easy-picture\">guía visual fácil</a> de abajo.",
 "stamp1": "A 2027-01-01 07:20 KST",
 "stamp2": "Publicaciones públicas en X, muestra n=5",
 "stamp3": "No es asesoramiento de inversión",
 "gauge_k": "Temperatura del mercado de hoy",
 "gauge_verdict": "<span class=\"hl\">Optimista · Neutral 40% cada uno</span> — $51,657 de madrugada, $331 M en cortos liquidados, ahora $49,400",
 "gauge_n": "Muestra n=5 · 31 dic 2026–1 ene 2027",
 "gauge_aria": "Termómetro de miradas: optimista 2 publicaciones 40%, neutral 2 publicaciones 40%, defensivo 1 publicación 20% — optimista y neutral empatan al 40%",
 "gauge_read": "Desde unos <strong>$48,200</strong> en la mañana del 31 de diciembre, Bitcoin saltó de madrugada hasta un máximo de varias semanas de <strong>$51,657</strong> (OKX intradía $51,726) tras anunciar el desarrollador Matt Corallo un acuerdo sobre la mejora poscuántica Waystone y publicarse tres borradores de BIP — los cortos fueron obligados a recomprar (24 h: <strong>$331 M</strong> de cortos de BTC liquidados frente a $137 M de largos; $818 M en todo el cripto). Después devolvió casi todo al subir el bono a 10 años de EE. UU. a <strong>5,15–5,16%</strong>, con el petróleo al alza por Irán y las bolsas en baja: perdió <strong>$50,000</strong> y a las <strong>07:16 KST cotiza en unos $49,434 (+1,2%)</strong>. Optimista (40%) se apoya en la lectura de @Scaramucci de que <strong>la migración poscuántica se construye con un gran margen de seguridad para los próximos 50 años</strong> y en la nota de @glassnode de que <strong>Bitcoin subió mientras caía el S&amp;P 500</strong>; Neutral (40%) en @CryptoOnchain (<strong>$50K frena el precio, las reservas de los exchanges se recuperan y el macro sigue cauto</strong>) y en el resumen de @mayomi15319 de <strong>la previsión de CryptoQuant para 2027 de 74–99K: barato, pero la fase de suelo acaba de empezar</strong>; Defensivo (20%) en el <strong>índice XWIN en 39/100 (caída leve, mejorando)</strong>.",
 "l_opt": "Optimista",
 "l_neu": "Neutral",
 "l_def": "Defensivo",
 "l_opt_n": "2 publicaciones",
 "l_neu_n": "2 publicaciones",
 "l_def_n": "1 publicación",
 "why_h": "Por qué subió y bajó hoy",
 "why_p": "Lo que lo subió · lo que lo devolvió · el flujo — en tres tarjetas.",
 "up_badge": "↑ Por qué subió",
 "up_k": "Acuerdo Waystone · $331 M en cortos liquidados · ETF 30 dic +$53,2 M",
 "up_num": "$51,657",
 "up_p": "Desde unos <strong>$48,200</strong> en la mañana del 31 de diciembre, Bitcoin subió alrededor de un <strong>+7%</strong> de madrugada hasta <strong>$51,657</strong> (máximo de varias semanas; OKX intradía $51,726). El detonante fue el desarrollador de Bitcoin Matt Corallo al anunciar un acuerdo sobre la mejora <a class=\"pulse-term\" href=\"#pulseGlossary\">poscuántica</a> ‘Waystone’: las carteras del nuevo tipo de dirección pueden usar solo la firma actual de Bitcoin (secp256k1), lo que reduce la mayor diferencia con la propuesta rival ‘Hashstone’. Tres borradores de <a class=\"pulse-term\" href=\"#pulseGlossary\">BIP</a> (Waystone, Wayscript y firmas Schnorr para secp521r1) se publicaron un mes antes de lo previsto. Sigue siendo solo un borrador sin fecha de activación, pero a los operadores les encantó. Los cortos se vieron forzados a recomprar: <strong>$331 M</strong> de cortos de BTC se liquidaron en 24 horas frente a <strong>$137 M</strong> de largos, y <strong>$818 M</strong> en todo el cripto (CoinGlass cuenta $425 M de liquidaciones de BTC, 82,4% cortos, unos $350 M). Los <a class=\"pulse-term\" href=\"#pulseGlossary\">ETF al contado</a> de EE. UU. recibieron <strong>+$53,2 M</strong> el 30 de diciembre, de vuelta a entradas tras −$12,7 M el día anterior (FBTC +$56,7 M, IBIT −$8,7 M; cinco sesiones 23–30 dic <strong>+$489,8 M</strong>). El índice <a class=\"pulse-term\" href=\"#pulseGlossary\">Miedo y Codicia</a> subió de 10 a <strong>19</strong> — sigue siendo miedo extremo, pero lejos del peor punto. <a class=\"pulse-term\" href=\"#pulseGlossary\">MVRV</a> recuperó 1,0 en 1,01 (precio realizado $49.286), el <a class=\"pulse-term\" href=\"#pulseGlossary\">CVD al contado</a> a 7 días giró a <strong>+$609,3 M</strong> y las direcciones con 10–10.000 BTC sumaron más de <strong>80.000 BTC</strong> desde el 17 de diciembre (Santiment).",
 "down_badge": "↓ Por qué se devolvió",
 "down_k": "Bono a 10 años 5,16% · petróleo e Irán · tercer fallo sobre el precio realizado · ETF 2026 −$7,3 mil M",
 "down_num": "$49,400",
 "down_p": "La subida no duró. Con el ánimo de fin de año, las bolsas de EE. UU. cerraron su cuarta jornada en baja (S&amp;P 500 <strong>−0,9%</strong>; +6,1% en 2026) y el bono a 10 años subió a <strong>5,15–5,16%</strong> (+9 pb). El nuevo arancel del 15% al cobre refinado desde 2027 y los informes de posibles ataques de EE. UU. a Irán empujaron el petróleo (WTI <strong>$80,6</strong>). Bitcoin perdió <strong>$50,000</strong>, cayó a unos <strong>$49,200</strong> hacia las 05:36 KST y a las <strong>07:16 KST está en $49,434 (+1,2%)</strong> — por encima de ayer, pero sin la mayor parte de la subida nocturna. Tras aguantar toda la noche sobre su <a class=\"pulse-term\" href=\"#pulseGlossary\">precio realizado</a> (unos $49,4k), volvió a caer por debajo — el <strong>tercer fallo desde Navidad</strong>. El mismo día cinco agencias de EE. UU. (NSA, NIST, CISA, ODNI, ONCD) pidieron migrar más rápido fuera de la <a class=\"pulse-term\" href=\"#pulseGlossary\">criptografía de curva elíptica</a> tras hallazgos matemáticos de laboratorios de IA (el secp256k1 de 256 bits de Bitcoin entra en esa clase; NIST deprecia de inmediato las curvas de menos de 384 bits). La señal de más subidas de las <a class=\"pulse-term\" href=\"#pulseGlossary\">actas del FOMC</a> de diciembre sigue vigente. Bitcoin cerró 2026 en <strong>$51,003</strong>, <strong>−41,7%</strong> en el año, y los ETF al contado de EE. UU. vieron unos <strong>−$7,3–8 mil M</strong>, su primera salida neta anual desde el lanzamiento. Mike McGlone (Bloomberg Intelligence) planteó un escenario bajista de $10.000. Resistencia <strong>$49.740–50.160</strong> y luego <strong>$51.540–51.660</strong>; soporte <strong>$48.700–48.960</strong> y luego <strong>$48.170–48.450</strong>.",
 "flow_badge": "⇄ Punto de flujo",
 "flow_k": "El 73% de las liquidaciones cercanas son cortos arriba ($520 M) · mayor grupo $51.540 · financiación levemente positiva",
 "flow_num": "$520M",
 "flow_p": "El <a class=\"pulse-term\" href=\"#pulseGlossary\">mapa de liquidaciones</a> dio la vuelta por completo. A las 05:36 KST, el <strong>73%</strong> de las liquidaciones cercanas está en cortos por encima del precio (<strong>$520 M</strong>) frente a <strong>$191 M</strong> de largos por debajo, con el mayor grupo de cortos en <strong>$51.540</strong>. De vuelta por encima de <strong>$50.200</strong>, los cortos quedan en peligro hasta unos <strong>$51.500</strong>; por debajo de <strong>$48.700</strong> sigue el mínimo de 24 horas. Otra vez empujaron los futuros: el <a class=\"pulse-term\" href=\"#pulseGlossary\">interés abierto</a> subió a unos <strong>$23,2 mil M</strong> (XWIN; volumen 24h $64,18 mil M, contado solo 11%) y la <a class=\"pulse-term\" href=\"#pulseGlossary\">tasa de financiación</a> está en <strong>+0,0065%</strong>, levemente positiva pero tranquila (CryptoQuant diario +0,0059%). La venta al contado aflojó, pero los compradores de contado no lideraron. Aun así, en 7 días el CVD al contado es <strong>+$609,3 M</strong> y el de futuros +$2,15 mil M — ambos positivos tras 30 días de venta neta. ETFs: 30 dic <strong>+$53,2 M</strong>, cinco sesiones 23–30 dic <strong>+$489,8 M</strong>. <a class=\"pulse-term\" href=\"#pulseGlossary\">SOPR</a> mejoró de 0,969 (29 dic) a <strong>0,989</strong> (30 dic); el coste medio de los tenedores de largo plazo es <strong>$46.252</strong> (de vuelta en ganancias) frente a <strong>$56.653</strong> de los <a class=\"pulse-term\" href=\"#pulseGlossary\">tenedores a corto plazo</a>, con ventas en rebotes cerca de $55–57k. Strategy no compró del 21 al 27 de diciembre y destinó $242,6 M a recompras de la preferente STRC (tiene 855.000 BTC). Hoy (1 ene) las bolsas de EE. UU. están cerradas; luego vuelven los flujos de ETF, y el 8 ene empleo, 13 ene IPC y 27 ene FOMC son las próximas citas.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "La guía fácil en imágenes de hoy",
 "easy_p": "Deje los números difíciles por un momento y mire primero <strong>una imagen + palabras sencillas</strong>.",
 "easy_badge": "Imagen a 2027-01-01 07:20 KST",
 "infog": {
  "kicker": "Bitcoin en palabras simples",
  "title": "Año Nuevo — $51,657 de madrugada, de vuelta a $49,400: tres números para hoy",
  "sub": "Bitcoin subió a $51,657 cuando el acuerdo poscuántico barrió a los cortos y luego cayó a $49,400 — hoy en tres números simples.",
  "b1_h": "1. Precio: unos $48,200 → $51,657 → unos $49,400",
  "b1_note": "Desde unos $48,200 en la mañana del 31 de diciembre subió de madrugada a $51,657 (OKX $51,726) con la noticia de Waystone, y luego perdió $50,000 y cayó a $49,400.",
  "lad_high_e": "↑ Techo (máximo de la madrugada)",
  "lad_high_v": "$51,657",
  "lad_now_e": "● Ahora (07:20 KST)",
  "lad_now_v": "unos $49,400",
  "lad_low_e": "↓ Suelo (31 dic por la mañana · antes de la noticia)",
  "lad_low_v": "unos $48,200",
  "b1_aria": "Techo 51.657 dólares · ahora unos 49.400 dólares · suelo unos 48.200 dólares",
  "b1_key": "Clave: aguantó toda la noche sobre el precio realizado (~$49,4k) pero volvió a caer debajo — tercer fallo desde Navidad. Sobre $50.160–50.200 los cortos se ven forzados, con $51.540–51.660 como siguiente puerta; bajo $48.700 viene el mínimo de 24 horas.",
  "b2_h": "2. Flujo: el 73% del mapa de liquidaciones son cortos arriba — mayor grupo $51.540",
  "b2_note": "De madrugada se liquidaron $331 M en cortos (frente a $137 M de largos) y ahora el 73% de las liquidaciones cercanas ($520 M) está en cortos por encima del precio. Otra subida podría forzar otro short squeeze.",
  "m_have": "Cortos arriba $520 M (73%)",
  "m_gap": "Largos abajo $191 M (27%)",
  "m_have_w": "73%",
  "m_gap_w": "27%",
  "m_aria": "Mapa de liquidaciones: cortos arriba 520 M dólares (73%), largos abajo 191 M dólares (27%) — mayor grupo de cortos en 51.540 dólares",
  "cap_left": "↑ Liquidación de cortos (arriba · mayor $51.540)",
  "cap_right": "↓ Liquidación de largos (abajo · $191 M)",
  "b3_h": "3. Dinero: ETFs +$53,2 M el 30 dic — pero −$7,34 mil M en 2026, primer año de salida neta",
  "b3_note": "Los ETF al contado de EE. UU. recibieron +$53,2 M el 30 de diciembre (FBTC +$56,7 M, IBIT −$8,7 M; cinco sesiones 23–30 dic +$489,8 M), mientras 2026 en total dejó −$7,34 mil M — la primera salida neta anual.",
  "d_plus_e": "ETF al contado 30 dic (29 dic −$12,7 M)",
  "d_plus_v": "+$53,2 M",
  "d_minus_e": "ETF 2026 total (primer año de salida)",
  "d_minus_v": "−$7,34 mil M",
  "d_aria": "ETF al contado el 30 de diciembre +53,2 M dólares · 2026 acumulado −7,34 mil M dólares",
  "b4_h": "Así se lee ahora",
  "c1_t": "Arriba: $49.740–50.160 → $50.200 → $51.540–51.660",
  "c1_d": "Sobre $50.200 los cortos están en riesgo, con recompras forzadas hasta unos $51,5k. $51.540–51.660 es una resistencia fuerte.",
  "c2_t": "Abajo: $48.700–48.960 → $48.170–48.450",
  "c2_d": "Bajo $48.700 el mínimo de 24 horas es el siguiente soporte. No recuperar el precio realizado (~$49,4k) mantiene la debilidad.",
  "c3_t": "Próximo: 1 ene EE. UU. cerrado → 4 ene flujos ETF → 8 ene empleo → 13 ene IPC → 27 ene FOMC",
  "c3_d": "Hoy es Año Nuevo y EE. UU. está cerrado, así que los datos de ETF descansan. Las previsiones para 2027 van de 74–99K de CryptoQuant hasta $150K.",
  "foot": "Guía visual · No es asesoramiento de inversión · A 2027-01-01 07:20 KST"
 },
 "figcap": "Figura 1. Revisión de Año Nuevo — <strong>$51,657</strong> de madrugada y <strong>unos $49,434 a las 07:16 KST</strong>, punto de partida <strong>unos $48,200</strong> · mapa de liquidaciones cortos arriba <strong>$520 M (73%)</strong> vs largos abajo <strong>$191 M</strong> · ETFs 30 dic <strong>+$53,2 M</strong> · 2026 <strong>−$7,34 mil M</strong>. Cifras a 2027-01-01 07:20 KST.",
 "sum_k": "Resumen en 3 segundos",
 "sum1_b": "De unos $48,200 el 31 dic por la mañana → $51,657 de madrugada (máximo de semanas) → unos $49,400 ahora. El acuerdo Waystone liquidó $331 M en cortos.",
 "sum1_s": "Perdió $50,000 pero sigue +1,2%. Sobre $50,200 se fuerzan los cortos; bajo $48,700 el mínimo de 24 horas es el siguiente soporte.",
 "sum2_b": "El 73% del mapa de liquidaciones son ahora cortos arriba ($520 M) — mayor grupo $51.540. Solo $191 M de largos abajo.",
 "sum2_s": "Financiación +0,0065% y tranquila, interés abierto unos $23,2 mil M. ETFs 30 dic +$53,2 M, 23–30 dic +$489,8 M, 2026 −$7,34 mil M.",
 "sum3_b": "De vuelta bajo el precio realizado (~$49,4k) — tercer fallo desde Navidad. Bono a 10 años 5,16%, petróleo e Irán, Miedo y Codicia 19.",
 "sum3_s": "2026 cerró −41,7% en $51,003. 1 ene EE. UU. cerrado; 8 ene empleo, 13 ene IPC, 27 ene FOMC.",
 "gloss_title": "Términos difíciles, en una línea fácil",
 "gloss": [
  [
   "Resistencia cuántica (poscuántica)",
   "Firmas nuevas que las computadoras cuánticas no pueden romper fácilmente. El acuerdo de Waystone deja que las direcciones nuevas usen también la firma actual"
  ],
  [
   "Criptografía de curva elíptica (secp256k1)",
   "La curva de 256 bits que usan las firmas de Bitcoin. Las agencias de EE. UU. piden pasar rápido a curvas mayores como P-384 y P-521"
  ],
  [
   "SHRINCS",
   "Un esquema de firma basado en hash resistente a computadoras cuánticas. Quedan retos como transacciones más grandes"
  ],
  [
   "BIP (propuesta de mejora de Bitcoin)",
   "Una propuesta formal para cambiar las reglas de Bitcoin. Los borradores aún necesitan revisión, pruebas y activación"
  ],
  [
   "ETF al contado",
   "Un producto de Bitcoin que se compra en la cuenta de valores. Entrada neta = entra dinero, salida neta = sale dinero"
  ],
  [
   "Precio realizado",
   "El precio medio de compra de todo el Bitcoin. Por encima la mayoría gana, por debajo pierde (hoy unos $49,4k)"
  ],
  [
   "Tenedor a corto plazo (STH)",
   "Quienes compraron hace poco. Su coste medio es $56.653 — sus pérdidas hacen probables ventas en cada rebote"
  ],
  [
   "Mapa de liquidaciones",
   "Un mapa de precios donde los operadores apalancados son obligados a vender o recomprar. El precio es atraído hacia esas zonas"
  ],
  [
   "Tasa de financiación",
   "La comisión que largos y cortos se pagan en futuros. Si es positiva, pagan los largos (los alcistas)"
  ],
  [
   "Miedo y Codicia (19)",
   "Un termómetro 0–100 del ánimo del mercado. 19 es ‘miedo extremo’ (ayer 10)"
  ],
  [
   "MVRV (1,01)",
   "Valor de mercado ÷ coste medio on-chain. Por encima de 1 el mercado gana. El MVRV Z-Score (−0,93) lo divide por su rango histórico: bajo 0 significa más barato que la media histórica"
  ],
  [
   "SOPR (0,989)",
   "Si las monedas se vendieron más caras de lo que costaron. Bajo 1 se vende más con pérdida, pero se acerca a 1"
  ],
  [
   "CVD al contado",
   "La diferencia acumulada entre compras y ventas al contado. Positivo significa que compraron más"
  ],
  [
   "Coste medio de largo/corto plazo",
   "Largo plazo $46.252 (de vuelta en ganancias) vs corto plazo $56.653 (en pérdidas). Queda presión de venta cerca de $55–57k"
  ]
 ],
 "views_h": "5 miradas de personas e instituciones",
 "views_p": "Puntos clave de publicaciones públicas en X del 31 dic 2026–1 ene 2027 — abra <strong>Ver original en X</strong> en cada tarjeta para comprobarlo directamente.",
 "views_badge": "Muestra n=5",
 "plain": "En palabras simples",
 "src": "Ver original en X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimista · Margen de seguridad cuántico",
   "date": "2027-01-01",
   "handle": "@Scaramucci",
   "role": "",
   "summary": "Un aviso de seguridad del gobierno asusta en el titular, pero la lectura del CEO de Blockstream, Adam Back, es la contraria: ‘construir con mucho más margen de seguridad del que uno cree necesario para tener tiempo de adaptarse si la matemática cambia’. Con una curva mayor (P-521) más un respaldo resistente a cuántica (SHRINCS) en el nuevo tipo de dirección, ‘el Bitcoin que guardas hoy debería seguir seguro una década o más’ — ‘no un proyecto que corre a sobrevivir, sino ingenieros que planean para los próximos 50 años’. En el último episodio de 2026 de All Things Markets, publicado el mismo día, Adam Back habló de por qué compra más, la amenaza real de la IA y la computación cuántica, y su visión de Bitcoin para 2027.",
   "plain": "Con el miedo cuántico alto, un desarrollador central de Bitcoin explicó que la red ya se prepara con un amplio margen de seguridad, dando a los tenedores de largo plazo un motivo de optimismo."
  },
  {
   "cls": "opt",
   "tag": "Optimista · Fortaleza relativa frente a bolsas",
   "date": "2026-12-31",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnode: ‘La fortaleza relativa de Bitcoin ha vuelto. Bitcoin quedó atrás de las bolsas casi todo este trimestre. En los últimos dos días subió mientras el S&amp;P 500 caía. Dos sesiones no son mucho, pero una fortaleza así en la parte alta del rango es lo que los alcistas quieren ver.’",
   "plain": "Bitcoin aguantó y subió en días en que las bolsas cayeron. Dos días es poco, pero es una señal bienvenida desde la parte baja del rango."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Resistencia de $50K y macro",
   "date": "2027-01-01",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "La cuenta vinculada a CryptoQuant @CryptoOnchain: ‘Aunque la venta de pánico se calma, BTC lucha por romper la resistencia de $50K porque los rendimientos a 10 años al alza y el temor a la Fed pesan sobre los activos de riesgo. Con las reservas de los exchanges recuperándose de sus recientes caídas, el ánimo sigue cauto ante posibles cambios macro.’ Su informe diario del 31 dic también fue ‘NEUTRAL’: financiación +0,0059% (media 7 días +0,0058%), liquidaciones 24h cortos $35,0 M vs largos $8,5 M, prima de Coinbase −0,1019 (media 7 días −0,0862). Señaló el IPC general en 3,68% (antes 3,91%) como riesgo.",
   "plain": "Un diagnóstico neutral: las malas noticias se calmaron, pero aún faltan pruebas de mejora."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Previsión 2027 de CryptoQuant",
   "date": "2026-12-31",
   "handle": "@mayomi15319",
   "role": "",
   "summary": "Un resumen de la previsión de máximo de Bitcoin para 2027 que CryptoQuant publicó el 30 de diciembre: conservador 74K, base 84K, optimista 99K. On-chain ahora: precio realizado $49,4K, MVRV Z-Score (cuán barato frente a su media histórica) −0,93 — zona de infravaloración similar a los mínimos bajistas de 2018 y 2022. Pero el tiempo por debajo del precio realizado promedió 253 días antes y ahora es de solo 25 días; tres meses después de la primera caída por debajo, la rentabilidad promedió −22%, y +31% a los 12 meses. ‘Entrar en zona de infravaloración y que empiece un mercado alcista son cosas distintas, y el ajuste extra de la Fed sigue siendo un factor’, por lo que hace falta tiempo para formar un suelo.",
   "plain": "‘Barato según la historia, sí — pero los suelos anteriores tardaron 253 días de media y llevamos 25 días.’ Una visión neutral de largo plazo."
  },
  {
   "cls": "def",
   "tag": "Defensiva · Índice institucional",
   "date": "2027-01-01",
   "handle": "@xwincapital",
   "role": "",
   "summary": "El XWIN CAPITAL INDEX (2027-01-01) está en 39/100, tres puntos por encima de los 36 del día anterior, pero sigue en el tramo de ‘caída leve’ (20–39). ‘La acumulación de grandes tenedores y la recuperación de la demanda al contado han empezado; la clave es si el rebote por cobertura de cortos pasa a una tendencia alcista sostenida.’ Resumen de mercado: BTC superó $51.000 intradía; ETF al contado 30 dic +$53,2 M (FBTC +$56,7 M, IBIT −$8,7 M); unos $424,8 M liquidados en 24h, 82,4% cortos; MVRV 1,01, precio realizado $49.286; SOPR ajustado 0,969 (29 dic) → 0,989 (30 dic); CVD al contado 7 días +$609,3 M; bono a 10 años de EE. UU. 5,15%, índice del dólar 107,10; Miedo y Codicia 19; DVOL 59,0; dominancia 53,0%. Según Santiment, las direcciones con 10–10.000 BTC sumaron más de 80.000 BTC desde el 17 de dic, y Strategy no compró del 21 al 27 dic y usó $242,6 M en recompras de la preferente STRC (tiene 855.000 BTC).",
   "plain": "39 sigue siendo ‘caída leve’, pero el apalancamiento se está limpiando y los grandes tenedores compran en silencio: una caída que mejora."
  }
 ],
 "cross_h": "La mirada de corto plazo es ruido; juzgue con los indicadores de largo plazo",
 "cross_lead": "Las miradas de X de hoy son <strong>optimista 40% · neutral 40% · defensivo 20%</strong> — optimista y neutral empatan. Compruebe dónde estamos con los tres indicadores de largo plazo de BT Cycle.",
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
   "Tomamos como muestra las 5 publicaciones públicas sobre dirección del mercado en X (Twitter) del 31 dic 2026 al 1 ene 2027 y las clasificamos en optimista 2 (40%), neutral·expectante 2 (40%), cauta·defensiva 1 (20%). Con solo 5 publicaciones (n=5) no hay representatividad estadística; es un indicador de referencia para leer el ánimo del mercado."
  ],
  [
   "¿Por qué subió o bajó Bitcoin hoy?",
   "Desde unos $48,200 en la mañana del 31 de diciembre, Bitcoin subió de madrugada a $51,657 (OKX intradía $51,726) tras anunciar el desarrollador Matt Corallo un acuerdo sobre la mejora poscuántica Waystone (nuevas direcciones pueden usar solo la firma actual) y publicarse tres borradores de BIP un mes antes. En 24 horas se liquidaron $331 M en cortos de BTC (vs $137 M de largos; $818 M en todo el cripto), los ETF al contado de EE. UU. recibieron +$53,2 M el 30 dic y el índice Miedo y Codicia subió de 10 a 19. En contra, el bono a 10 años en 5,15–5,16%, el petróleo más alto (WTI $80,6) por Irán y las bolsas en baja devolvieron la mayor parte; Bitcoin perdió $50,000 y volvió por tercera vez desde Navidad por debajo del precio realizado (unos $49,4k). Ahora cotiza cerca de $49,400 (+1,2%). Resistencia $49.740–50.160 y $51.540–51.660; soporte $48.700–48.960 y $48.170–48.450."
  ],
  [
   "¿Puedo decidir mis operaciones solo con el pulso del mercado?",
   "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — similitud de suelo (bottom.html), puntuación de sobrecalentamiento (peak.html) y posición del halving (halving.html). Esta página no es asesoramiento de inversión."
  ],
  [
   "¿Dónde puedo comprobar las cifras y citas originales?",
   "El botón ‘Ver original en X’ de cada tarjeta lleva directamente a la publicación. Las cifras son las mostradas en publicaciones públicas a 2027-01-01 07:20 KST y pueden cambiar después."
  ]
 ],
 "faq3_html": "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — <a href=\"/es/bottom.html\">similitud con el suelo</a>, <a href=\"/es/peak.html\">puntuación de sobrecalentamiento</a>, <a href=\"/es/halving.html\">posición del halving</a> — y esta página no es asesoramiento de inversión.",
 "disc_title": "Aviso al inversor · Fuentes",
 "disc": "Esta página es información que resume 5 publicaciones disponibles públicamente en X (Twitter) del 31 dic 2026 al 1 ene 2027 y no es asesoramiento de inversión ni recomendación de compra o venta. Una muestra de n=5 no tiene representatividad estadística. Abra el enlace <strong>Ver original en X</strong> de cada tarjeta para comprobar el texto y el contexto. Las cifras citadas son las mostradas en las publicaciones originales y pueden cambiar después. Los criptoactivos son de alto riesgo y puede perder todo el capital. <a href=\"/es/about.html#disclaimer\">Aviso legal completo</a>",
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
 "foot_bottom_l": "Fuentes del pulso: 5 publicaciones públicas de X del 31 dic 2026–1 ene 2027 (enlace original en cada tarjeta) · muestra n=5",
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
 "desc": "今天比特币为什么涨跌，以及投资者情绪，每天早上用一张图和3行话轻松讲清。乐观 40% · 中性 40% · 防御 20%。",
 "keywords": "比特币市场脉搏, 比特币情绪, 今天比特币为什么涨跌, X 推特观点, 比特币市场温度, 抗量子, Waystone, 空头挤压, 清算地图, 现货 ETF, 恐惧贪婪指数, MVRV, SOPR",
 "author": "Chiyong Kim | BT Cycle 运营者",
 "tw_title": "比特币市场脉搏：今天为什么动了？ | BT Cycle",
 "tw_desc": "比特币涨跌原因与投资者情绪，不用难词，用一张图和 3 句话轻松看懂的每日简报。",
 "art_headline": "今天比特币为什么动 —— 用 5 条 X 观点看市场脉搏（2027-01-01）",
 "art_desc": "把 2026-12-31 至 2027-01-01 在 X（推特）公开的 5 条观点分为乐观、中性、防御，汇总今日市场温度、涨跌原因和资金面要点的市场情绪快照。",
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
 "eyebrow": "Bitcoin Market Pulse · 2027-01-01",
 "h1": "今天的比特币，<span class=\"hl\">为什么</span>动了？",
 "lead": "我们收集了 2026-12-31 至 2027-01-01 在 X（推特）公开的 5 条市场观点，分为<strong>乐观、中性、防御</strong>。样本很小（n=5），请只当作感受气氛的参考。第一次见到的术语已在下方<a class=\"pulse-term\" href=\"#easy-picture\">简单图解</a>里用一句话说明。",
 "stamp1": "基准 2027-01-01 07:20 KST",
 "stamp2": "X 公开帖样本 n=5",
 "stamp3": "不是投资建议",
 "gauge_k": "今日市场温度",
 "gauge_verdict": "<span class=\"hl\">乐观·中性 各40%</span> — 夜间触及 $51,657，$331M 空头爆仓后回到 $49,400",
 "gauge_n": "样本 n=5 · 2026-12-31~2027-01-01",
 "gauge_aria": "市场观点温度计：乐观 2 条 40%，中性 2 条 40%，防御 1 条 20% — 乐观与中性各 40% 持平",
 "gauge_read": "12/31 早晨还约 <strong>$48,200</strong> 的比特币，因开发者 Matt Corallo 公布抗量子升级“Waystone”的折中方案并公开三份 BIP 草案，夜间急升至 <strong>$51,657</strong>（数周新高，OKX 盘中 $51,726），空头被迫买回（24 小时内比特币空头爆仓 <strong>$331M</strong>，多头 $137M，全加密市场 $818M）。随后美国 10 年期国债收益率升至 <strong>5.15~5.16%</strong>，伊朗局势推高油价、美股下跌，比特币跌破 <strong>$50,000</strong>，<strong>07:16 KST 报约 $49,434（+1.2%）</strong>。乐观（40%）来自 @Scaramucci 所说“<strong>抗量子迁移以充足的安全余量、为未来 50 年做设计</strong>”以及 @glassnode 指出“<strong>标普 500 下跌时比特币反而上涨</strong>”；中性（40%）来自 @CryptoOnchain 所说“<strong>$50K 是阻力、交易所余额回升、宏观仍谨慎</strong>”和 @mayomi15319 整理的“<strong>CryptoQuant 2027 高点 74~99K，便宜但筑底才刚开始</strong>”；防御（20%）来自“<strong>XWIN 指数 39/100，弱下跌但改善</strong>”。",
 "l_opt": "乐观",
 "l_neu": "中性",
 "l_def": "防御",
 "l_opt_n": "2 条",
 "l_neu_n": "2 条",
 "l_def_n": "1 条",
 "why_h": "今天为什么涨跌",
 "why_p": "上涨的理由 · 回落的理由 · 资金流向 — 用 3 张卡片说清。",
 "up_badge": "↑ 上涨的理由",
 "up_k": "Waystone 折中方案 · 空头 $331M 爆仓 · 12/30 ETF +$53.2M",
 "up_num": "$51,657",
 "up_p": "12/31 早晨还约 <strong>$48,200</strong> 的比特币，夜间大涨约 <strong>+7%</strong> 至 <strong>$51,657</strong>（数周新高，OKX 盘中 $51,726）。导火索是比特币开发者 Matt Corallo 公布了<a class=\"pulse-term\" href=\"#pulseGlossary\">抗量子</a>升级“Waystone（韦斯通）”的折中方案：新地址类型的钱包可以单独使用比特币现有签名（secp256k1），与竞争方案“Hashstone”的最大分歧由此缩小。当天 Waystone、Wayscript、secp521r1 签名相关的三份 <a class=\"pulse-term\" href=\"#pulseGlossary\">BIP</a> 草案还提前一个月公开。虽然仍只是草案、没有激活日期，但交易者非常买账。空头被迫买回：24 小时内比特币空头爆仓 <strong>$331M</strong>，多头 <strong>$137M</strong>，全加密市场 <strong>$818M</strong>（CoinGlass 统计比特币爆仓 $425M，其中 82.4% 为空头，约 $350M）。美国<a class=\"pulse-term\" href=\"#pulseGlossary\">现货 ETF</a> 12/30 净流入 <strong>+$53.2M</strong>，一天就回到流入（前一日 −$12.7M；FBTC +$56.7M、IBIT −$8.7M；12/23~30 五个交易日合计 <strong>+$489.8M</strong>）。<a class=\"pulse-term\" href=\"#pulseGlossary\">恐惧贪婪指数</a>从 10 升到 <strong>19</strong>，仍是“极度恐惧”，但已脱离最差水平。<a class=\"pulse-term\" href=\"#pulseGlossary\">MVRV</a> 回到 1.0 之上报 1.01（实现价格 $49,286），近 7 日<a class=\"pulse-term\" href=\"#pulseGlossary\">现货 CVD</a> 转为 <strong>+$609.3M</strong>，持有 10~10,000 BTC 的地址自 12/17 以来增加超过 <strong>80,000 BTC</strong>（Santiment）。",
 "down_badge": "↓ 回落的理由",
 "down_k": "10 年期国债 5.16% · 油价与伊朗紧张 · 第三次跌回实现价格之下 · 2026 年 ETF −$73 亿",
 "down_num": "$49,400",
 "down_p": "涨势没能持续。年末气氛转弱，美股连续第四天下跌收盘（标普 500 <strong>−0.9%</strong>，2026 年 +6.1%），美国 10 年期国债收益率升至 <strong>5.15~5.16%</strong>（+9bp）。美国宣布 2027 年起对精炼铜征收 15% 关税，又传出考虑空袭伊朗的消息，油价（WTI <strong>$80.6</strong>）跳涨。比特币跌破 <strong>$50,000</strong>，05:36 KST 前后一度跌至约 <strong>$49,200</strong>，<strong>07:16 KST 报 $49,434（+1.2%）</strong>——虽高于昨日，但夜间涨幅大半已回吐。整夜守在<a class=\"pulse-term\" href=\"#pulseGlossary\">实现价格</a>（约 $49.4k）之上后，又跌回其下，是圣诞节以来<strong>第三次失守</strong>。同一天，美国 NSA、NIST、CISA 等五家机构因 AI 实验室的数学发现发表联合声明，呼吁尽快<a class=\"pulse-term\" href=\"#pulseGlossary\">告别椭圆曲线密码</a>（使用 256 位 secp256k1 的比特币也在该类别；NIST 已立即弃用 384 位以下的曲线）。12 月 <a class=\"pulse-term\" href=\"#pulseGlossary\">FOMC 会议纪要</a>的加息信号依然存在。2026 年比特币收于 <strong>$51,003</strong>，全年 <strong>−41.7%</strong>，美国现货 ETF 约 <strong>−$73~80 亿</strong>，为推出以来首个年度净流出。彭博行业研究的 Mike McGlone 提出“投机泡沫破裂跌至 $10,000”的悲观情景。阻力 <strong>$49,740~50,160</strong> → <strong>$51,540~51,660</strong>，支撑 <strong>$48,700~48,960</strong> → <strong>$48,170~48,450</strong>。",
 "flow_badge": "⇄ 资金流要点",
 "flow_k": "清算地图 73% 是价格上方的空头（$520M）· 最大 $51,540 · 资金费率小幅为正",
 "flow_num": "$520M",
 "flow_p": "<a class=\"pulse-term\" href=\"#pulseGlossary\">清算地图</a>彻底翻转。05:36 KST 计，附近清算位的 <strong>73%</strong> 在价格上方空头（<strong>$520M</strong>），下方多头只有 <strong>$191M</strong>；最大的空头集群在 <strong>$51,540</strong>。重新站上 <strong>$50,200</strong>，空头到约 <strong>$51,500</strong> 都会危险；跌破 <strong>$48,700</strong>，24 小时低点是下一道支撑。这次推动上涨的又是期货：<a class=\"pulse-term\" href=\"#pulseGlossary\">未平仓合约</a>增至约 <strong>$23.2B</strong>（XWIN 统计，24 小时成交额 $641.8 亿、现货占比仅 11%），<a class=\"pulse-term\" href=\"#pulseGlossary\">资金费率</a> <strong>+0.0065%</strong>，小幅为正但平稳（CryptoQuant 日报 +0.0059%）。现货抛压减轻，但现货买盘并未主导反弹。不过 7 日口径下现货 CVD <strong>+$609.3M</strong>、期货 CVD +$21.5 亿，在 30 日净卖出后首次转正。ETF 12/30 <strong>+$53.2M</strong>，12/23~30 五个交易日 <strong>+$489.8M</strong>。<a class=\"pulse-term\" href=\"#pulseGlossary\">SOPR</a> 由 0.969（12/29）升至 <strong>0.989</strong>（12/30）；长期持有者平均成本 <strong>$46,252</strong>（回到盈利），<a class=\"pulse-term\" href=\"#pulseGlossary\">短期持有者</a> <strong>$56,653</strong>，$55~57k 附近仍有解套卖压。Strategy 在 12/21~27 未增持，把 $242.6M 用于回购优先股 STRC（持有 855,000 BTC）。今天（1/1）美股元旦休市，ETF 资金恢复、1/8 就业报告、1/13 CPI、1/27 FOMC 是接下来的关口。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日轻松图解",
 "easy_p": "先把难懂的数字放一放，先用<strong>一张图 + 大白话</strong>来看。",
 "easy_badge": "图片基准 2027-01-01 07:20 KST",
 "infog": {
  "kicker": "简单的比特币图解",
  "title": "元旦第一天 — 夜间冲到 $51,657 又回到 $49,400，今天要看三个数字",
  "sub": "抗量子折中方案消息引爆空头、一度冲到 $51,657 后回落到 $49,400 的比特币 — 用三个数字看懂今天。",
  "b1_h": "1. 价格：约 $48,200 → $51,657 → 约 $49,400",
  "b1_note": "12/31 早晨约 $48,200，夜间因 Waystone 消息飙升至 $51,657（OKX $51,726），随后失守 $50,000，回落到 $49,400。",
  "lad_high_e": "↑ 顶（夜间最高）",
  "lad_high_v": "$51,657",
  "lad_now_e": "● 现在（07:20 KST）",
  "lad_now_v": "约 $49,400",
  "lad_low_e": "↓ 底（12/31 早晨·消息前）",
  "lad_low_v": "约 $48,200",
  "b1_aria": "顶部 51,657 美元 · 现在约 49,400 美元 · 底部约 48,200 美元",
  "b1_key": "要点：整夜守在实现价格（约 $49.4k）之上，随后又跌回其下，是圣诞节以来第三次失守。站上 $50,160~50,200，上方空头会被挤压，下一关 $51,540~51,660；跌破 $48,700，24 小时低点是下一道支撑。",
  "b2_h": "2. 资金面：清算地图 73% 是上方空头 — 最大 $51,540",
  "b2_note": "夜间 $331M 空头被强制平仓（多头 $137M），现在附近清算位的 73%（$520M）堆在价格上方。再往上走，可能再次触发空头回补。",
  "m_have": "上方空头 $520M (73%)",
  "m_gap": "下方多头 $191M (27%)",
  "m_have_w": "73%",
  "m_gap_w": "27%",
  "m_aria": "清算地图：上方空头 520M 美元（73%），下方多头 191M 美元（27%）— 最大空头集群在 51,540 美元",
  "cap_left": "↑ 空头爆仓（上方·最大 $51,540）",
  "cap_right": "↓ 多头爆仓（下方·$191M）",
  "b3_h": "3. 资金：ETF 12/30 +$53.2M — 但 2026 年 −$73.4 亿，首个净流出年",
  "b3_note": "12/30 美国现货 ETF 净流入 +$53.2M，一天就转正（FBTC +$56.7M、IBIT −$8.7M，12/23~30 五个交易日 +$489.8M），而 2026 年全年 −$73.4 亿，为首次年度净流出。",
  "d_plus_e": "12/30 现货 ETF（12/29 −$12.7M）",
  "d_plus_v": "+$53.2M",
  "d_minus_e": "2026 年 ETF 累计（首个流出年）",
  "d_minus_v": "−$73.4 亿",
  "d_aria": "12 月 30 日现货 ETF +53.2M 美元 · 2026 年累计 −73.4 亿 美元",
  "b4_h": "所以现在这样看",
  "c1_t": "上方：$49,740~50,160 → $50,200 → $51,540~51,660",
  "c1_d": "站上 $50,200，上方空头有危险，最高到 $51.5k 可能出现强制回补。$51,540~51,660 是强阻力。",
  "c2_t": "下方：$48,700~48,960 → $48,170~48,450",
  "c2_d": "跌破 $48,700，24 小时低点是下一道支撑。收不回实现价格（约 $49.4k）弱势可能延续。",
  "c3_t": "日程：1/1 美股休市 → 1/4 ETF 恢复 → 1/8 就业 → 1/13 CPI → 1/27 FOMC",
  "c3_d": "今天元旦美股休市，ETF 数据也暂停。2027 年预测从 CryptoQuant 的 74~99K 到最高 150K 不等。",
  "foot": "简单图解 · 不构成投资建议 · 基准 2027-01-01 07:20 KST"
 },
 "figcap": "图 1. 元旦盘点 — 夜间 <strong>$51,657</strong>，<strong>07:16 KST 约 $49,434</strong>，起点 <strong>约 $48,200</strong> · 清算地图上方空头 <strong>$520M(73%)</strong> vs 下方多头 <strong>$191M</strong> · ETF 12/30 <strong>+$53.2M</strong>·2026 年 <strong>−$73.4 亿</strong>。数字基准 2027-01-01 07:20 KST。",
 "sum_k": "3 秒总结",
 "sum1_b": "12/31 早晨约 $48,200 → 夜间 $51,657（数周新高）→ 现在约 $49,400。Waystone 折中方案引爆 $331M 空头。",
 "sum1_s": "失守 $50,000 但日涨 +1.2%。站上 $50,200 空头回补，跌破 $48,700 看 24 小时低点。",
 "sum2_b": "清算地图 73% 是上方空头（$520M）— 最大 $51,540。下方多头仅 $191M。",
 "sum2_s": "资金费率 +0.0065% 平稳，未平仓合约约 $23.2B。ETF 12/30 +$53.2M，12/23~30 +$489.8M，2026 年 −$73.4 亿。",
 "sum3_b": "再度跌回实现价格（约 $49.4k）之下 — 圣诞节以来第三次失败。10 年期国债 5.16%、油价与伊朗、恐惧贪婪 19。",
 "sum3_s": "2026 年收于 −41.7%（$51,003）。1/1 美股休市，1/8 就业、1/13 CPI、1/27 FOMC。",
 "gloss_title": "难懂的术语，一句话讲清",
 "gloss": [
  [
   "抗量子（后量子）",
   "用量子计算机难以破解的新签名保护比特币。Waystone 折中方案允许新地址仍单独使用现有签名"
  ],
  [
   "椭圆曲线密码（secp256k1）",
   "比特币签名使用的 256 位曲线。美国当局建议尽快转向更大的曲线（P-384、P-521）"
  ],
  [
   "SHRINCS",
   "为抵御量子计算机而设计的哈希型签名方案。交易体积变大等课题仍待解决"
  ],
  [
   "BIP（比特币改进提案）",
   "修改比特币规则的正式提案。草案阶段还需要审查、测试和激活"
  ],
  [
   "现货 ETF",
   "在证券账户里买的比特币产品。净流入＝资金进来，净流出＝资金离开"
  ],
  [
   "实现价格",
   "所有比特币的平均买入价。现价在其上大多盈利，在其下为亏损区（今天约 $49.4k）"
  ],
  [
   "空头挤压（强制平仓）",
   "借币卖出的人（空头）在价格上涨时被迫买回的现象。今晚 $331M 空头被清算"
  ],
  [
   "清算地图",
   "杠杆交易者被强制卖出或买回的价格带地图。价格常被磁吸到这些区间"
  ],
  [
   "资金费率",
   "期货多空双方互相支付的费用。为正表示多头（看涨方）付费"
  ],
  [
   "恐惧贪婪指数（19）",
   "0~100 的市场情绪温度。19 是“极度恐惧”（昨日 10）"
  ],
  [
   "MVRV（1.01）",
   "市值 ÷ 链上平均成本。高于 1 表示整体盈利。MVRV Z-Score（−0.93）是把它按历史波动幅度换算，低于 0 表示比历史平均更便宜"
  ],
  [
   "SOPR（0.989）",
   "卖出价是否高于买入价的指标。低于 1 表示割肉占比更大，但正在回到 1 附近"
  ],
  [
   "现货 CVD",
   "交易所买入与卖出的累计差。为正表示现货买盘更强"
  ],
  [
   "长·短期持有者平均成本",
   "长期持有者 $46,252（回到盈利）vs 短期持有者 $56,653（亏损）。$55~57k 附近仍有解套卖压"
  ]
 ],
 "views_h": "人物与机构的 5 个观点",
 "views_p": "2026-12-31~2027-01-01 X 公开帖要点 — 点各卡片的<strong>查看 X 原文</strong>可直接核对。",
 "views_badge": "n=5 样本",
 "plain": "简单来说",
 "src": "查看 X 原文 ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "乐观 · 抗量子的安全余量",
   "date": "2027-01-01",
   "handle": "@Scaramucci",
   "role": "",
   "summary": "政府安全警告的标题看着吓人，但 Blockstream CEO Adam Back 的解读恰恰相反：“哪怕数学变了也要留出适应的时间，所以要比自己以为需要的留出大得多的安全余量。”有了更大的曲线（P-521）加上抗量子后盾（SHRINCS）的新地址类型，“今天存进去的比特币十年以上仍然安全”——“这不是挣扎求生的项目，而是为未来 50 年做设计的工程师。”同日发布的《All Things Markets》2026 年最后一期中，Adam Back 谈了他为什么继续买入、AI 与量子计算机的真实威胁，以及 2027 年的展望。",
   "plain": "量子恐惧升温之际，比特币核心开发者说明网络正以充足的安全余量提前准备，给了长期持有者乐观的理由。"
  },
  {
   "cls": "opt",
   "tag": "乐观 · 相对股市的强度",
   "date": "2026-12-31",
   "handle": "@glassnode",
   "role": "",
   "summary": "Glassnode：“比特币的相对强度回来了。本季度大部分时间比特币都落后于股市，而最近两天，标普 500 下跌时比特币却在上涨。两天不算长，但在区间上沿出现这样的强度，正是多头想看到的。”",
   "plain": "股市下跌的日子里比特币扛住并上涨。只有两天，难以下定论，但这是在底部区域出现的可喜信号。"
  },
  {
   "cls": "neu",
   "tag": "中性 · $50K 阻力与宏观",
   "date": "2027-01-01",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "与 CryptoQuant 相关的 @CryptoOnchain 表示：“恐慌抛售虽在平息，但 10 年期国债收益率上升和美联储紧缩担忧压制风险资产，比特币难以突破 $50K 阻力。近期减少的交易所余额又在回升，市场情绪在宏观变化前保持谨慎。”此前 12/31 的每日简报也是“NEUTRAL（中性）”：资金费率 +0.0059%（7 日均值 +0.0058%），24 小时爆仓空头 $35.0M 对多头 $8.5M，Coinbase 溢价 −0.1019（7 日均值 −0.0862）。还把整体 CPI 3.68%（前值 3.91%）列为压力。",
   "plain": "“坏消息平息了，但还缺少变好的证据”的中性判断。"
  },
  {
   "cls": "neu",
   "tag": "中性 · CryptoQuant 2027 展望",
   "date": "2026-12-31",
   "handle": "@mayomi15319",
   "role": "",
   "summary": "整理 CryptoQuant 12/30 对 2027 年比特币高点的预测：保守 74K、基本 84K、乐观 99K。当前链上：实现价格 $49.4K，MVRV Z-Score（相对历史平均有多便宜）−0.93，与 2018、2022 年熊市底部相近的低估区间。但过去跌破实现价格的时长平均为 253 天，现在才 25 天；首次跌破后 3 个月收益平均 −22%，12 个月后 +31%。作者认为“进入低估区与牛市马上开始是两回事，明年还有美联储进一步紧缩的变量”，需要时间筑底。",
   "plain": "“历史上确实便宜，但过去的筑底平均要 253 天（约 8 个月），现在才第 25 天”的长期中性观点。"
  },
  {
   "cls": "def",
   "tag": "防御 · 机构指数",
   "date": "2027-01-01",
   "handle": "@xwincapital",
   "role": "",
   "summary": "XWIN CAPITAL INDEX（2027-01-01）为 39/100，比前一日 36 升 3 分，但仍处“弱下跌”（20~39）区间。该机构称“大额持有者吸筹与现货需求回升已开始，关键在于伴随空头回补的反弹能否转为持续上升趋势”。市场摘要：比特币盘中突破 $51,000；12/30 现货 ETF +$53.2M（FBTC +$56.7M、IBIT −$8.7M）；24 小时爆仓约 $424.8M，其中 82.4% 为空头；MVRV 1.01、实现价格 $49,286；调整 SOPR 0.969（12/29）→0.989（12/30）；7 日现货 CVD +$609.3M；美国 10 年期国债 5.15%、美元指数 107.10；恐惧贪婪 19；DVOL 59.0；市占率 53.0%。Santiment 统计，持有 10~10,000 BTC 的地址自 12/17 以来增加超过 80,000 BTC；Strategy 在 12/21~27 未增持，将 $242.6M 用于回购优先股 STRC（持有 855,000 BTC）。",
   "plain": "39 分仍属“弱下跌”，但杠杆在出清、大户在悄悄买入——是“在改善的下跌”。"
  }
 ],
 "cross_h": "短期观点是噪音，判断要和长期指标一起看",
 "cross_lead": "今天的 X 观点是<strong>乐观 40% · 中性 40% · 防御 20%</strong>，乐观与中性持平。用 BT Cycle 的 3 个长期指标交叉确认现在的位置。",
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
   "市场脉搏的乐观、中性、防御比例怎么算的？",
   "以 2026-12-31 至 2027-01-01 在 X（推特）公开的 5 条市场方向相关帖子为样本，分为乐观 2 条（40%）、中性·观望 2 条（40%）、谨慎·防御 1 条（20%）。样本只有 5 条（n=5），没有统计代表性，仅作感受市场气氛的参考。"
  ],
  [
   "今天比特币为什么涨跌？",
   "12/31 早晨约 $48,200 的比特币，因开发者 Matt Corallo 公布抗量子升级 Waystone 的折中方案（新地址可单独使用现有签名）并提前一个月公开三份 BIP 草案，夜间升至 $51,657（OKX 盘中 $51,726）。24 小时内比特币空头爆仓 $331M（多头 $137M，全加密市场 $818M），12/30 美国现货 ETF 净流入 +$53.2M，恐惧贪婪指数从 10 升至 19。另一方面，美国 10 年期国债 5.15~5.16%、油价上涨（WTI $80.6）与伊朗紧张、美股下跌使涨幅大半回吐，跌破 $50,000，并第三次跌回实现价格（约 $49.4k）之下。现在约 $49,400（+1.2%）。阻力 $49,740~50,160 与 $51,540~51,660，支撑 $48,700~48,960 与 $48,170~48,450。"
  ],
  [
   "只看市场脉搏就能决定买卖吗？",
   "不行。市场脉搏是整理短期观点和新闻材料的参考资料。实际判断请结合 BT Cycle 的长期指标——低点相似度（bottom.html）、过热分数（peak.html）和减半位置（halving.html）一起交叉确认。本页不是投资建议。"
  ],
  [
   "引用的数字和发言原文在哪里确认？",
   "每张观点卡片的“查看 X 原文”按钮可直接跳到该帖。数字以 2027-01-01 07:20 KST 公开帖所示为准，之后可能变化。"
  ]
 ],
 "faq3_html": "不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——<a href=\"/zh/bottom.html\">底部相似度</a>、<a href=\"/zh/peak.html\">过热分数</a>、<a href=\"/zh/halving.html\">减半位置</a>——一起交叉确认，本页不是投资建议。",
 "disc_title": "投资提示 · 来源声明",
 "disc": "本页是汇总 2026-12-31 至 2027-01-01 在 X（推特）公开的 5 条帖子的信息资料，不构成投资建议或买卖推荐。样本 n=5 没有统计代表性。请通过每张卡片的<strong>查看 X 原文</strong>链接核实原文和语境。引用数字以原帖所示为准，之后可能变化。加密资产是高风险资产，可能损失全部本金。<a href=\"/zh/about.html#disclaimer\">完整免责声明</a>",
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
 "foot_bottom_l": "市场脉搏来源：2026-12-31~2027-01-01 X 公开帖 5 条（各卡片原文链接）· 样本 n=5",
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
                "datePublished": "2027-01-01",
                "dateModified": "2027-01-01",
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
    """순수 HTML/CSS '새해 첫날 — 밤사이 $51,657 찍고 $49,400, 오늘 볼 숫자 세 가지' 인포그래픽 (6개국어 공통 구조, 2027-01-01)."""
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
<meta property="article:published_time" content="2027-01-01T07:20:00+09:00">
<meta property="article:modified_time" content="2027-01-01T07:20:00+09:00">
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
<script>(function(){{function g(){{var s=document.createElement("script");s.src="/assets/js/mobile-nav.js?v=20270101a";s.async=true;document.body.appendChild(s)}}function i(){{if(window.requestIdleCallback)window.requestIdleCallback(g,{{timeout:1200}});else setTimeout(g,200)}}if(document.readyState==="complete")i();else window.addEventListener("load",i,{{once:true}})}})();</script>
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
