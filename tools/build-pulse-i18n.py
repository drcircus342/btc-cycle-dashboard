#!/usr/bin/env python3
"""시장 펄스(pulse.html) 5개 외국어판 생성기 (en·de·ja·es·zh) — 2027-01-02 갱신.

한국어 pulse.html(기준 2027-01-02 07:40 KST)의 구조·수치·X 원문 URL 5건·
기준 시각·면책 고지를 그대로 옮기고, '오늘의 쉬운 그림 해설'(새해 첫 거래일 — ‘이란 공습’ 속보에 $49,000 → $47,400, 롱 $1.5억 청산)은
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
    "https://x.com/cryptorover/status/2139047752914845762",
    "https://x.com/CryptoOnchain/status/2138923816667500823",
    "https://x.com/Tesla_Optimus_K/status/2138890288815071445",
    "https://x.com/xwincapital/status/2139071331014697064",
    "https://x.com/CryptoPatel/status/2138976031881245085",
] 

# ---------------------------------------------------------------------------
# 언어별 문구
# ---------------------------------------------------------------------------
T = {}

T["en"] = {
 "title": "Why did Bitcoin move today? Market pulse at a glance | BT Cycle",
 "desc": "Today's reasons Bitcoin rose or fell, and investor sentiment — explained in one picture and 3 lines every morning. Optimistic 20% · Neutral 40% · Defensive 40%.",
 "keywords": "bitcoin market pulse, bitcoin sentiment, why did bitcoin move today, X twitter views, bitcoin market temperature, Iran strikes, long liquidation, short squeeze, liquidation map, spot ETF, fear and greed index, SOPR, realized price",
 "author": "Chiyong Kim | BT Cycle operator",
 "tw_title": "Bitcoin Market Pulse: why Bitcoin moved today | BT Cycle",
 "tw_desc": "Bitcoin's rise and fall reasons and investor sentiment, explained without jargon in one picture and 3 lines every morning.",
 "art_headline": "Why Bitcoin moved today — market pulse from 5 X views (2027-01-02)",
 "art_desc": "A market-sentiment snapshot that splits 5 public X (Twitter) views from Jan 1–2, 2027 into optimistic, neutral and defensive, with today's market temperature, reasons for the move and flow points.",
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
 "eyebrow": "Bitcoin Market Pulse · 2027-01-02",
 "h1": "Today’s Bitcoin: <span class=\"hl\">why</span> did it move?",
 "lead": "We gathered 5 public market views posted on X (Twitter) on Jan 1–2, 2027 and split them into <strong>optimistic, neutral and defensive</strong>. The sample is small (n=5), so please read it only as a reference for the mood. Unfamiliar terms are explained in one line in the <a class=\"pulse-term\" href=\"#easy-picture\">easy picture guide</a> below.",
 "stamp1": "As of 2027-01-02 07:40 KST",
 "stamp2": "X public posts sample n=5",
 "stamp3": "Not investment advice",
 "gauge_k": "Today’s market temperature",
 "gauge_verdict": "<span class=\"hl\">Defensive · Neutral 40% each</span> — ‘Iran strike’ headline sends BTC to $47,400, $150M of longs wiped",
 "gauge_n": "Sample n=5 · Jan 1–2, 2027",
 "gauge_aria": "Market view thermometer: optimistic 1 post 20%, neutral 2 posts 40%, defensive 2 posts 40% — defensive and neutral tied at 40%",
 "gauge_read": "Market views stand at <strong>neutral 40% · defensive 40% · optimistic 20%</strong>. Bitcoin, which had spiked to <strong>$51,657</strong> on Dec 31, closed the year at <strong>$49,316 (−43.6%)</strong>, held around <strong>$49,000</strong> through Jan 1 and even rose to <strong>$49,600</strong> overnight (07:07 KST). Then at about <strong>06:50 KST on Jan 2</strong> the New York Post reported that President Trump is expected to approve new large-scale strikes on Iran, and bitcoin slid from $49,147 to <strong>$47,400.8</strong>. More than <strong>$150M</strong> of longs were force-liquidated within an hour and over 60,000 traders took a hit. Trump said “nothing is imminent” and the White House has not confirmed; still, with every other market closed for New Year's, bitcoin took the first risk-off hit. It trades at <strong>about $47,950 (−3.5%) at 07:35 KST</strong>. Optimistic (20%) rests on @cryptorover's cycle chart — ‘<strong>a red year, then three green years</strong>’; neutral (40%) on @CryptoOnchain's ‘<strong>NEUTRAL — funding still positive, US spot at a discount</strong>’ and @Tesla_Optimus_K's roundup of ‘<strong>2027 forecasts of $60K–$100K, with rates and AI the key variables</strong>’; defensive (40%) on @xwincapital's ‘<strong>XWIN index 37/100, mild decline, searching for a bottom</strong>’ and @CryptoPatel's ‘<strong>2027 breaks weak hands, but may be a year to accumulate the bottom</strong>’.",
 "l_opt": "Optimistic",
 "l_neu": "Neutral",
 "l_def": "Defensive",
 "l_opt_n": "1 post",
 "l_neu_n": "2 posts",
 "l_def_n": "2 posts",
 "why_h": "Why it rose and fell today",
 "why_p": "The reasons it rose, the reasons it gave back, and flows — in three cards.",
 "up_badge": "↑ Why it rose",
 "up_k": "Touched $49,600 overnight · ether +2.4% · whales and $2.6B of dry powder",
 "up_num": "$49,600",
 "up_p": "Through Jan 1 bitcoin held around <strong>$49,000</strong> — $49,131.84 (+0.09% in 24h) on XWIN's count — while ether was <strong>$1,620.78 (+2.39%)</strong>, 2.3pp stronger than bitcoin. Overnight, before the report, it even touched <strong>$49,600</strong> (@_Investinq, 07:07 KST). Three things were holding it up. ① <strong>Whale accumulation and a demand reversal</strong> — whale holdings rose more than 10% over 30 days in December, and 30-day apparent demand turned from <strong>−521K BTC</strong> on Nov 22 to <strong>+763K BTC</strong> on Dec 28, a swing of about <strong>1.28M BTC</strong> (CryptoQuant, XWIN). ② <strong>Dry powder on exchanges</strong> — in the 30 days to Dec 31, ERC-20 stablecoin balances on exchanges rose about <strong>$2.6B</strong> (Binance +$2.9B). ③ <strong>The last week of ETFs</strong> — US <a class=\"pulse-term\" href=\"#pulseGlossary\">spot ETFs</a> saw −$32.4M (IBIT −$6.7M, FBTC −$25.7M) on Dec 31, but the five sessions Dec 24–31 totalled <strong>+$437.6M</strong> (2026 overall −$7.3B). And with shorts stacked above (<strong>$558M, 85%</strong>), reclaiming just <strong>$47,800–48,250</strong> could force a short-covering squeeze toward <strong>$49,330</strong>.",
 "down_badge": "↓ Why it gave back",
 "down_k": "NY Post: ‘Trump expected to approve Iran strikes’ · $150M of longs wiped in an hour · 10-year 5.2% · 2026 −43.6%",
 "down_num": "$47,400",
 "down_p": "Around <strong>06:50 KST on Jan 2</strong>, the New York Post cited sources saying “President Trump is expected to approve new large-scale strikes on Iran,” and bitcoin fell straight from <strong>$49,147</strong> to <strong>$47,400.8</strong> (@MarketDecoder_). Over <strong>$150M</strong> of long positions were force-liquidated within an hour (about $165M across crypto), more than 60,000 traders were hit, and the largest single liquidation was $9.6M on Binance. Trump said “nothing is imminent” and the White House has not confirmed, so this is still a report — but with US stocks, bonds and oil futures all shut for New Year's, thin-liquidity bitcoin took the first hit. The backdrop was heavy too: the US 10-year yield at <strong>5.20–5.21%</strong>, the dollar index at <strong>107.44</strong>, December FOMC minutes signalling more hikes, Brent at $90.33 (+7.1%) and WTI at $80.87 (+5.9%), bitcoin down <strong>−43.6%</strong> in 2026 ($87,498 → $49,316; January high $96,955, December low $43,021), and the first annual net outflow from US spot ETFs at <strong>−$7.3B</strong>. At <strong>07:35 KST</strong> it trades at <strong>about $47,950 (−3.5%)</strong>; on Upbit it is 64,930,000 won (−2.72%).",
 "flow_badge": "⇄ Flow point",
 "flow_k": "85% of the liquidation map is shorts above ($558M) · clustered $50,170–52,085 · 3-exchange open interest $10.8B (−3.9%)",
 "flow_num": "$558M",
 "flow_p": "The <a class=\"pulse-term\" href=\"#pulseGlossary\">liquidation map</a> has flipped again. After the 06:52 KST sweep of <strong>$47,400</strong> cleared the nearest longs, <strong>85%</strong> of nearby liquidations now sit in shorts above price (<strong>$558M</strong>) against <strong>$97M</strong> (15%) of longs below, with the heaviest short cluster at <strong>$50,170–52,085</strong> (@MarketDecoder_). Short-term RSI is 20–24, oversold. Reclaiming <strong>$47,800–48,250</strong> (the 5-minute moving averages) opens a squeeze toward <strong>$49,330</strong> and above; losing <strong>$47,400</strong> brings $47,200, then <strong>$46,000–46,500</strong> (around the 20-day line). Derivatives heat has drained: on XWIN's count, bitcoin <a class=\"pulse-term\" href=\"#pulseGlossary\">open interest</a> on the three major exchanges is <strong>$10.8B (−3.9%)</strong>, the <a class=\"pulse-term\" href=\"#pulseGlossary\">funding rate</a> <strong>−0.0006%/8h</strong>, and 24h liquidations shrank to about $37.36M (Korean briefings show funding +0.0039%, Binance longs 66%). The CryptoQuant daily (Jan 1, 18:02 KST) was <strong>NEUTRAL</strong>: funding +0.0071% (7-day average +0.0054%), Coinbase premium −0.1361 (7-day average −0.0964). On the long-horizon side, adjusted <a class=\"pulse-term\" href=\"#pulseGlossary\">SOPR</a> went 0.969 (Dec 29) → 0.989 (Dec 30) → <strong>0.974</strong> (Dec 31); Dec 31 realized loss $796M against realized profit $192M (4.15×); <a class=\"pulse-term\" href=\"#pulseGlossary\">realized price</a> <strong>$49,256</strong> (short-term holders $56,594, long-term holders $46,226); exchange reserves 1.145M BTC (+14,793 BTC net inflow over 30 days); and 7-day <a class=\"pulse-term\" href=\"#pulseGlossary\">spot CVD</a> −$72.79M against futures CVD +$1.63B. Fear &amp; Greed 19, DVOL 56.1. Next gates: US market and ETF flows reopening Jan 4 → ISM and JOLTS Jan 5 → jobs Jan 8 → CPI Jan 13 → FOMC Jan 26–27.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Today’s easy picture guide",
 "easy_p": "Put the hard numbers down for a moment and look first at <strong>one picture + plain words</strong>.",
 "easy_badge": "Picture as of 2027-01-02 07:40 KST",
 "infog": {
  "kicker": "Bitcoin in plain words",
  "title": "First trading day of 2027 — ‘Iran strike’ report takes $49,000 → $47,400, $150M of longs wiped",
  "sub": "With every market shut for New Year's, one New York Post report pushed bitcoin to $47,400 before it recovered to $47,950 — today in three simple numbers.",
  "b1_h": "1. Price: $49,600 overnight → $47,400 → about $47,950",
  "b1_note": "It held around $49,000 through Jan 1, then at about 06:50 KST the ‘Trump to approve Iran strikes’ report pushed it straight from $49,147 to $47,400.8. Now about $47,950 (−3.5%).",
  "lad_high_e": "↑ Ceiling (overnight high)",
  "lad_high_v": "$49,600",
  "lad_now_e": "● Now (07:35 KST)",
  "lad_now_v": "about $47,950",
  "lad_low_e": "↓ Floor (sweep right after the report)",
  "lad_low_v": "$47,400",
  "b1_aria": "Ceiling 49,600 dollars · now about 47,950 dollars · floor 47,400 dollars",
  "b1_key": "Key point: reclaiming $47,800–48,250 opens a squeeze on the shorts above toward $49,330; losing $47,400 brings $47,200, then $46,000–46,500. No strike is confirmed (Trump: ‘nothing imminent’; White House has not confirmed).",
  "b2_h": "2. Flows: 85% of the liquidation map is shorts above — $558M",
  "b2_note": "Over $150M of longs were force-liquidated in an hour (60,000+ traders; largest a $9.6M Binance position). Now 85% of nearby liquidations ($558M) sit in shorts above, thickest at $50,170–52,085.",
  "m_have": "Shorts above $558M (85%)",
  "m_gap": "Longs below $97M (15%)",
  "m_have_w": "85%",
  "m_gap_w": "15%",
  "m_aria": "Liquidation map: $558M of shorts above (85%), $97M of longs below (15%) — heaviest short cluster $50,170–52,085",
  "cap_left": "↑ Short liquidations (above · $50,170–52,085)",
  "cap_right": "↓ Long liquidations (below · $97M)",
  "b3_h": "3. Money: Dec 31 ETFs −$32.4M — five sessions +$440M, 2026 −$7.3B",
  "b3_note": "US spot ETFs saw −$32.4M on Dec 31 (IBIT −$6.7M, FBTC −$25.7M), but the five sessions Dec 24–31 still made +$437.6M, and 2026 as a whole was −$7.3B — the first annual net outflow.",
  "d_plus_e": "Last 5 sessions of ETFs (Dec 24–31)",
  "d_plus_v": "+$437.6M",
  "d_minus_e": "2026 ETF total (first outflow year)",
  "d_minus_v": "−$7.3B",
  "d_aria": "Spot ETFs Dec 24–31 +437.6M dollars · 2026 total −7.3B dollars",
  "b4_h": "So here's how to read it now",
  "c1_t": "Up: $47,800–48,250 → $49,330–49,830 → $50,170–52,085",
  "c1_d": "Just reclaiming $47,800–48,250 (5-minute line) can trigger short covering to $49,330+. $49,330–50,000 is where shorts and sell orders overlap.",
  "c2_t": "Down: $47,400 → $47,200 → $46,000–46,500",
  "c2_d": "If $47,400 breaks, $47,200 is the first magnet, then the safety net around the 20-day line at $46,000–46,500.",
  "c3_t": "Next: US market and ETFs reopen Jan 4 → ISM·JOLTS Jan 5 → jobs Jan 8 → CPI Jan 13 → FOMC Jan 26–27",
  "c3_d": "Holiday means ETF, stock and oil data resume from Monday Jan 4. Until then thin liquidity can swing hard on a single headline.",
  "foot": "Plain-language infographic · Not investment advice · As of 2027-01-02 07:40 KST"
 },
 "figcap": "Figure 1. First trading day of 2027 — $49,600 overnight → $47,400 right after the report → <strong>about $47,950 (−3.5%) at 07:35 KST</strong> · liquidation map shorts above <strong>$558M (85%)</strong> vs longs below <strong>$97M</strong> · ETFs Dec 31 <strong>−$32.4M</strong> · five sessions <strong>+$437.6M</strong> · 2026 <strong>−$7.3B</strong>. Figures as of 2027-01-02 07:40 KST.",
 "sum_k": "3-second summary",
 "sum1_b": "Jan 1 around $49,000 → $49,600 overnight → 06:50 KST ‘Iran strike’ report takes it to $47,400.8 → now about $47,950 (−3.5%). $150M of longs wiped in an hour.",
 "sum1_s": "Trump: ‘nothing imminent’; White House unconfirmed. No strike has happened — a headline-driven plunge in thin holiday liquidity.",
 "sum2_b": "85% of the liquidation map is now shorts above ($558M) — clustered $50,170–52,085. Only $97M of longs below.",
 "sum2_s": "Reclaiming $47,800–48,250 is the first gate for a bounce. If $47,400 breaks: $47,200, then $46,000–46,500.",
 "sum3_b": "10-year 5.20%, dollar index 107.44, December FOMC hinting at more hikes, 2026 −43.6%. Fear &amp; Greed 19.",
 "sum3_s": "Dec 31 ETF −$32.4M; 2026 −$7.3B, first annual outflow. US market and ETFs reopen Jan 4, jobs Jan 8, CPI Jan 13, FOMC Jan 26–27.",
 "gloss_title": "Hard terms, one line each",
 "gloss": [
  [
   "Liquidation (forced liquidation)",
   "When a leveraged trader can't take the loss, the exchange closes the position by force. More than $150M of longs (bets on higher prices) were liquidated overnight"
  ],
  [
   "Short squeeze",
   "When people who sold with borrowed money (shorts) are forced to buy back as price rises. $558M of shorts above are the fuel for the next squeeze"
  ],
  [
   "Liquidation map",
   "A map of prices where leveraged traders get forced to sell or buy back. Price tends to get pulled toward these zones"
  ],
  [
   "Long / short (leverage)",
   "Long = betting on a rise, short = betting on a fall. At 10× leverage, a 10% move against you wipes out the margin"
  ],
  [
   "Spot ETF",
   "A Bitcoin product you buy in a brokerage account. Net inflow = money coming in, net outflow = money leaving"
  ],
  [
   "Funding rate / open interest",
   "The fee longs and shorts pay each other in futures (positive = longs pay) and the number of futures still open. Today funding +0.0039%, 3-exchange open interest $10.8B (−3.9%)"
  ],
  [
   "Realized price",
   "The average purchase price of all Bitcoin. Above it most holders are in profit, below it they are at a loss (about $49,256 today)"
  ],
  [
   "Fear & Greed index (19)",
   "A 0–100 gauge of market emotion. 19 is ‘extreme fear’ — very scared (same level as yesterday)"
  ],
  [
   "SOPR (0.974)",
   "Whether coins sold for more than they cost. Below 1 more is sold at a loss (Dec 31 realized loss $796M vs profit $192M)"
  ],
  [
   "Spot CVD / futures CVD",
   "The running difference between buys and sells. Over 7 days spot −$72.79M (more selling) vs futures +$1.63B (more buying) — they disagree"
  ],
  [
   "MVRV / realized cap",
   "Market value ÷ on-chain average cost (around 1.0 today). Realized cap values every coin at its last-moved price; it fell from $1.121T to $994.6B in 2026 (−11.3%)"
  ],
  [
   "Kimchi premium",
   "How much pricier Korean exchanges are than offshore. Today Upbit trades 64,930,000 won, about +2.28% above offshore"
  ],
  [
   "DVOL (volatility index)",
   "The options market's expectation for how much bitcoin will swing over 30 days (56.1) — higher than about 89% of the past year"
  ],
  [
   "Apparent demand",
   "A gauge treating coins accumulated beyond new issuance as ‘new demand’. 30-day demand turned from −521K BTC on Nov 22 to +763K BTC on Dec 28"
  ]
 ],
 "views_h": "5 views from people and institutions",
 "views_p": "Key points from public X posts of Jan 1–2, 2027 — open <strong>View original on X</strong> on each card to check directly.",
 "views_badge": "n=5 sample",
 "plain": "In plain words",
 "src": "View original on X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistic · Cycle chart: ‘three green years after a red one’",
   "date": "2027-01-02",
   "handle": "@cryptorover",
   "role": "",
   "summary": "“Bitcoin cycles repeat”: 2014 red → 2015, 2016, 2017 green; 2018 red → 2019, 2020, 2021 green; 2022 red → 2023, 2024, 2025 green — and then “2026 red → 2027, 2028, 2029 green?” with question marks. The same day he wrote that “whales are buying the quantum fear like absolute madmen — retail is panic selling, the biggest wallets are doing the opposite” and that “the 2027 Bitcoin short squeeze will never be forgotten.” One caveat: the chart marks 2025 green, while counts show 2025 actually closed slightly lower (around −6%), so whether the pattern repeats remains to be seen.",
   "plain": "Optimism built on the old pattern ‘a red year, then three green ones’ and the observation that ‘whales buy fear.’ But the chart marks 2025 green, so it is early to take it at face value."
  },
  {
   "cls": "neu",
   "tag": "Neutral · CryptoQuant daily ‘NEUTRAL’",
   "date": "2027-01-01",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "CryptoQuant-affiliated @CryptoOnchain's Jan 1 bitcoin daily brief is ‘NEUTRAL’. Funding is +0.0071% (7-day average +0.0054%) — still positive but not bullish; 24h liquidations were short $61.43M vs long $21.63M (total $83.06M, above the 7-day average of $41.08M); and the Coinbase premium is −0.1361 (7-day average −0.0964), showing weak US spot demand. It flagged headline CPI at 3.68% (prior 3.91%) as a risk. This brief is from Jan 1, 18:02 KST, before the Iran-strike report (06:50 KST).",
   "plain": "A neutral diagnosis: direction is not settled yet. Funding is positive while US spot trades at a discount — mixed signals."
  },
  {
   "cls": "neu",
   "tag": "Neutral · 2027 outlook $60K–$100K",
   "date": "2027-01-01",
   "handle": "@Tesla_Optimus_K",
   "role": "",
   "summary": "A roundup of 2027 bitcoin outlooks by Korean X account @Tesla_Optimus_K. Per CoinMarketCap, bitcoin fell about 43% from Jan 1 to Dec 30, 2026 (ether −46%, solana −51%, XRP −58%), and overseas institutions and firms see 2027 anywhere between $60,000 and $100,000. DigitalX's Minseung Kim said “last year rate expectations plus external shocks — tariffs, war, AI — drove the decline; rates and AI are the key variables again this year,” and that “the speculative cycle is over and money will crowd only into those with real revenue models.” The US stablecoin rule (GENIUS Act) takes effect on Jan 18 and Korea's digital-asset framework bill is one to watch; the industry sees stablecoins and AI-agent payments as the growth axis.",
   "plain": "Forecasts for 2027 range from $60K to $100K, but the point is that rates, AI and regulation matter more than the price number this year."
  },
  {
   "cls": "def",
   "tag": "Defensive · XWIN index 37/100",
   "date": "2027-01-02",
   "handle": "@xwincapital",
   "role": "",
   "summary": "The XWIN CAPITAL INDEX (2027-01-02) is 37/100, down 2 points from 39 a day earlier, still in the ‘mild decline (20–39) · searching for a bottom’ band. ‘Large-holder accumulation and rising buying power continue, while previously dormant coins are becoming active. The focus is whether spot demand can sufficiently absorb the selling pressure.’ Market summary: bitcoin $49,131.84 (+0.09% in 24h), ether $1,620.78 (+2.39%); Dec 31 US spot ETF −$32.4M (IBIT −$6.7M, FBTC −$25.7M) but five sessions +$437.6M; the share of supply idle for 155+ days fell from 79.5% to 70.8%, about 1.75M BTC moving over 30 days; whale holdings rose more than 10% over 30 days in December; ERC-20 stablecoin balances on exchanges rose about $2.6B in 30 days (Binance +$2.9B); adjusted SOPR 0.969 (Dec 29) → 0.989 (Dec 30) → 0.974 (Dec 31); realized loss $796M vs realized profit $192M (4.15×); realized price $49,256, short-term holders $56,594, long-term holders $46,226; Fear &amp; Greed 19; DVOL 56.1.",
   "plain": "37 is still a ‘mild decline’ score, but large holders are buying while long-dormant coins are being sold — buyers and sellers are locked in a tug of war."
  },
  {
   "cls": "def",
   "tag": "Defensive · 2027, the year ‘weak hands’ break",
   "date": "2027-01-01",
   "handle": "@CryptoPatel",
   "role": "",
   "summary": "@CryptoPatel: “2027 will not kill crypto, but it will kill a lot of crypto portfolios.” Looking back at 2026 — bitcoin closed near $49,400 (−43%), about 60% below the $126K top, the first back-to-back annual declines ever, and around $10B stolen made it the worst year in crypto history. His 2027 odds: a break below the $41K low 45%, a new all-time high only 10–15%, a quantum computer actually stealing coins under 1%, but a ‘quantum headline’ causing a 10%+ dump 60%. The drawdown so far is −67% versus −84% in 2018 and −77% in 2022 — “a repeat of 2022 means about $29K, a repeat of 2018 about $20K” — yet “good accumulation years never feel good,” like 2015, 2018 and 2022. He stresses survival rules: buy in parts, no leverage, spread across exchanges.",
   "plain": "A defensive view: the bottom may not be in, so surviving comes first. Yet he notes this could be a year to accumulate in parts."
  }
 ],
 "cross_h": "Short-term views are noise — judge with the long-term indicators",
 "cross_lead": "Today’s X views are <strong>optimistic 20% · neutral 40% · defensive 40%</strong> — defensive and neutral are tied at 40%. Cross-check where we stand on BT Cycle’s three long-term indicators.",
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
   "We sampled the 5 public posts about market direction on X (Twitter) from Jan 1–2, 2027, and classified them as optimistic 1 (20%), neutral·watching 2 (40%), cautious·defensive 2 (40%). With only 5 posts (n=5), there is no statistical representativeness; it is a reference indicator for reading the market mood."
  ],
  [
   "Why did Bitcoin rise or fall today?",
   "Through Jan 1 bitcoin held around $49,000 and even rose to $49,600 overnight. At about 06:50 KST on Jan 2 the New York Post reported that “President Trump is expected to approve new large-scale strikes on Iran,” and bitcoin slid from $49,147 straight to $47,400.8. Over $150M of longs (about $165M across crypto) were liquidated within an hour and more than 60,000 traders were hit. Trump said “nothing is imminent” and the White House has not confirmed, but with US stocks, bonds and oil all closed for New Year's, thin-liquidity bitcoin took the first risk-off hit. The backdrop added the 10-year at 5.20–5.21%, dollar index 107.44, December FOMC minutes signalling more hikes, a −43.6% close for 2026 and the first annual ETF net outflow of −$7.3B. At 07:35 KST it trades near $47,950 (−3.5%). Up: $47,800–48,250 → $49,330–49,830 → $50,170–52,085; down: $47,400 → $47,200 → $46,000–46,500."
  ],
  [
   "Can I decide to trade based on the market pulse alone?",
   "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — bottom similarity (bottom.html), overheat score (peak.html) and halving position (halving.html). This page is not investment advice."
  ],
  [
   "Where can I check the original figures and quotes?",
   "Each view card's ‘View original on X’ button takes you straight to the post. Figures are as shown in public posts as of 2027-01-02 07:40 KST and may change afterwards."
  ]
 ],
 "faq3_html": "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — <a href=\"/en/bottom.html\">bottom similarity</a>, <a href=\"/en/peak.html\">overheat score</a> and <a href=\"/en/halving.html\">halving position</a>. This page is not investment advice.",
 "disc_title": "Investor notice · Sources",
 "disc": "This page is information summarising 5 posts publicly available on X (Twitter) on Jan 1–2, 2027 and is not investment advice nor a recommendation to buy or sell. A sample of n=5 has no statistical representativeness. Open the <strong>View original on X</strong> link on each view card to check the original text and context. Quoted figures are as shown in the original posts and may change afterwards. Crypto assets are high-risk and you can lose your entire principal. <a href=\"/en/about.html#disclaimer\">Full disclaimer</a>",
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
 "foot_bottom_l": "Market pulse sources: 5 public X posts of Jan 1–2, 2027 (original link on each card) · sample n=5",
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
 "desc": "Warum Bitcoin heute stieg oder fiel und wie Anleger gestimmt sind — jeden Morgen in einem Bild und 3 Zeilen einfach erklärt. Optimistisch 20% · Neutral 40% · Defensiv 40%.",
 "keywords": "bitcoin marktpuls, bitcoin stimmung, warum bewegte sich bitcoin heute, X twitter meinungen, bitcoin markttemperatur, Iran Angriffe, Long-Liquidation, Short Squeeze, Liquidationskarte, Spot-ETF, Fear and Greed Index, SOPR, realisierter Preis",
 "author": "Chiyong Kim | Betreiber von BT Cycle",
 "tw_title": "Bitcoin-Marktpuls: Warum Bitcoin heute bewegte | BT Cycle",
 "tw_desc": "Gründe für Bitcoins Anstieg und Rückfall und die Anlegerstimmung, ohne Fachjargon in einem Bild und 3 Zeilen erklärt.",
 "art_headline": "Warum sich Bitcoin heute bewegte — Marktpuls aus 5 X-Stimmen (2027-01-02)",
 "art_desc": "Eine Momentaufnahme der Marktstimmung, die 5 öffentliche X-(Twitter-)Beiträge vom 1.–2. Jan. 2027 in optimistisch, neutral und defensiv teilt — mit heutiger Markttemperatur, Gründen für die Bewegung und den Fluss-Punkten.",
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
 "eyebrow": "Bitcoin Market Pulse · 2027-01-02",
 "h1": "Bitcoin heute: <span class=\"hl\">Warum</span> bewegte er sich?",
 "lead": "Wir haben 5 öffentliche Marktmeinungen gesammelt, die am 1.–2. Jan. 2027 auf X (Twitter) erschienen, und sie in <strong>optimistisch, neutral und defensiv</strong> geteilt. Die Stichprobe ist klein (n=5) — bitte nur als Stimmungsbarometer lesen. Unbekannte Begriffe stehen unten im <a class=\"pulse-term\" href=\"#easy-picture\">Bild-Glossar</a> in einer Zeile erklärt.",
 "stamp1": "Stand 2027-01-02 07:40 KST",
 "stamp2": "Öffentliche X-Posts, Stichprobe n=5",
 "stamp3": "Keine Anlageberatung",
 "gauge_k": "Heutige Markttemperatur",
 "gauge_verdict": "<span class=\"hl\">Defensiv · Neutral je 40%</span> — „Iran-Angriff“-Schlagzeile drückt BTC auf $47.400, $150 M Longs liquidiert",
 "gauge_n": "Stichprobe n=5 · 1.–2. Jan. 2027",
 "gauge_aria": "Marktstimmungs-Thermometer: optimistisch 1 Beitrag 20%, neutral 2 Beiträge 40%, defensiv 2 Beiträge 40% — defensiv und neutral gleichauf bei 40%",
 "gauge_read": "Die Marktstimmen stehen bei <strong>neutral 40% · defensiv 40% · optimistisch 20%</strong>. Bitcoin, das am 31. Dez. bis <strong>$51.657</strong> gesprungen war, schloss das Jahr bei <strong>$49.316 (−43,6%)</strong>, hielt sich am 1. Jan. um <strong>$49.000</strong> und stieg über Nacht sogar auf <strong>$49.600</strong> (07:07 KST). Dann berichtete die New York Post gegen <strong>06:50 KST am 2. Jan.</strong>, dass Präsident Trump neue großangelegte Angriffe auf den Iran genehmigen soll — Bitcoin fiel von $49.147 auf <strong>$47.400,8</strong>. Innerhalb einer Stunde wurden über <strong>$150 M</strong> Longs zwangsliquidiert, mehr als 60.000 Trader traf es. Trump sagte „nichts ist unmittelbar“, das Weiße Haus hat nicht bestätigt; doch weil alle anderen Märkte am Neujahrstag geschlossen waren, traf es Bitcoin zuerst. Um <strong>07:35 KST steht es bei rund $47.950 (−3,5%)</strong>. Optimistisch (20%) stützt sich auf @cryptorovers Zyklus-Tabelle — „<strong>auf ein rotes Jahr folgen drei grüne</strong>“; neutral (40%) auf @CryptoOnchains „<strong>NEUTRAL — Funding noch positiv, US-Spot mit Abschlag</strong>“ und @Tesla_Optimus_Ks Überblick „<strong>Prognosen 2027: $60K–$100K, Zinsen und KI sind die Kernvariablen</strong>“; defensiv (40%) auf @xwincapitals „<strong>XWIN-Index 37/100, leichter Abwärtstrend, Bodensuche</strong>“ und @CryptoPatels „<strong>2027 bricht schwache Hände, kann aber ein Jahr des Bodensammelns sein</strong>“.",
 "l_opt": "Optimistisch",
 "l_neu": "Neutral",
 "l_def": "Defensiv",
 "l_opt_n": "1 Beitrag",
 "l_neu_n": "2 Beiträge",
 "l_def_n": "2 Beiträge",
 "why_h": "Warum stieg und fiel es heute",
 "why_p": "Gründe für den Anstieg · Gründe für den Rückzug · Kapitalfluss — in drei Karten.",
 "up_badge": "↑ Grund für den Anstieg",
 "up_k": "Über Nacht $49.600 berührt · Ether +2,4% · Wale und $2,6 Mrd. Trockenpulver",
 "up_num": "$49,600",
 "up_p": "Am 1. Jan. hielt sich Bitcoin um <strong>$49.000</strong> — $49.131,84 (+0,09% in 24 h) nach XWIN-Zählung — während Ether bei <strong>$1.620,78 (+2,39%)</strong> lag, 2,3 Prozentpunkte stärker als Bitcoin. Über Nacht, vor der Meldung, wurden sogar <strong>$49.600</strong> berührt (@_Investinq, 07:07 KST). Drei Dinge stützten den Kurs. ① <strong>Wal-Akkumulation und Nachfragewende</strong> — die Wal-Bestände stiegen im Dezember über 30 Tage um mehr als 10%, und die 30-Tage-Scheinnachfrage drehte von <strong>−521K BTC</strong> (22. Nov.) auf <strong>+763K BTC</strong> (28. Dez.), ein Plus von rund <strong>1,28 Mio. BTC</strong> (CryptoQuant, XWIN). ② <strong>Trockenpulver auf den Börsen</strong> — in den 30 Tagen bis 31. Dez. stiegen die ERC-20-Stablecoin-Bestände der Börsen um rund <strong>$2,6 Mrd.</strong> (Binance +$2,9 Mrd.). ③ <strong>Die letzte ETF-Woche</strong> — US-<a class=\"pulse-term\" href=\"#pulseGlossary\">Spot-ETFs</a> sahen am 31. Dez. −$32,4 M (IBIT −$6,7 M, FBTC −$25,7 M), doch die fünf Handelstage 24.–31. Dez. summierten sich auf <strong>+$437,6 M</strong> (2026 gesamt −$7,3 Mrd.). Und weil darüber Shorts gestapelt sind (<strong>$558 M, 85%</strong>), könnte schon die Rückeroberung von <strong>$47.800–48.250</strong> einen Short-Squeeze bis <strong>$49.330</strong> auslösen.",
 "down_badge": "↓ Grund für den Rückzug",
 "down_k": "NY Post: „Trump genehmigt Iran-Angriffe“ · $150 M Longs in einer Stunde liquidiert · 10-Jahres-Rendite 5,2% · 2026 −43,6%",
 "down_num": "$47,400",
 "down_p": "Gegen <strong>06:50 KST am 2. Jan.</strong> zitierte die New York Post Quellen: „Präsident Trump soll neue großangelegte Angriffe auf den Iran genehmigen.“ Darauf fiel Bitcoin von <strong>$49.147</strong> direkt auf <strong>$47.400,8</strong> (@MarketDecoder_). Innerhalb einer Stunde wurden über <strong>$150 M</strong> Long-Positionen zwangsliquidiert (rund $165 M im gesamten Krypto-Markt), mehr als 60.000 Trader traf es, die größte Einzelliquidation war $9,6 M bei Binance. Trump sagte „nichts ist unmittelbar“, das Weiße Haus hat nicht bestätigt — es ist also eine Meldung. Doch weil US-Aktien, Anleihen und Ölfutures am Neujahrstag geschlossen waren, traf es den dünn gehandelten Bitcoin zuerst. Auch das Umfeld war schwer: US-10-Jahres-Rendite <strong>5,20–5,21%</strong>, Dollar-Index <strong>107,44</strong>, ein Dezember-FOMC-Protokoll mit Signal für weitere Zinserhöhungen, Brent $90,33 (+7,1%) und WTI $80,87 (+5,9%), Bitcoin 2026 mit <strong>−43,6%</strong> ($87.498 → $49.316; Januar-Hoch $96.955, Dezember-Tief $43.021) und der erste jährliche Nettoabfluss bei US-Spot-ETFs von <strong>−$7,3 Mrd.</strong> Um <strong>07:35 KST</strong> steht Bitcoin bei <strong>rund $47.950 (−3,5%)</strong>, auf Upbit bei 64.930.000 Won (−2,72%).",
 "flow_badge": "⇄ Kapitalfluss",
 "flow_k": "85% der Liquidationskarte sind Shorts darüber ($558 M) · Cluster $50.170–52.085 · Open Interest (3 Börsen) $10,8 Mrd. (−3,9%)",
 "flow_num": "$558M",
 "flow_p": "Die <a class=\"pulse-term\" href=\"#pulseGlossary\">Liquidationskarte</a> hat wieder gedreht. Nachdem der Sweep auf <strong>$47.400</strong> um 06:52 KST die nächsten Longs abgeräumt hat, liegen <strong>85%</strong> der nahen Liquidationen in Shorts über dem Kurs (<strong>$558 M</strong>) gegenüber <strong>$97 M</strong> (15%) Longs darunter; der dickste Short-Cluster liegt bei <strong>$50.170–52.085</strong> (@MarketDecoder_). Der kurzfristige RSI liegt bei 20–24, also überverkauft. Die Rückeroberung von <strong>$47.800–48.250</strong> (5-Minuten-Durchschnitte) öffnet Raum für einen Squeeze bis <strong>$49.330</strong> und darüber; fällt <strong>$47.400</strong>, folgen $47.200 und dann <strong>$46.000–46.500</strong> (um die 20-Tage-Linie). Die Derivate-Hitze ist raus: laut XWIN liegt das Bitcoin-<a class=\"pulse-term\" href=\"#pulseGlossary\">Open Interest</a> der drei großen Börsen bei <strong>$10,8 Mrd. (−3,9%)</strong>, die <a class=\"pulse-term\" href=\"#pulseGlossary\">Finanzierungsrate</a> bei <strong>−0,0006%/8 h</strong>, die 24-h-Liquidationen schrumpften auf rund $37,36 M (koreanische Briefings: Funding +0,0039%, Binance-Longs 66%). Das CryptoQuant-Daily (1. Jan., 18:02 KST) war <strong>NEUTRAL</strong>: Funding +0,0071% (7-Tage-Schnitt +0,0054%), Coinbase-Prämie −0,1361 (7-Tage-Schnitt −0,0964). Langfristig: adjustierter <a class=\"pulse-term\" href=\"#pulseGlossary\">SOPR</a> 0,969 (29. Dez.) → 0,989 (30. Dez.) → <strong>0,974</strong> (31. Dez.); realisierter Verlust am 31. Dez. $796 M gegen realisierten Gewinn $192 M (4,15×); <a class=\"pulse-term\" href=\"#pulseGlossary\">Realisierter Preis</a> <strong>$49.256</strong> (Kurzzeit-Halter $56.594, Langzeit-Halter $46.226); Börsenreserven 1,145 Mio. BTC (+14.793 BTC Nettozufluss in 30 Tagen); 7-Tage-<a class=\"pulse-term\" href=\"#pulseGlossary\">Spot-CVD</a> −$72,79 M gegen Futures-CVD +$1,63 Mrd. Fear &amp; Greed 19, DVOL 56,1. Nächste Schritte: US-Markt und ETF-Flüsse wieder ab 4. Jan. → ISM und JOLTS 5. Jan. → Arbeitsmarkt 8. Jan. → CPI 13. Jan. → FOMC 26.–27. Jan.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "Heutige Bild-Erklärung — ganz einfach",
 "easy_p": "Die schwierigen Zahlen kurz beiseitelegen und zuerst <strong>ein Bild + einfache Worte</strong> ansehen.",
 "easy_badge": "Bildstand 2027-01-02 07:40 KST",
 "infog": {
  "kicker": "Bitcoin einfach erklärt",
  "title": "Erster Handelstag 2027 — „Iran-Angriff“-Meldung: $49.000 → $47.400, $150 M Longs liquidiert",
  "sub": "Während alle Märkte am Neujahrstag geschlossen waren, drückte eine Meldung der New York Post Bitcoin auf $47.400, bevor es auf $47.950 zurückkam — heute in drei einfachen Zahlen.",
  "b1_h": "1. Kurs: $49.600 über Nacht → $47.400 → rund $47.950",
  "b1_note": "Am 1. Jan. hielt es sich um $49.000, dann drückte die Meldung „Trump genehmigt Iran-Angriffe“ gegen 06:50 KST den Kurs direkt von $49.147 auf $47.400,8. Jetzt rund $47.950 (−3,5%).",
  "lad_high_e": "↑ Decke (Nachthoch)",
  "lad_high_v": "$49,600",
  "lad_now_e": "● Jetzt (07:35 KST)",
  "lad_now_v": "rund $47,950",
  "lad_low_e": "↓ Boden (Sweep direkt nach der Meldung)",
  "lad_low_v": "$47,400",
  "b1_aria": "Decke 49.600 Dollar · jetzt rund 47.950 Dollar · Boden 47.400 Dollar",
  "b1_key": "Kernpunkt: Werden $47.800–48.250 zurückerobert, können die Shorts darüber bis $49.330 gesqueezt werden; fällt $47.400, folgen $47.200 und dann $46.000–46.500. Kein Angriff ist bestätigt (Trump: „nichts unmittelbar“; Weißes Haus unbestätigt).",
  "b2_h": "2. Fluss: 85% der Liquidationskarte sind Shorts darüber — $558 M",
  "b2_note": "In einer Stunde wurden über $150 M Longs zwangsliquidiert (60.000+ Trader; größte Einzelliquidation $9,6 M bei Binance). Jetzt liegen 85% der nahen Liquidationen ($558 M) in Shorts darüber, am dicksten bei $50.170–52.085.",
  "m_have": "Shorts darüber $558 M (85%)",
  "m_gap": "Longs darunter $97 M (15%)",
  "m_have_w": "85%",
  "m_gap_w": "15%",
  "m_aria": "Liquidationskarte: Shorts darüber $558 M (85%), Longs darunter $97 M (15%) — dickster Short-Cluster $50.170–52.085",
  "cap_left": "↑ Short-Liquidationen (darüber · $50.170–52.085)",
  "cap_right": "↓ Long-Liquidationen (darunter · $97 M)",
  "b3_h": "3. Geld: ETF 31. Dez. −$32,4 M — fünf Tage +$440 M, 2026 −$7,3 Mrd.",
  "b3_note": "US-Spot-ETFs sahen am 31. Dez. −$32,4 M (IBIT −$6,7 M, FBTC −$25,7 M), doch die fünf Handelstage 24.–31. Dez. brachten +$437,6 M, und 2026 gesamt −$7,3 Mrd. — der erste jährliche Nettoabfluss.",
  "d_plus_e": "Letzte 5 ETF-Handelstage (24.–31. Dez.)",
  "d_plus_v": "+$437,6 M",
  "d_minus_e": "ETF gesamt 2026 (erstes Abflussjahr)",
  "d_minus_v": "−$7,3 Mrd.",
  "d_aria": "Spot-ETF 24.–31. Dez. +437,6 M Dollar · 2026 gesamt −7,3 Mrd. Dollar",
  "b4_h": "So liest man das jetzt",
  "c1_t": "Oben: $47.800–48.250 → $49.330–49.830 → $50.170–52.085",
  "c1_d": "Schon die Rückeroberung von $47.800–48.250 (5-Minuten-Linie) kann Short-Eindeckung bis $49.330+ auslösen. $49.330–50.000 ist die Zone, wo Shorts und Verkaufsorders überlappen.",
  "c2_t": "Unten: $47.400 → $47.200 → $46.000–46.500",
  "c2_d": "Bricht $47.400, ist $47.200 der erste Magnet, darunter liegt das Sicherheitsnetz um die 20-Tage-Linie bei $46.000–46.500.",
  "c3_t": "Nächste Termine: 4. Jan. US-Markt & ETF wieder offen → 5. Jan. ISM·JOLTS → 8. Jan. Arbeitsmarkt → 13. Jan. CPI → 26.–27. Jan. FOMC",
  "c3_d": "Wegen des Feiertags laufen ETF-, Aktien- und Öldaten erst ab Montag, 4. Jan., wieder. Bis dahin kann dünne Liquidität auf eine einzelne Schlagzeile heftig schwanken.",
  "foot": "Bild-Glossar · Keine Anlageberatung · Stand 2027-01-02 07:40 KST"
 },
 "figcap": "Abbildung 1. Erster Handelstag 2027 — $49.600 über Nacht → $47.400 direkt nach der Meldung → <strong>rund $47.950 (−3,5%) um 07:35 KST</strong> · Liquidationskarte Shorts darüber <strong>$558 M (85%)</strong> vs. Longs darunter <strong>$97 M</strong> · ETFs 31. Dez. <strong>−$32,4 M</strong> · fünf Tage <strong>+$437,6 M</strong> · 2026 <strong>−$7,3 Mrd.</strong> Zahlen nach Stand 2027-01-02 07:40 KST.",
 "sum_k": "3-Sekunden-Zusammenfassung",
 "sum1_b": "1. Jan. um $49.000 → $49.600 über Nacht → 06:50 KST „Iran-Angriff“-Meldung bringt $47.400,8 → jetzt rund $47.950 (−3,5%). $150 M Longs in einer Stunde liquidiert.",
 "sum1_s": "Trump: „nichts unmittelbar“; Weißes Haus unbestätigt. Kein Angriff hat stattgefunden — ein durch Schlagzeilen ausgelöster Absturz in dünner Feiertagsliquidität.",
 "sum2_b": "85% der Liquidationskarte sind jetzt Shorts darüber ($558 M) — Cluster $50.170–52.085. Nur $97 M Longs darunter.",
 "sum2_s": "$47.800–48.250 zurückerobern ist das erste Tor für eine Erholung. Bricht $47.400: $47.200, dann $46.000–46.500.",
 "sum3_b": "10-Jahres-Rendite 5,20%, Dollar-Index 107,44, Dezember-FOMC deutet weitere Erhöhungen an, 2026 −43,6%. Fear &amp; Greed 19.",
 "sum3_s": "ETF 31. Dez. −$32,4 M; 2026 −$7,3 Mrd., erster Jahresabfluss. US-Markt & ETF ab 4. Jan., Arbeitsmarkt 8. Jan., CPI 13. Jan., FOMC 26.–27. Jan.",
 "gloss_title": "Schwierige Begriffe, in einer Zeile einfach",
 "gloss": [
  [
   "Liquidation (Zwangsliquidation)",
   "Wenn ein gehebelter Trader den Verlust nicht tragen kann, schließt die Börse die Position zwangsweise. Heute Nacht wurden über $150 M Longs (Wetten auf steigende Kurse) liquidiert"
  ],
  [
   "Short Squeeze",
   "Wenn Verkäufer mit geliehenem Geld (Shorts) bei steigendem Kurs zwangsweise zurückkaufen müssen. $558 M Shorts darüber sind der Treibstoff für den nächsten Squeeze"
  ],
  [
   "Liquidationskarte",
   "Eine Karte der Kurse, bei denen gehebelte Trader zwangsweise verkaufen oder zurückkaufen müssen. Der Kurs wird magisch dorthin gezogen"
  ],
  [
   "Long / Short (Hebel)",
   "Long = Wette auf steigende, Short = Wette auf fallende Kurse. Bei 10× Hebel reicht eine 10%-Bewegung gegen dich und die Margin ist weg"
  ],
  [
   "Spot-ETF",
   "Ein Bitcoin-Produkt, das man im Depot kauft. Nettozufluss = Geld kommt rein, Nettoabfluss = Geld geht raus"
  ],
  [
   "Finanzierungsrate / Open Interest",
   "Die Gebühr, die Longs und Shorts im Future einander zahlen (positiv = Longs zahlen), und die Zahl offener Future-Kontrakte. Heute Funding +0,0039%, Open Interest der 3 Börsen $10,8 Mrd. (−3,9%)"
  ],
  [
   "Realisierter Preis",
   "Der durchschnittliche Kaufpreis aller Bitcoin. Darüber sind die meisten im Gewinn, darunter im Verlust (heute rund $49.256)"
  ],
  [
   "Fear-&-Greed-Index (19)",
   "Ein 0–100-Maß für die Marktstimmung. 19 ist „extreme Angst“ — sehr verängstigt (gleiches Niveau wie gestern)"
  ],
  [
   "SOPR (0,974)",
   "Ob Coins teurer verkauft wurden, als sie gekostet haben. Unter 1 wird mehr mit Verlust verkauft (31. Dez.: realisierter Verlust $796 M vs. Gewinn $192 M)"
  ],
  [
   "Spot-CVD / Futures-CVD",
   "Der kumulierte Unterschied zwischen Käufen und Verkäufen. Über 7 Tage Spot −$72,79 M (mehr Verkäufe) vs. Futures +$1,63 Mrd. (mehr Käufe) — sie widersprechen sich"
  ],
  [
   "MVRV / Realized Cap",
   "Marktkapitalisierung ÷ On-Chain-Durchschnittskosten (heute um 1,0). Die Realized Cap bewertet jede Coin zum Preis ihrer letzten Bewegung; 2026 fiel sie von $1,121 Bio. auf $994,6 Mrd. (−11,3%)"
  ],
  [
   "Kimchi-Prämie",
   "Wie viel teurer koreanische Börsen als das Ausland sind. Heute handelt Upbit bei 64.930.000 Won, rund +2,28% über dem Ausland"
  ],
  [
   "DVOL (Volatilitätsindex)",
   "Die Erwartung des Optionsmarkts, wie stark Bitcoin in 30 Tagen schwankt (56,1) — höher als in rund 89% des letzten Jahres"
  ],
  [
   "Scheinnachfrage (Apparent Demand)",
   "Ein Maß, das über die Neuausgabe hinaus angesammelte Coins als „neue Nachfrage“ wertet. Die 30-Tage-Nachfrage drehte von −521K BTC (22. Nov.) auf +763K BTC (28. Dez.)"
  ]
 ],
 "views_h": "5 Stimmen von Personen und Institutionen",
 "views_p": "Kernpunkte öffentlicher X-Beiträge vom 1.–2. Jan. 2027 — öffnen Sie auf jeder Karte <strong>Original auf X ansehen</strong>, um direkt zu prüfen.",
 "views_badge": "n=5 Stichprobe",
 "plain": "Einfach gesagt",
 "src": "Original auf X ansehen ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimistisch · Zyklustabelle: „drei grüne Jahre nach einem roten“",
   "date": "2027-01-02",
   "handle": "@cryptorover",
   "role": "",
   "summary": "„Bitcoin-Zyklen wiederholen sich“: 2014 rot → 2015, 2016, 2017 grün; 2018 rot → 2019, 2020, 2021 grün; 2022 rot → 2023, 2024, 2025 grün — und dann „2026 rot → 2027, 2028, 2029 grün?“ mit Fragezeichen. Am selben Tag schrieb er: „Wale kaufen die Quantenangst wie absolute Verrückte — die Kleinen verkaufen in Panik, die größten Wallets machen das Gegenteil“, und „der Bitcoin-Short-Squeeze 2027 wird unvergessen bleiben“. Ein Haken: Die Tabelle markiert 2025 grün, doch Zählungen zeigen, dass 2025 leicht negativ schloss (rund −6%) — ob das Muster wieder greift, bleibt abzuwarten.",
   "plain": "Optimismus auf Basis des alten Musters „rotes Jahr, dann drei grüne“ und der Beobachtung „Wale kaufen Angst“. Doch die Tabelle markiert 2025 grün — Vorsicht ist angebracht."
  },
  {
   "cls": "neu",
   "tag": "Neutral · CryptoQuant-Daily „NEUTRAL“",
   "date": "2027-01-01",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "Das Bitcoin-Daily von @CryptoOnchain (CryptoQuant-Umfeld) vom 1. Jan. lautet „NEUTRAL“. Die Finanzierungsrate liegt bei +0,0071% (7-Tage-Schnitt +0,0054%) — noch positiv, aber nicht bullish; die 24-h-Liquidationen waren Short $61,43 M gegen Long $21,63 M (gesamt $83,06 M, über dem 7-Tage-Schnitt von $41,08 M); die Coinbase-Prämie ist −0,1361 (7-Tage-Schnitt −0,0964), also schwache US-Spot-Nachfrage. Als Risiko nannte es die Headline-CPI von 3,68% (zuvor 3,91%). Dieses Briefing ist vom 1. Jan., 18:02 KST — vor der Iran-Meldung (06:50 KST).",
   "plain": "Neutrale Diagnose: Die Richtung ist noch offen. Funding positiv, aber US-Spot mit Abschlag — gemischte Signale."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Ausblick 2027: $60K–$100K",
   "date": "2027-01-01",
   "handle": "@Tesla_Optimus_K",
   "role": "",
   "summary": "Ein Überblick über die Bitcoin-Ausblicke 2027 vom koreanischen X-Account @Tesla_Optimus_K. Laut CoinMarketCap fiel Bitcoin vom 1. Jan. bis 30. Dez. 2026 um rund 43% (Ether −46%, Solana −51%, XRP −58%), und ausländische Institute und Firmen sehen 2027 zwischen $60.000 und $100.000. DigitalX-Chef Minseung Kim sagte: „Letztes Jahr trieben Zinserwartungen plus externe Schocks — Zölle, Krieg, KI — den Rückgang; auch dieses Jahr sind Zinsen und KI die Kernvariablen“, und „der Spekulationszyklus ist vorbei, Geld strömt nur noch zu denen mit echten Erlösmodellen“. Die US-Stablecoin-Regel (GENIUS Act) tritt am 18. Jan. in Kraft, Koreas Digital-Asset-Rahmengesetz steht auf der Watchlist; die Branche sieht Stablecoins und KI-Agenten-Zahlungen als Wachstumsachse.",
   "plain": "Die Prognosen für 2027 reichen von $60K bis $100K — wichtiger als die Zahl sind in diesem Jahr Zinsen, KI und Regulierung."
  },
  {
   "cls": "def",
   "tag": "Defensiv · XWIN-Index 37/100",
   "date": "2027-01-02",
   "handle": "@xwincapital",
   "role": "",
   "summary": "Der XWIN CAPITAL INDEX (2027-01-02) steht bei 37/100, 2 Punkte unter dem Vortag (39), weiter im Band „leichter Abwärtstrend (20–39) · Bodensuche“. „Akkumulation großer Halter und steigende Kaufkraft laufen weiter, während zuvor ruhende Coins aktiv werden. Entscheidend ist, ob die Spot-Nachfrage den Verkaufsdruck ausreichend aufnehmen kann.“ Marktzusammenfassung: Bitcoin $49.131,84 (+0,09% in 24 h), Ether $1.620,78 (+2,39%); US-Spot-ETF am 31. Dez. −$32,4 M (IBIT −$6,7 M, FBTC −$25,7 M), fünf Handelstage +$437,6 M; der Anteil der über 155 Tage bewegungslosen Coins fiel von 79,5% auf 70,8% — rund 1,75 Mio. BTC bewegten sich in 30 Tagen; Wal-Bestände im Dezember über 30 Tage +10% oder mehr; ERC-20-Stablecoin-Bestände der Börsen in 30 Tagen +rund $2,6 Mrd. (Binance +$2,9 Mrd.); adjustierter SOPR 0,969 (29. Dez.) → 0,989 (30. Dez.) → 0,974 (31. Dez.); realisierter Verlust $796 M vs. Gewinn $192 M (4,15×); realisierter Preis $49.256, Kurzzeit-Halter $56.594, Langzeit-Halter $46.226; Fear &amp; Greed 19; DVOL 56,1.",
   "plain": "37 ist noch ein „leichter Abwärtstrend“, aber große Halter kaufen, während lange ruhende Coins verkauft werden — Käufer und Verkäufer liefern sich ein Tauziehen."
  },
  {
   "cls": "def",
   "tag": "Defensiv · 2027, das Jahr, in dem „schwache Hände“ brechen",
   "date": "2027-01-01",
   "handle": "@CryptoPatel",
   "role": "",
   "summary": "@CryptoPatel: „2027 wird Krypto nicht töten, aber viele Krypto-Portfolios.“ Der Rückblick auf 2026: Bitcoin schloss nahe $49.400 (−43%), rund 60% unter dem $126K-Hoch, erstmals zwei Jahresverluste in Folge, und rund $10 Mrd. gestohlen — das schlechteste Jahr der Krypto-Geschichte. Seine Wahrscheinlichkeiten für 2027: Bruch unter das $41K-Tief 45%, neues Allzeithoch nur 10–15%, ein Quantencomputer, der tatsächlich Coins stiehlt, unter 1%, aber eine „Quanten-Schlagzeile“, die einen Absturz von 10%+ auslöst, 60%. Der bisherige Drawdown liegt bei −67% gegenüber −84% (2018) und −77% (2022) — „eine Wiederholung von 2022 bedeutet rund $29K, von 2018 rund $20K“ — doch „gute Akkumulationsjahre fühlen sich nie gut an“, wie 2015, 2018 und 2022. Er betont Überlebensregeln: in Teilen kaufen, kein Hebel, über Börsen streuen.",
   "plain": "Defensive Sicht: Der Boden ist vielleicht noch nicht da, also kommt Überleben zuerst. Doch er sieht darin auch ein Jahr, in dem man in Teilen akkumulieren kann."
  }
 ],
 "cross_h": "Kurzfristige Stimmen sind Lärm — urteilen Sie mit den Langfrist-Indikatoren",
 "cross_lead": "Die heutigen X-Stimmen sind <strong>optimistisch 20% · neutral 40% · defensiv 40%</strong> — defensiv und neutral gleichauf bei 40%. Prüfen Sie unsere Position mit den drei Langfrist-Indikatoren von BT Cycle.",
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
   "Wir haben die 5 öffentlichen Beiträge zur Marktrichtung auf X (Twitter) vom 1.–2. Jan. 2027 als Stichprobe genommen und als optimistisch 1 (20%), neutral·abwartend 2 (40%), vorsichtig·defensiv 2 (40%) eingestuft. Bei nur 5 Beiträgen (n=5) gibt es keine statistische Repräsentativität; es ist ein Referenzindikator für die Marktstimmung."
  ],
  [
   "Warum stieg oder fiel Bitcoin heute?",
   "Am 1. Jan. hielt sich Bitcoin um $49.000 und stieg über Nacht sogar auf $49.600. Gegen 06:50 KST am 2. Jan. berichtete die New York Post, dass „Präsident Trump neue großangelegte Angriffe auf den Iran genehmigen soll“, und Bitcoin fiel von $49.147 direkt auf $47.400,8. Innerhalb einer Stunde wurden über $150 M Longs (rund $165 M im gesamten Krypto-Markt) liquidiert, mehr als 60.000 Trader traf es. Trump sagte „nichts ist unmittelbar“, das Weiße Haus hat nicht bestätigt — doch weil US-Aktien, Anleihen und Öl am Neujahrstag geschlossen waren, traf es den dünn gehandelten Bitcoin zuerst. Dazu kamen die 10-Jahres-Rendite mit 5,20–5,21%, der Dollar-Index mit 107,44, das Dezember-FOMC-Protokoll mit Signal für weitere Erhöhungen, der −43,6%-Jahresschluss 2026 und der erste jährliche ETF-Nettoabfluss von −$7,3 Mrd. Um 07:35 KST steht Bitcoin bei rund $47.950 (−3,5%). Oben: $47.800–48.250 → $49.330–49.830 → $50.170–52.085; unten: $47.400 → $47.200 → $46.000–46.500."
  ],
  [
   "Kann ich allein anhand des Marktpulses handeln?",
   "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist Referenzmaterial. Prüfen Sie Ihre eigentliche Entscheidung zusammen mit den Langfrist-Indikatoren von BT Cycle — Bodensimilarität (bottom.html), Überhitzungsscore (peak.html) und Halving-Position (halving.html). Diese Seite ist keine Anlageberatung."
  ],
  [
   "Wo kann ich die zitierten Zahlen und Aussagen im Original prüfen?",
   "Die Schaltfläche „Original auf X ansehen“ auf jeder Karte führt direkt zum Beitrag. Die Zahlen entsprechen den öffentlichen Beiträgen nach Stand 2027-01-02 07:40 KST und können sich danach ändern."
  ]
 ],
 "faq3_html": "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche Entscheidung mit den Langfrist-Indikatoren von BT Cycle — <a href=\"/de/bottom.html\">Bodenähnlichkeit</a>, <a href=\"/de/peak.html\">Überhitzungs-Score</a>, <a href=\"/de/halving.html\">Halving-Position</a> — gegenprüfen. Diese Seite ist keine Anlageberatung.",
 "disc_title": "Anlegerhinweis · Quellenangabe",
 "disc": "Diese Seite fasst 5 Beiträge zusammen, die am 1.–2. Jan. 2027 öffentlich auf X (Twitter) erschienen, und ist keine Anlageberatung und keine Kauf- oder Verkaufsempfehlung. Eine Stichprobe von n=5 ist nicht statistisch repräsentativ. Öffnen Sie den Link <strong>Original auf X ansehen</strong> auf jeder Karte, um Originaltext und Kontext zu prüfen. Zitierte Zahlen entsprechen den Originalbeiträgen und können sich ändern. Krypto-Assets sind hochriskant und ein Totalverlust ist möglich. <a href=\"/de/about.html#disclaimer\">Vollständiger Haftungsausschluss</a>",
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
 "foot_bottom_l": "Marktpuls-Quellen: 5 öffentliche X-Posts vom 1.–2. Jan. 2027 (Originallink auf jeder Karte) · Stichprobe n=5",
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
 "keywords": "ビットコイン 市場パルス, ビットコイン 心理, 今日ビットコイン なぜ, X ツイッター 見方, ビットコイン 市場温度, イラン 攻撃, ロング清算, ショートスクイズ, 清算マップ, 現物ETF, 恐怖貪欲指数, SOPR, 実現価格",
 "author": "Chiyong Kim | BT Cycle 運営者",
 "tw_title": "ビットコイン市場パルス：今日なぜ動いた？ | BT Cycle",
 "tw_desc": "ビットコイン上昇・下落の理由と投資家心理を、むずかしい言葉なしで図と3行でやさしく見る毎朝のブリーフィングです。",
 "art_headline": "今日ビットコインはなぜ動いたか — Xの見方5件で読む市場パルス（2027-01-02）",
 "art_desc": "2027年1月1日〜2日にX（ツイッター）で公開された見方5件を楽観・中立・防御に分け、今日の市場温度と上下した理由、需給ポイントをまとめた市場心理スナップショット。",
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
 "eyebrow": "Bitcoin Market Pulse · 2027-01-02",
 "h1": "今日のビットコイン、<span class=\"hl\">なぜ</span>動いた？",
 "lead": "X（ツイッター）に2027-01-01〜2027-01-02に公開された市場の見方5件を集め、<strong>楽観・中立・防御</strong>に分けました。標本が小さい（n=5）ので、雰囲気を読む参考にとどめてください。初めての用語は下の<a class=\"pulse-term\" href=\"#easy-picture\">やさしい図の解説</a>で一行にまとめています。",
 "stamp1": "基準 2027-01-02 07:40 KST",
 "stamp2": "X 公開投稿サンプル n=5",
 "stamp3": "投資助言ではありません",
 "gauge_k": "今日の市場温度",
 "gauge_verdict": "<span class=\"hl\">防御・中立 各40%</span> — 「イラン空爆」速報で$47,400、ロング$1.5億清算",
 "gauge_n": "標本 n=5 · 2027-01-01〜2027-01-02",
 "gauge_aria": "市場の見方温度計：楽観1件20%、中立2件40%、防御2件40% — 防御と中立が40%で並ぶ",
 "gauge_read": "市場の見方は<strong>中立40%・防御40%・楽観20%</strong>。12/31に<strong>$51,657</strong>まで跳ねたビットコインは年末を<strong>$49,316（−43.6%）</strong>で終え、1/1は<strong>$49,000</strong>前後で持ちこたえ、夜間には<strong>$49,600</strong>まで上がる場面もありました（07:07 KST）。ところが1/2 <strong>06:50 KST</strong>ごろ、ニューヨーク・ポストがトランプ大統領がイランへの新たな大規模空爆を承認する見通しだと報じると、$49,147から<strong>$47,400.8</strong>まで急落。1時間でロング<strong>$1.5億</strong>以上が強制清算され、6万人を超えるトレーダーが被弾しました。トランプ氏は「差し迫ったものはない」、ホワイトハウスは未確認としていますが、元日休場で他の全市場が閉まっている中、ビットコインが最初にリスクオフを浴びました。<strong>07:35 KST 約$47,950（−3.5%）</strong>です。楽観（20%）は@cryptoroverの「<strong>赤い年の次は3年連続緑</strong>」というサイクル表、中立（40%）は@CryptoOnchainの「<strong>NEUTRAL — ファンディングはまだプラス、米現物はディスカウント</strong>」と@Tesla_Optimus_Kがまとめた「<strong>2027年見通し6万〜10万ドル・金利とAIが変数</strong>」、防御（40%）は@xwincapitalの「<strong>XWIN指数37/100、やや下落・底固め模索</strong>」と@CryptoPatelの「<strong>2027年は弱い手が倒れるが底拾いの年にもなり得る</strong>」に立っています。",
 "l_opt": "楽観",
 "l_neu": "中立",
 "l_def": "防御",
 "l_opt_n": "1件",
 "l_neu_n": "2件",
 "l_def_n": "2件",
 "why_h": "今日なぜ上がった・下がった",
 "why_p": "上がった材料 · 戻された材料 · 需給 — 3枚でまとめました。",
 "up_badge": "↑ 上がった理由",
 "up_k": "夜間に$49,600タッチ · イーサリアム+2.4% · クジラ集積・待機資金$26億",
 "up_num": "$49,600",
 "up_p": "1/1の日中、ビットコインは<strong>$49,000</strong>前後で持ちこたえました。XWIN集計で$49,131.84（24時間+0.09%）、イーサリアムは<strong>$1,620.78（+2.39%）</strong>でビットコインより2.3%ポイント強かったです。夜間（速報前）には一時<strong>$49,600</strong>まで上がりました（@_Investinq、07:07 KST）。支えた材料は三つ。① <strong>クジラの集積と需要の反転</strong> — 12月のクジラ保有量は30日間で10%超増え、30日間の推定需要は11/22の<strong>−52.1万BTC</strong>から12/28には<strong>+76.3万BTC</strong>へ、約<strong>128万BTC</strong>改善しました（CryptoQuant・XWIN）。② <strong>取引所の待機資金</strong> — 12/31までの30日間で取引所のERC-20ステーブルコイン残高が約<strong>$26億</strong>増えました（バイナンス+$29億）。③ <strong>ETFの年末最終週</strong> — 12/31の米<strong>現物ETF</strong>は−$3,240万（IBIT −$670万・FBTC −$2,570万）の純流出でしたが、12/24〜31の5営業日合計は<strong>+$4億3,760万</strong>（2026年通年−$73億）。さらに上にはショートが積み上がっており（<strong>$558M・85%</strong>）、<strong>$47,800〜48,250</strong>を取り戻すだけでも<strong>$49,330</strong>までの買い戻しが出る余地があります。",
 "down_badge": "↓ 戻された理由",
 "down_k": "NYポスト「トランプ氏、イラン空爆を承認へ」 · 1時間でロング$1.5億清算 · 10年債5.2%・2026年−43.6%",
 "down_num": "$47,400",
 "down_p": "1/2 <strong>06:50 KST</strong>ごろ、ニューヨーク・ポストが「トランプ大統領がイランへの新たな大規模空爆を承認する見通し」と消息筋の話として報じると、ビットコインは<strong>$49,147</strong>から一気に<strong>$47,400.8</strong>まで下落しました（@MarketDecoder_）。1時間でロング<strong>$1.5億</strong>超が強制清算され（暗号資産全体で約$1.65億）、6万人超のトレーダーが影響を受け、最大の単一清算はバイナンスの$960万でした。トランプ氏は「差し迫ったものはない」と述べ、ホワイトハウスは確認しておらず報道段階ですが、元日休場で米株式・国債・原油先物がすべて閉まっている中、流動性の薄いビットコインが最初に売られました。背景も重かったです。米10年債利回り<strong>5.20〜5.21%</strong>、ドル指数<strong>107.44</strong>、12月FOMC議事要旨の追加利上げ示唆、ブレント$90.33（+7.1%）・WTI $80.87（+5.9%）の原油高、2026年のビットコイン<strong>−43.6%</strong>（$87,498→$49,316、1月高値$96,955・12月安値$43,021）、米現物ETFの初の年間純流出<strong>−$73億</strong>。<strong>07:35 KST</strong>現在は<strong>約$47,950（−3.5%）</strong>、アップビットは64,930,000ウォン（−2.72%）です。",
 "flow_badge": "⇄ 需給ポイント",
 "flow_k": "清算マップの85%が上方向のショート（$558M） · $50,170〜52,085に密集 · 3取引所の建玉$108億（−3.9%）",
 "flow_num": "$558M",
 "flow_p": "<a class=\"pulse-term\" href=\"#pulseGlossary\">清算マップ</a>がまた反転しました。06:52 KSTの<strong>$47,400</strong>スイープで近くのロングが整理され、近い清算の<strong>85%</strong>が価格の上のショート（<strong>$5億5,800万</strong>）、下のロングは<strong>$9,700万</strong>（15%）です。ショートは<strong>$50,170〜52,085</strong>に最も厚く積まれています（@MarketDecoder_）。短期RSIは20〜24で売られ過ぎです。<strong>$47,800〜48,250</strong>（5分移動平均帯）を取り戻せば$49,330以上までのショートスクイズ余地があり、<strong>$47,400</strong>を割ると$47,200、次に<strong>$46,000〜46,500</strong>（20日線付近）の順です。デリバティブの熱は冷めました。XWIN集計で主要3取引所のビットコイン<a class=\"pulse-term\" href=\"#pulseGlossary\">建玉（未決済契約）</a>は<strong>$108億（−3.9%）</strong>、<a class=\"pulse-term\" href=\"#pulseGlossary\">ファンディングレート</a>は<strong>−0.0006%/8時間</strong>、24時間清算は約$3,736万まで縮小しました（国内ブリーフィング基準ではファンディング+0.0039%、バイナンスのロング66%）。クリプトクアントのデイリー（1/1 18:02 KST）は<strong>NEUTRAL</strong>で、ファンディング+0.0071%（7日平均+0.0054%）、コインベース・プレミアム−0.1361（7日平均−0.0964）でした。長期側は調整<a class=\"pulse-term\" href=\"#pulseGlossary\">SOPR</a>が0.969（12/29）→0.989（12/30）→<strong>0.974</strong>（12/31）、12/31の実現損失$7.96億対実現利益$1.92億（4.15倍）、<a class=\"pulse-term\" href=\"#pulseGlossary\">実現価格</a><strong>$49,256</strong>（短期保有者$56,594・長期保有者$46,226）、取引所準備高114.5万BTC（30日間の純流入+14,793 BTC）、7日間の<a class=\"pulse-term\" href=\"#pulseGlossary\">現物CVD</a>−$7,279万対先物CVD+$16.3億で食い違っています。恐怖・貪欲指数19、DVOL 56.1。次の関門は1/4の米市場・ETF再開 → 1/5 ISM・JOLTS → 1/8 雇用統計 → 1/13 CPI → 1/26〜27 FOMCです。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日のやさしい図解",
 "easy_p": "難しい数字はいったん脇に置いて、<strong>図1枚＋やさしい言葉</strong>で先に見ます。",
 "easy_badge": "図の基準 2027-01-02 07:40 KST",
 "infog": {
  "kicker": "やさしいビットコインの図",
  "title": "2027年最初の取引日 — 「イラン空爆」速報で$49,000 → $47,400、ロング$1.5億清算",
  "sub": "元日休場で全市場が閉まっている間に、ニューヨーク・ポストの速報一本でビットコインが$47,400まで下げ、$47,950に戻った一日 — 今日見る数字3つ。",
  "b1_h": "1. 価格：夜間に$49,600 → $47,400 → 約$47,950",
  "b1_note": "1/1は$49,000前後で持ちこたえていたところ、06:50 KSTごろ「トランプ氏、イラン空爆を承認へ」の速報で$49,147から$47,400.8へ一気に下げました。今は約$47,950（−3.5%）。",
  "lad_high_e": "↑ 天井（夜間高値）",
  "lad_high_v": "$49,600",
  "lad_now_e": "● 今（07:35 KST）",
  "lad_now_v": "約$47,950",
  "lad_low_e": "↓ 底（速報直後のスイープ）",
  "lad_low_v": "$47,400",
  "b1_aria": "天井49,600ドル · 今約47,950ドル · 底47,400ドル",
  "b1_key": "ポイント：$47,800〜48,250を取り戻せば上のショートを巻き込んで$49,330までの余地、$47,400を割ると$47,200 → $46,000〜46,500の順。確認された空爆ではありません（トランプ氏「差し迫っていない」、ホワイトハウス未確認）。",
  "b2_h": "2. 需給：清算マップの85%が上方向のショート — $5.58億",
  "b2_note": "1時間でロング$1.5億超が強制清算（トレーダー6万人超、最大はバイナンス$960万）。今は近い清算の85%が上のショート（$5億5,800万）に積まれており、$50,170〜52,085が最も厚いです。",
  "m_have": "上のショート $558M (85%)",
  "m_gap": "下のロング $97M (15%)",
  "m_have_w": "85%",
  "m_gap_w": "15%",
  "m_aria": "清算マップ：上のショート5億5,800万ドル（85%）、下のロング9,700万ドル（15%）— 最大のショート密集は50,170〜52,085ドル",
  "cap_left": "↑ ショート清算（上 · $50,170〜52,085）",
  "cap_right": "↓ ロング清算（下 · $97M）",
  "b3_h": "3. 資金：12/31 ETF −$32.4M — 5営業日+$4.4億、2026年は−$73億",
  "b3_note": "12/31の米現物ETFは−$3,240万（IBIT −$670万・FBTC −$2,570万）の純流出。ただ12/24〜31の5営業日では+$4億3,760万、2026年通年では−$73億で初の年間純流出です。",
  "d_plus_e": "直近5営業日のETF（12/24〜31）",
  "d_plus_v": "+$437.6M",
  "d_minus_e": "2026年ETF累計（初の純流出年）",
  "d_minus_v": "−$73億",
  "d_aria": "12月24〜31日の現物ETF +4億3,760万ドル · 2026年累計 −73億ドル",
  "b4_h": "だから今は、こう見ればいい",
  "c1_t": "上：$47,800〜48,250 → $49,330〜49,830 → $50,170〜52,085",
  "c1_d": "$47,800〜48,250（5分線）を戻すだけでもショートの買い戻しで$49,330以上があり得ます。$49,330〜50,000はショートと売り注文が重なる帯です。",
  "c2_t": "下：$47,400 → $47,200 → $46,000〜46,500",
  "c2_d": "$47,400を割れば$47,200が最初の磁石、その下は20日線付近の$46,000〜46,500が次の安全網です。",
  "c3_t": "次の予定：1/4 米市場・ETF再開 → 1/5 ISM・JOLTS → 1/8 雇用 → 1/13 CPI → 1/26〜27 FOMC",
  "c3_d": "休場のためETF・株式・原油のデータは1/4（月）から通常集計です。それまでは薄い流動性で見出し一つに大きく振れることがあります。",
  "foot": "やさしい図の解説 · 投資助言ではありません · 2027-01-02 07:40 KST基準"
 },
 "figcap": "図1. 2027年最初の取引日 — 夜間<strong>$49,600</strong> → 速報直後に<strong>$47,400</strong> → <strong>07:35 KST 約$47,950（−3.5%）</strong> · 清算マップの上ショート<strong>$558M（85%）</strong>対 下ロング<strong>$97M</strong> · ETF 12/31 <strong>−$32.4M</strong>・5営業日<strong>+$437.6M</strong>・2026年<strong>−$73億</strong>。数値は2027-01-02 07:40 KST基準です。",
 "sum_k": "3秒まとめ",
 "sum1_b": "1/1 $49,000前後 → 夜間$49,600 → 06:50 KST「イラン空爆」速報で$47,400.8 → 今 約$47,950（−3.5%）。1時間でロング$1.5億清算。",
 "sum1_s": "トランプ氏「差し迫っていない」、ホワイトハウス未確認。確認された空爆ではなく、休場日の薄い流動性が速報で作った急落です。",
 "sum2_b": "清算マップは85%が上方向のショート（$558M）— $50,170〜52,085に密集。下のロングは$97Mだけ。",
 "sum2_s": "$47,800〜48,250の回復が反発の第一関門。$47,400を割れば$47,200 → $46,000〜46,500。",
 "sum3_b": "10年債5.20%、ドル指数107.44、12月FOMCの追加利上げ示唆、2026年−43.6%。恐怖・貪欲19。",
 "sum3_s": "12/31 ETF −$32.4M、2026年−$73億で初の純流出。1/4 米市場・ETF再開、1/8 雇用、1/13 CPI、1/26〜27 FOMC。",
 "gloss_title": "難しい用語を一行でやさしく",
 "gloss": [
  [
   "清算（強制清算）",
   "レバレッジをかけた人が損失に耐えられず、取引所が強制的に注文を決済すること。今朝はロング（上がると賭けた側）$1.5億以上が清算されました"
  ],
  [
   "ショートスクイズ",
   "借りて売った人（ショート）が価格上昇で強制的に買い戻す現象。上のショート$5.58億が次の買い戻しの燃料です"
  ],
  [
   "清算マップ",
   "レバレッジ勢が強制的に売買させられる価格帯の地図。価格はこの帯に磁石のように引かれます"
  ],
  [
   "ロング / ショート（レバレッジ）",
   "ロング＝上がるに賭け、ショート＝下がるに賭け。10倍なら10%逆に動くだけで元本が消えます"
  ],
  [
   "現物ETF",
   "証券口座で買うビットコイン商品。純流入＝お金が入る、純流出＝お金が出ていく"
  ],
  [
   "ファンディングレート / 建玉",
   "先物でロングとショートが払い合う手数料（プラスならロングが支払う）と、まだ閉じていない先物契約の数。今日のファンディング+0.0039%、3取引所の建玉$108億（−3.9%）"
  ],
  [
   "実現価格",
   "全ビットコインの平均取得価格。今の価格がこの上なら大多数が利益、下なら損失圏です（今日は約$49,256）"
  ],
  [
   "恐怖・貪欲指数（19）",
   "0〜100の市場心理の温度計。19は「極度の恐怖」でとても怖がっている状態（昨日と同じ水準）"
  ],
  [
   "SOPR（0.974）",
   "売ったコインが買値より高く売れたかを見る指標。1を下回ると損切りが多い状態（12/31 実現損失$7.96億 vs 実現利益$1.92億）"
  ],
  [
   "現物CVD / 先物CVD",
   "買いと売りの累積差。直近7日は現物−$7,279万（売り優勢）に対し先物+$16.3億（買い優勢）で食い違っています"
  ],
  [
   "MVRV / 実現時価総額",
   "時価総額 ÷ オンチェーン平均取得価格（今日は1.0前後）。実現時価総額は全コインを最後に動いた価格で評価した額で、2026年に$1兆1,210億→$9,946億（−11.3%）へ減りました"
  ],
  [
   "キムチプレミアム",
   "国内取引所の価格が海外より高い度合い。今日はアップビット64,930,000ウォンで海外より約+2.28%高い取引です"
  ],
  [
   "DVOL（変動率指数）",
   "今後30日にビットコインがどれだけ振れるかへのオプション市場の期待（56.1）。過去1年の約89%の期間より高い水準です"
  ],
  [
   "推定需要（Apparent Demand）",
   "採掘量を超えて積み増されたコインを「新規需要」とみる指標。30日需要は11/22 −52万BTCから12/28 +76万BTCへ反転しました"
  ]
 ],
 "views_h": "人物・機関の見方 5",
 "views_p": "2027-01-01〜2027-01-02のX公開投稿の要点 — 各カードの<strong>Xの原文を見る</strong>から直接確認してください。",
 "views_badge": "n=5 サンプル",
 "plain": "やさしく言うと",
 "src": "Xの原文を見る ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "楽観 · サイクル表「赤い年の次は3年連続緑」",
   "date": "2027-01-02",
   "handle": "@cryptorover",
   "role": "",
   "summary": "「ビットコインのサイクルは繰り返す」：2014赤 → 2015・2016・2017緑、2018赤 → 2019・2020・2021緑、2022赤 → 2023・2024・2025緑、そして「2026赤 → 2027・2028・2029緑？」と疑問符を付けた表を投稿しました。同じ日に「クジラは量子への恐怖を狂ったように買っている。個人はパニック売りだが、一番大きな財布は逆をしている」とも、「2027年のショートスクイズは忘れられない」とも書いています。ただしこの表は2025年を緑（上昇）としていますが、実際の2025年は小幅下落（−6%前後）だったとの集計があり、そのまま当てはまるかは見守りが必要です。",
   "plain": "「赤い年の後は3年緑」という過去パターンと「クジラは恐怖を買う」という観察に頼った楽観論です。ただ2025年を緑とした表なので鵜呑みは早いです。"
  },
  {
   "cls": "neu",
   "tag": "中立 · クリプトクアント・デイリー「NEUTRAL」",
   "date": "2027-01-01",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "クリプトクアント系列の@CryptoOnchainによる1/1のビットコイン・デイリーブリーフは「NEUTRAL（中立）」です。ファンディングレート+0.0071%（7日平均+0.0054%）でまだプラス寄りですが楽観ではなく、24時間清算はショート$6,143万対ロング$2,163万でショートが多く（合計$8,306万、7日平均$4,108万を上回る）、コインベース・プレミアムは−0.1361（7日平均−0.0964）で米現物需要が弱いです。リスクとしてヘッドラインCPI 3.68%（前回3.91%）を挙げました。このブリーフはイラン速報（06:50 KST）前、1/1 18:02 KST時点です。",
   "plain": "「まだ方向は決まっていない」という診断です。ファンディングはプラスなのに米現物はディスカウント — 食い違うシグナルです。"
  },
  {
   "cls": "neu",
   "tag": "中立 · 2027年見通し6万〜10万ドル",
   "date": "2027-01-01",
   "handle": "@Tesla_Optimus_K",
   "role": "",
   "summary": "韓国のXアカウント@Tesla_Optimus_Kがまとめた2027年のビットコイン見通しです。コインマーケットキャップ基準で2026年1/1〜12/30にビットコインは約43%下落（イーサリアム−46%、ソラナ−51%、XRP−58%）、海外の機関・企業の今年の見通しは6万ドルから10万ドルに割れました。デジタルエックスの金民勝（キム・ミンソン）センター長は「昨年は金利期待に加え関税・戦争・AIといった外部ショックが下落を主導し、今年も金利とAIが核心変数」「投機サイクルは終わり、実質的な収益モデルがある側にだけ資金が集まる」と述べました。米国は今月18日からステーブルコイン規制（GENIUS法）が施行され、韓国のデジタル資産基本法の立法時期も注目で、業界はステーブルコインとAIエージェント決済を成長軸に挙げています。",
   "plain": "今年の価格見通しは6万〜10万ドルで割れていますが、数字より金利・AI・制度圏への取り込みが重要な一年だという整理です。"
  },
  {
   "cls": "def",
   "tag": "防御 · XWIN指数 37/100",
   "date": "2027-01-02",
   "handle": "@xwincapital",
   "role": "",
   "summary": "XWIN CAPITAL INDEX（2027-01-02）は37/100で、前日の39から2ポイント下がり「やや下落（20〜39）・底固めを模索」の帯です。「大口投資家の蓄積と待機資金の増加が続く一方、長期保有コインの移動が活発化。現物需要が売り圧力を十分に吸収できるかが焦点」としています。市場サマリー：ビットコイン$49,131.84（24時間+0.09%）、イーサリアム$1,620.78（+2.39%）。12/31の米現物ETFは−$3,240万（IBIT −$670万、FBTC −$2,570万）の純流出、直近5営業日合計+$4億3,760万。155日以上動いていない長期保有コインの供給比率は79.5%→70.8%へ30日間で約175万BTC減少。12月のクジラ保有量は30日間で10%超増加、取引所のERC-20ステーブルコイン残高は30日間で約$26億増（バイナンス+$29億）。調整SOPR 0.969（12/29）→0.989（12/30）→0.974（12/31）、実現損失$7.96億対実現利益$1.92億（4.15倍）。実現価格$49,256、短期保有者$56,594、長期保有者$46,226。恐怖・貪欲19、DVOL 56.1。",
   "plain": "37点はまだ「やや下落」の帯ですが、大口は買い、長期保有コインは売られており — 買い手と売り手が力を競う局面という意味です。"
  },
  {
   "cls": "def",
   "tag": "防御 · 「弱い手」が倒れる2027年",
   "date": "2027-01-01",
   "handle": "@CryptoPatel",
   "role": "",
   "summary": "@CryptoPatelは「2027年はクリプトを殺さないが、多くのポートフォリオを殺す」と2026年を振り返りました。ビットコインは約$49,400で終了（−43%）、$126K高値から約60%下、史上初の2年連続下落、業界の被害約$100億で最悪の年でした。2027年の確率見通し：ビットコインが$41Kの安値を割る確率45%、史上最高値更新は10〜15%、量子コンピュータが実際にコインを盗む確率は1%未満ながら「量子ヘッドライン」が10%以上の急落を招く確率は60%。これまでの高値比−67%で2018年（−84%）・2022年（−77%）より浅く、「2022年の再現なら$29K、2018年の再現なら$20K」としつつ、「2015・2018・2022年のように良い集積の年は気分が良くない」として分割買い・レバレッジ禁止・取引所分散などの生存ルールを強調しました。",
   "plain": "まだ底でないかもしれないので「持ちこたえること」が先という防御の見方です。ただし底値圏での分割集積の年になり得るとも見ています。"
  }
 ],
 "cross_h": "短期の見方はノイズ、判断は長期指標と一緒に",
 "cross_lead": "今日のXの見方は<strong>楽観20% · 中立40% · 防御40%</strong>で、防御と中立が40%で並びます。BT Cycleの長期指標3種で今の位置をクロスチェックしてください。",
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
   "市場パルスの楽観・中立・防御の比率はどう計算していますか？",
   "2027-01-01〜2027-01-02にX（ツイッター）で公開された市場方向に関する投稿5件を標本とし、楽観1件（20%）、中立・様子見2件（40%）、慎重・防御2件（40%）に分類しました。標本が5件（n=5）しかなく統計的な代表性はありません。市場の雰囲気を読む参考指標です。"
  ],
  [
   "今日ビットコインが上下した理由は何ですか？",
   "1/1は$49,000前後で持ちこたえ、夜間には$49,600まで上がる場面もありました。1/2 06:50 KSTごろ、ニューヨーク・ポストが「トランプ大統領がイランへの新たな大規模空爆を承認する見通し」と報じると、$49,000台から一気に$47,400.8まで下落。1時間でロング$1.5億超（全体で約$1.65億）が清算され、6万人超のトレーダーが影響を受けました。トランプ氏は「差し迫ったものはない」、ホワイトハウスは未確認としましたが、元日休場で米株式・国債・原油がすべて閉まっていたため、流動性の薄いビットコインが先にリスクオフを浴びました。背景には10年債5.20〜5.21%、ドル指数107.44、12月FOMC議事要旨の追加利上げ示唆、2026年−43.6%での終了、米現物ETFの初の年間純流出−$73億が重なりました。07:35 KSTは約$47,950（−3.5%）。上は$47,800〜48,250 → $49,330〜49,830 → $50,170〜52,085、下は$47,400 → $47,200 → $46,000〜46,500です。"
  ],
  [
   "市場パルスだけを見て売買を判断してもいいですか？",
   "いいえ。市場パルスは短期的な見方とニュース材料を整理した参考資料です。実際の判断はBT Cycleの長期指標である底値類似度（bottom.html）、過熱スコア（peak.html）、半減期の位置（halving.html）と合わせてクロスチェックしてください。このページは投資助言ではありません。"
  ],
  [
   "引用した数値や発言の原文はどこで確認できますか？",
   "各見方カードの「Xの原文を見る」ボタンから該当のX投稿へ直接移動できます。数値は2027-01-02 07:40 KST時点の公開投稿に表示された値で、その後の価格・需給指標は変わり得ます。"
  ]
 ],
 "faq3_html": "いいえ。市場パルスは短期の見方とニュース材料をまとめた参考資料です。実際の判断はBT Cycleの長期指標である<a href=\"/ja/bottom.html\">底値類似度</a>、<a href=\"/ja/peak.html\">過熱スコア</a>、<a href=\"/ja/halving.html\">半減期ポジション</a>と一緒にクロスチェックしてください。このページは投資助言ではありません。",
 "disc_title": "投資上の注意 · 出典表示",
 "disc": "このページは2027-01-01〜2027-01-02にX（ツイッター）で公開された投稿5件を要約した情報提供資料であり、投資助言や売買の勧誘ではありません。標本n=5に統計的な代表性はありません。各カードの<strong>Xの原文を見る</strong>リンクから原文と文脈を直接確認してください。引用した数値は元投稿に表示された値が基準で、以降変わる場合があります。暗号資産は元本全額を失う可能性がある高リスク資産です。<a href=\"/ja/about.html#disclaimer\">全文の免責事項</a>",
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
 "foot_bottom_l": "市場パルスの出典：2027-01-01〜2027-01-02のX公開投稿5件（各カードの原文リンク）· 標本 n=5",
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
 "desc": "Por qué subió o bajó Bitcoin hoy y cómo está el ánimo de los inversores — cada mañana en una imagen y 3 líneas, explicado fácil. Optimista 20% · Neutral 40% · Defensivo 40%.",
 "keywords": "pulso de mercado bitcoin, sentimiento bitcoin, por qué se movió bitcoin hoy, miradas X twitter, temperatura de mercado bitcoin, ataques a Irán, liquidación de largos, short squeeze, mapa de liquidaciones, ETF spot, índice miedo y codicia, SOPR, precio realizado",
 "author": "Chiyong Kim | Operador de BT Cycle",
 "tw_title": "Pulso del mercado de Bitcoin: ¿por qué se movió hoy? | BT Cycle",
 "tw_desc": "Motivos de la subida y bajada de Bitcoin y el sentimiento de los inversores, explicados sin tecnicismos en una imagen y 3 líneas.",
 "art_headline": "Por qué se movió Bitcoin hoy — pulso de mercado con 5 miradas de X (2027-01-02)",
 "art_desc": "Una foto del sentimiento de mercado que divide 5 publicaciones públicas de X (Twitter) del 1 al 2 de enero de 2027 en optimistas, neutrales y defensivas, con la temperatura de mercado, los motivos del movimiento y los puntos de flujo.",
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
 "eyebrow": "Bitcoin Market Pulse · 2027-01-02",
 "h1": "Bitcoin hoy: <span class=\"hl\">¿por qué</span> se movió?",
 "lead": "Reunimos 5 opiniones públicas de mercado publicadas en X (Twitter) del 1 al 2 de enero de 2027 y las dividimos en <strong>optimistas, neutrales y defensivas</strong>. La muestra es pequeña (n=5), así que léalo solo como referencia del ánimo. Los términos desconocidos están explicados en una línea en la <a class=\"pulse-term\" href=\"#easy-picture\">guía de imagen fácil</a> de abajo.",
 "stamp1": "A 2027-01-02 07:40 KST",
 "stamp2": "Publicaciones públicas en X, muestra n=5",
 "stamp3": "No es asesoramiento de inversión",
 "gauge_k": "Temperatura del mercado de hoy",
 "gauge_verdict": "<span class=\"hl\">Defensivo · Neutral 40% cada uno</span> — el titular de ‘ataque a Irán’ lleva a BTC a $47,400 y liquida $150 M en largos",
 "gauge_n": "Muestra n=5 · 1–2 ene 2027",
 "gauge_aria": "Termómetro de miradas: optimista 1 publicación 20%, neutral 2 publicaciones 40%, defensiva 2 publicaciones 40% — defensiva y neutral empatan al 40%",
 "gauge_read": "Las miradas del mercado están en <strong>neutral 40% · defensivo 40% · optimista 20%</strong>. Bitcoin, que el 31 de diciembre había saltado a <strong>$51,657</strong>, cerró el año en <strong>$49,316 (−43.6%)</strong>, se sostuvo el 1 de enero cerca de <strong>$49,000</strong> y llegó a subir de madrugada a <strong>$49,600</strong> (07:07 KST). Pero hacia las <strong>06:50 KST del 2 de enero</strong>, el New York Post informó de que el presidente Trump aprobaría nuevos ataques a gran escala contra Irán, y bitcoin cayó de $49,147 a <strong>$47,400.8</strong>. En una hora se liquidaron a la fuerza más de <strong>$150 M</strong> en largos y más de 60.000 operadores resultaron afectados. Trump dijo que “nada es inminente” y la Casa Blanca no lo ha confirmado; aun así, con todos los demás mercados cerrados por Año Nuevo, bitcoin recibió primero el golpe de aversión al riesgo. A las <strong>07:35 KST cotiza cerca de $47,950 (−3.5%)</strong>. Lo optimista (20%) se apoya en la tabla de ciclos de @cryptorover — ‘<strong>a un año rojo le siguen tres verdes</strong>’; lo neutral (40%) en el ‘<strong>NEUTRAL — financiación aún positiva, spot de EE. UU. con descuento</strong>’ de @CryptoOnchain y en el resumen de @Tesla_Optimus_K ‘<strong>previsiones 2027 de $60K a $100K, con tasas e IA como variables clave</strong>’; lo defensivo (40%) en el ‘<strong>índice XWIN 37/100, caída leve, buscando suelo</strong>’ de @xwincapital y en el ‘<strong>2027 rompe manos débiles, pero puede ser un año de acumular en el suelo</strong>’ de @CryptoPatel.",
 "l_opt": "Optimista",
 "l_neu": "Neutral",
 "l_def": "Defensivo",
 "l_opt_n": "1 publicación",
 "l_neu_n": "2 publicaciones",
 "l_def_n": "2 publicaciones",
 "why_h": "Por qué subió y bajó hoy",
 "why_p": "Lo que lo subió · lo que lo devolvió · el flujo — en tres tarjetas.",
 "up_badge": "↑ Por qué subió",
 "up_k": "Tocó $49,600 de madrugada · éter +2.4% · ballenas y $2.6 mil M de pólvora seca",
 "up_num": "$49,600",
 "up_p": "El 1 de enero bitcoin se mantuvo alrededor de <strong>$49,000</strong> — $49,131.84 (+0.09% en 24 h) según XWIN — mientras el éter estaba en <strong>$1,620.78 (+2.39%)</strong>, 2.3 puntos porcentuales más fuerte que bitcoin. De madrugada, antes del informe, llegó a tocar <strong>$49,600</strong> (@_Investinq, 07:07 KST). Tres cosas lo sostenían. ① <strong>Acumulación de ballenas y giro de la demanda</strong> — las tenencias de ballenas subieron más de 10% en 30 días en diciembre, y la demanda aparente de 30 días pasó de <strong>−521K BTC</strong> (22 nov) a <strong>+763K BTC</strong> (28 dic), unos <strong>1.28 M de BTC</strong> de mejora (CryptoQuant, XWIN). ② <strong>Pólvora seca en los exchanges</strong> — en los 30 días hasta el 31 de diciembre los saldos de stablecoins ERC-20 en exchanges subieron unos <strong>$2.6 mil M</strong> (Binance +$2.9 mil M). ③ <strong>La última semana de los ETF</strong> — los <a class=\"pulse-term\" href=\"#pulseGlossary\">ETF spot</a> de EE. UU. vieron −$32.4 M el 31 de diciembre (IBIT −$6.7 M, FBTC −$25.7 M), pero las cinco sesiones del 24 al 31 de diciembre sumaron <strong>+$437.6 M</strong> (2026 completo −$7.3 mil M). Y con cortos apilados arriba (<strong>$558 M, 85%</strong>), recuperar solo <strong>$47,800–48,250</strong> podría forzar una cobertura de cortos hacia <strong>$49,330</strong>.",
 "down_badge": "↓ Por qué se devolvió",
 "down_k": "NY Post: ‘Trump aprobaría ataques a Irán’ · $150 M en largos liquidados en una hora · bono a 10 años 5.2% · 2026 −43.6%",
 "down_num": "$47,400",
 "down_p": "Hacia las <strong>06:50 KST del 2 de enero</strong>, el New York Post citó fuentes según las cuales “el presidente Trump aprobaría nuevos ataques a gran escala contra Irán”, y bitcoin cayó de <strong>$49,147</strong> directamente a <strong>$47,400.8</strong> (@MarketDecoder_). En una hora se liquidaron a la fuerza más de <strong>$150 M</strong> en posiciones largas (unos $165 M en todo el cripto), más de 60.000 operadores resultaron afectados y la mayor liquidación individual fue de $9.6 M en Binance. Trump dijo que “nada es inminente” y la Casa Blanca no ha confirmado: por ahora es un informe. Pero con las acciones, bonos y futuros de petróleo de EE. UU. cerrados por Año Nuevo, bitcoin, con poca liquidez, recibió el primer golpe. El fondo también pesaba: bono a 10 años en <strong>5.20–5.21%</strong>, índice del dólar en <strong>107.44</strong>, actas del FOMC de diciembre señalando más subidas, Brent en $90.33 (+7.1%) y WTI en $80.87 (+5.9%), bitcoin <strong>−43.6%</strong> en 2026 ($87,498 → $49,316; máximo de enero $96,955, mínimo de diciembre $43,021) y la primera salida neta anual de los ETF spot de EE. UU. de <strong>−$7.3 mil M</strong>. A las <strong>07:35 KST</strong> cotiza en <strong>unos $47,950 (−3.5%)</strong>; en Upbit, 64.930.000 wones (−2.72%).",
 "flow_badge": "⇄ Punto de flujo",
 "flow_k": "85% del mapa de liquidaciones son cortos arriba ($558 M) · agrupados en $50,170–52,085 · interés abierto en 3 exchanges $10.8 mil M (−3.9%)",
 "flow_num": "$558M",
 "flow_p": "El <a class=\"pulse-term\" href=\"#pulseGlossary\">mapa de liquidaciones</a> volvió a darse la vuelta. Tras el barrido de <strong>$47,400</strong> a las 06:52 KST, que limpió los largos más cercanos, el <strong>85%</strong> de las liquidaciones próximas está en cortos por encima del precio (<strong>$558 M</strong>) frente a <strong>$97 M</strong> (15%) de largos debajo; el grupo más denso de cortos está en <strong>$50,170–52,085</strong> (@MarketDecoder_). El RSI de corto plazo está en 20–24, sobrevendido. Recuperar <strong>$47,800–48,250</strong> (medias de 5 minutos) abre un squeeze hacia <strong>$49,330</strong> y más; perder <strong>$47,400</strong> trae $47,200 y luego <strong>$46,000–46,500</strong> (en torno a la línea de 20 días). El calor en derivados bajó: según XWIN, el <a class=\"pulse-term\" href=\"#pulseGlossary\">interés abierto</a> de bitcoin en los tres grandes exchanges es <strong>$10.8 mil M (−3.9%)</strong>, la <a class=\"pulse-term\" href=\"#pulseGlossary\">tasa de financiación</a> <strong>−0.0006%/8 h</strong> y las liquidaciones en 24 h se redujeron a unos $37.36 M (boletines coreanos: financiación +0.0039%, largos en Binance 66%). El diario de CryptoQuant (1 ene, 18:02 KST) fue <strong>NEUTRAL</strong>: financiación +0.0071% (media de 7 días +0.0054%), prima de Coinbase −0.1361 (media de 7 días −0.0964). A largo plazo: <a class=\"pulse-term\" href=\"#pulseGlossary\">SOPR</a> ajustado 0.969 (29 dic) → 0.989 (30 dic) → <strong>0.974</strong> (31 dic); pérdida realizada el 31 dic $796 M frente a ganancia realizada $192 M (4.15×); <a class=\"pulse-term\" href=\"#pulseGlossary\">precio realizado</a> <strong>$49,256</strong> (tenedores de corto plazo $56,594, de largo plazo $46,226); reservas en exchanges 1.145 M BTC (+14,793 BTC de entrada neta en 30 días); <a class=\"pulse-term\" href=\"#pulseGlossary\">CVD spot</a> de 7 días −$72.79 M frente a CVD de futuros +$1.63 mil M. Miedo y Codicia 19, DVOL 56.1. Próximas puertas: mercado de EE. UU. y ETF reabren el 4 de enero → ISM y JOLTS el 5 → empleo el 8 → IPC el 13 → FOMC el 26–27.",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "La guía fácil en imágenes de hoy",
 "easy_p": "Deje los números difíciles por un momento y mire primero <strong>una imagen + palabras sencillas</strong>.",
 "easy_badge": "Imagen a 2027-01-02 07:40 KST",
 "infog": {
  "kicker": "Bitcoin explicado fácil",
  "title": "Primer día de trading de 2027 — el informe de ‘ataque a Irán’ lleva $49,000 → $47,400 y liquida $150 M en largos",
  "sub": "Con todos los mercados cerrados por Año Nuevo, un informe del New York Post llevó a bitcoin a $47,400 antes de volver a $47,950 — hoy en tres números simples.",
  "b1_h": "1. Precio: $49,600 de madrugada → $47,400 → unos $47,950",
  "b1_note": "El 1 de enero se mantuvo cerca de $49,000, y hacia las 06:50 KST el informe ‘Trump aprobaría ataques a Irán’ lo llevó directo de $49,147 a $47,400.8. Ahora unos $47,950 (−3.5%).",
  "lad_high_e": "↑ Techo (máximo de madrugada)",
  "lad_high_v": "$49,600",
  "lad_now_e": "● Ahora (07:35 KST)",
  "lad_now_v": "unos $47,950",
  "lad_low_e": "↓ Suelo (barrido justo tras el informe)",
  "lad_low_v": "$47,400",
  "b1_aria": "Techo 49,600 dólares · ahora unos 47,950 dólares · suelo 47,400 dólares",
  "b1_key": "Punto clave: recuperar $47,800–48,250 abre un squeeze de los cortos de arriba hacia $49,330; perder $47,400 trae $47,200 y luego $46,000–46,500. No hay ataque confirmado (Trump: ‘nada inminente’; Casa Blanca sin confirmar).",
  "b2_h": "2. Flujo: 85% del mapa de liquidaciones son cortos arriba — $558 M",
  "b2_note": "En una hora se liquidaron a la fuerza más de $150 M en largos (60.000+ operadores; la mayor, $9.6 M en Binance). Ahora el 85% de las liquidaciones cercanas ($558 M) está en cortos arriba, más densos en $50,170–52,085.",
  "m_have": "Cortos arriba $558 M (85%)",
  "m_gap": "Largos abajo $97 M (15%)",
  "m_have_w": "85%",
  "m_gap_w": "15%",
  "m_aria": "Mapa de liquidaciones: cortos arriba $558 M (85%), largos abajo $97 M (15%) — grupo más denso de cortos 50,170–52,085",
  "cap_left": "↑ Liquidaciones de cortos (arriba · $50,170–52,085)",
  "cap_right": "↓ Liquidaciones de largos (abajo · $97 M)",
  "b3_h": "3. Dinero: ETF 31 dic −$32.4 M — cinco sesiones +$440 M, 2026 −$7.3 mil M",
  "b3_note": "Los ETF spot de EE. UU. vieron −$32.4 M el 31 de diciembre (IBIT −$6.7 M, FBTC −$25.7 M), pero las cinco sesiones del 24 al 31 de diciembre aún sumaron +$437.6 M, y 2026 completo fue −$7.3 mil M: la primera salida neta anual.",
  "d_plus_e": "Últimas 5 sesiones de ETF (24–31 dic)",
  "d_plus_v": "+$437.6 M",
  "d_minus_e": "ETF 2026 total (primer año de salida)",
  "d_minus_v": "−$7.3 mil M",
  "d_aria": "ETF spot 24–31 dic +437.6 M de dólares · 2026 total −7.3 mil M de dólares",
  "b4_h": "Así se lee ahora",
  "c1_t": "Arriba: $47,800–48,250 → $49,330–49,830 → $50,170–52,085",
  "c1_d": "Solo recuperar $47,800–48,250 (línea de 5 minutos) puede disparar compras de cobertura hasta $49,330+. Entre $49,330 y $50,000 se cruzan cortos y órdenes de venta.",
  "c2_t": "Abajo: $47,400 → $47,200 → $46,000–46,500",
  "c2_d": "Si cede $47,400, $47,200 es el primer imán y debajo está la red de seguridad cerca de la línea de 20 días en $46,000–46,500.",
  "c3_t": "Próximas fechas: 4 ene mercado de EE. UU. y ETF reabren → 5 ene ISM·JOLTS → 8 ene empleo → 13 ene IPC → 26–27 ene FOMC",
  "c3_d": "Por el feriado, los datos de ETF, bolsas y petróleo vuelven desde el lunes 4 de enero. Hasta entonces la poca liquidez puede moverse fuerte con un solo titular.",
  "foot": "Infografía en lenguaje fácil · No es asesoramiento de inversión · A 2027-01-02 07:40 KST"
 },
 "figcap": "Figura 1. Primer día de trading de 2027 — $49,600 de madrugada → $47,400 justo tras el informe → <strong>unos $47,950 (−3.5%) a las 07:35 KST</strong> · mapa de liquidaciones cortos arriba <strong>$558 M (85%)</strong> frente a largos abajo <strong>$97 M</strong> · ETF 31 dic <strong>−$32.4 M</strong> · cinco sesiones <strong>+$437.6 M</strong> · 2026 <strong>−$7.3 mil M</strong>. Cifras a 2027-01-02 07:40 KST.",
 "sum_k": "Resumen en 3 segundos",
 "sum1_b": "1 ene cerca de $49,000 → $49,600 de madrugada → 06:50 KST el informe de ‘ataque a Irán’ lo lleva a $47,400.8 → ahora unos $47,950 (−3.5%). $150 M en largos liquidados en una hora.",
 "sum1_s": "Trump: ‘nada inminente’; Casa Blanca sin confirmar. No hubo ataque: es un desplome por titular con poca liquidez de feriado.",
 "sum2_b": "El 85% del mapa de liquidaciones son ahora cortos arriba ($558 M) — agrupados en $50,170–52,085. Solo $97 M de largos abajo.",
 "sum2_s": "Recuperar $47,800–48,250 es la primera puerta para un rebote. Si cede $47,400: $47,200 y luego $46,000–46,500.",
 "sum3_b": "Bono a 10 años 5.20%, índice del dólar 107.44, FOMC de diciembre apunta a más subidas, 2026 −43.6%. Miedo y Codicia 19.",
 "sum3_s": "ETF 31 dic −$32.4 M; 2026 −$7.3 mil M, primera salida anual. Mercado de EE. UU. y ETF el 4 ene, empleo el 8, IPC el 13, FOMC el 26–27.",
 "gloss_title": "Términos difíciles, en una línea fácil",
 "gloss": [
  [
   "Liquidación (forzada)",
   "Cuando un operador apalancado no puede asumir la pérdida y el exchange cierra su posición por la fuerza. Hoy se liquidaron más de $150 M en largos (apuestas a subir)"
  ],
  [
   "Short squeeze",
   "Cuando quien vendió con dinero prestado (corto) debe recomprar a la fuerza al subir el precio. Los $558 M en cortos de arriba son el combustible del próximo squeeze"
  ],
  [
   "Mapa de liquidaciones",
   "Un mapa de precios donde los apalancados son forzados a vender o recomprar. El precio tiende a ser atraído como un imán hacia esas zonas"
  ],
  [
   "Largo / corto (apalancamiento)",
   "Largo = apuesta a que sube, corto = a que baja. Con 10× de apalancamiento, un 10% en contra borra el margen"
  ],
  [
   "ETF spot",
   "Un producto de bitcoin que se compra en la cuenta de valores. Entrada neta = entra dinero, salida neta = sale dinero"
  ],
  [
   "Tasa de financiación / interés abierto",
   "La comisión que largos y cortos se pagan en futuros (positiva = pagan los largos) y el número de contratos aún abiertos. Hoy financiación +0.0039%, interés abierto en 3 exchanges $10.8 mil M (−3.9%)"
  ],
  [
   "Precio realizado",
   "El precio medio de compra de todo el bitcoin. Por encima la mayoría gana, por debajo pierde (hoy unos $49,256)"
  ],
  [
   "Índice Miedo y Codicia (19)",
   "Un termómetro 0–100 del ánimo. 19 es ‘miedo extremo’ — mucho miedo (mismo nivel que ayer)"
  ],
  [
   "SOPR (0.974)",
   "Si las monedas vendidas se vendieron más caras de lo que costaron. Por debajo de 1 se vende más con pérdida (31 dic pérdida realizada $796 M frente a ganancia $192 M)"
  ],
  [
   "CVD spot / CVD de futuros",
   "La diferencia acumulada entre compras y ventas. En 7 días spot −$72.79 M (más venta) frente a futuros +$1.63 mil M (más compra): no coinciden"
  ],
  [
   "MVRV / capitalización realizada",
   "Capitalización ÷ coste medio on-chain (hoy alrededor de 1.0). La capitalización realizada valora cada moneda a su último precio de movimiento; en 2026 cayó de $1.121 billones a $994.6 mil M (−11.3%)"
  ],
  [
   "Prima kimchi",
   "Cuánto más cara es la bolsa coreana frente al exterior. Hoy Upbit cotiza a 64.930.000 wones, unos +2.28% por encima del exterior"
  ],
  [
   "DVOL (índice de volatilidad)",
   "Lo que el mercado de opciones espera que se mueva bitcoin en 30 días (56.1) — más alto que en cerca del 89% del último año"
  ],
  [
   "Demanda aparente",
   "Un indicador que trata las monedas acumuladas por encima de la nueva emisión como ‘demanda nueva’. La demanda de 30 días pasó de −521K BTC (22 nov) a +763K BTC (28 dic)"
  ]
 ],
 "views_h": "5 miradas de personas e instituciones",
 "views_p": "Puntos clave de publicaciones públicas de X del 1 al 2 de enero de 2027 — abra <strong>Ver original en X</strong> en cada tarjeta para comprobarlo directamente.",
 "views_badge": "Muestra n=5",
 "plain": "En palabras simples",
 "src": "Ver original en X ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "Optimista · Tabla de ciclos: ‘tres años verdes tras uno rojo’",
   "date": "2027-01-02",
   "handle": "@cryptorover",
   "role": "",
   "summary": "“Los ciclos de Bitcoin se repiten”: 2014 rojo → 2015, 2016, 2017 verde; 2018 rojo → 2019, 2020, 2021 verde; 2022 rojo → 2023, 2024, 2025 verde; y luego “¿2026 rojo → 2027, 2028, 2029 verde?” con signos de interrogación. El mismo día escribió que “las ballenas compran el miedo cuántico como auténticos locos — el minorista vende en pánico y las carteras más grandes hacen lo contrario” y que “el short squeeze de bitcoin de 2027 no se olvidará”. Una advertencia: la tabla marca 2025 en verde, pero los recuentos muestran que 2025 cerró algo negativo (alrededor de −6%), así que queda por ver si el patrón se repite.",
   "plain": "Optimismo basado en el viejo patrón ‘un año rojo, luego tres verdes’ y en la observación ‘las ballenas compran el miedo’. Pero la tabla marca 2025 en verde, así que conviene no tomarla al pie de la letra."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Diario de CryptoQuant ‘NEUTRAL’",
   "date": "2027-01-01",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "El informe diario de bitcoin del 1 de enero de @CryptoOnchain, del entorno de CryptoQuant, es ‘NEUTRAL’. La financiación está en +0.0071% (media de 7 días +0.0054%): aún positiva pero no alcista; las liquidaciones en 24 h fueron $61.43 M en cortos frente a $21.63 M en largos (total $83.06 M, por encima de la media de 7 días de $41.08 M); y la prima de Coinbase es −0.1361 (media de 7 días −0.0964), lo que muestra demanda spot débil en EE. UU. Señaló el IPC general de 3.68% (antes 3.91%) como riesgo. Este informe es del 1 de enero a las 18:02 KST, antes del informe sobre Irán (06:50 KST).",
   "plain": "Diagnóstico neutral: la dirección aún no está definida. Financiación positiva pero spot de EE. UU. con descuento: señales encontradas."
  },
  {
   "cls": "neu",
   "tag": "Neutral · Previsión 2027: $60K–$100K",
   "date": "2027-01-01",
   "handle": "@Tesla_Optimus_K",
   "role": "",
   "summary": "Un resumen de las previsiones 2027 de bitcoin de la cuenta coreana de X @Tesla_Optimus_K. Según CoinMarketCap, bitcoin cayó cerca de 43% del 1 de enero al 30 de diciembre de 2026 (éter −46%, solana −51%, XRP −58%), y las instituciones y firmas extranjeras ven 2027 entre $60,000 y $100,000. Minseung Kim, de DigitalX, dijo que “el año pasado las expectativas de tasas más los shocks externos — aranceles, guerra, IA — impulsaron la caída; este año las tasas y la IA vuelven a ser las variables clave”, y que “el ciclo especulativo terminó y el dinero se agolpará solo donde haya modelos de ingresos reales”. La norma de stablecoins de EE. UU. (GENIUS Act) entra en vigor el 18 de enero y la ley marco de activos digitales de Corea está en la lista de vigilancia; la industria ve las stablecoins y los pagos con agentes de IA como el eje de crecimiento.",
   "plain": "Las previsiones para 2027 van de $60K a $100K, pero la idea es que este año importan más las tasas, la IA y la regulación que la cifra del precio."
  },
  {
   "cls": "def",
   "tag": "Defensivo · Índice XWIN 37/100",
   "date": "2027-01-02",
   "handle": "@xwincapital",
   "role": "",
   "summary": "El XWIN CAPITAL INDEX (2027-01-02) está en 37/100, dos puntos por debajo de los 39 del día anterior, aún en la banda ‘caída leve (20–39) · buscando suelo’. “Sigue la acumulación de grandes tenedores y más poder de compra, mientras monedas anteriormente dormidas se activan. La clave es si la demanda spot puede absorber suficientemente la presión vendedora.” Resumen: bitcoin $49,131.84 (+0.09% en 24 h), éter $1,620.78 (+2.39%); ETF spot de EE. UU. el 31 de diciembre −$32.4 M (IBIT −$6.7 M, FBTC −$25.7 M), cinco sesiones +$437.6 M; la proporción de monedas sin moverse 155+ días cayó de 79.5% a 70.8%, unos 1.75 M de BTC movidos en 30 días; las tenencias de ballenas subieron más de 10% en 30 días en diciembre; los saldos de stablecoins ERC-20 en exchanges subieron unos $2.6 mil M en 30 días (Binance +$2.9 mil M); SOPR ajustado 0.969 (29 dic) → 0.989 (30 dic) → 0.974 (31 dic); pérdida realizada $796 M frente a ganancia $192 M (4.15×); precio realizado $49,256, tenedores de corto plazo $56,594, de largo plazo $46,226; Miedo y Codicia 19; DVOL 56.1.",
   "plain": "37 sigue siendo ‘caída leve’, pero los grandes tenedores compran mientras monedas largo tiempo dormidas se venden: compradores y vendedores están en un pulso."
  },
  {
   "cls": "def",
   "tag": "Defensivo · 2027, el año en que se rompen las ‘manos débiles’",
   "date": "2027-01-01",
   "handle": "@CryptoPatel",
   "role": "",
   "summary": "@CryptoPatel: “2027 no matará al cripto, pero sí matará a muchas carteras cripto.” Su repaso de 2026: bitcoin cerró cerca de $49,400 (−43%), unos 60% por debajo del máximo de $126K, primeras dos caídas anuales seguidas de la historia, y unos $10 mil M robados lo convirtieron en el peor año de la historia cripto. Sus probabilidades para 2027: romper el mínimo de $41K 45%, nuevo máximo histórico solo 10–15%, un computador cuántico robando monedas de verdad menos de 1%, pero un ‘titular cuántico’ provocando una caída de 10%+ 60%. La caída acumulada es −67% frente a −84% en 2018 y −77% en 2022 — “repetir 2022 significa unos $29K; repetir 2018, unos $20K” — y aun así “los buenos años de acumulación nunca se sienten bien”, como 2015, 2018 y 2022. Insiste en reglas de supervivencia: comprar por partes, sin apalancamiento, repartir entre exchanges.",
   "plain": "Visión defensiva: puede que el suelo no esté, así que sobrevivir va primero. Pero ve en este año la oportunidad de acumular por partes."
  }
 ],
 "cross_h": "La mirada de corto plazo es ruido; juzgue con los indicadores de largo plazo",
 "cross_lead": "Las miradas de X de hoy son <strong>optimista 20% · neutral 40% · defensivo 40%</strong> — defensivo y neutral empatan al 40%. Compruebe dónde estamos con los tres indicadores de largo plazo de BT Cycle.",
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
   "¿Cómo se calculan los porcentajes optimista, neutral y defensivo del pulso de mercado?",
   "Tomamos como muestra las 5 publicaciones públicas sobre dirección de mercado en X (Twitter) del 1 al 2 de enero de 2027 y las clasificamos en optimista 1 (20%), neutral·en espera 2 (40%), cautelosa·defensiva 2 (40%). Con solo 5 publicaciones (n=5) no hay representatividad estadística; es un indicador de referencia para leer el ánimo del mercado."
  ],
  [
   "¿Por qué subió o bajó Bitcoin hoy?",
   "El 1 de enero bitcoin se sostuvo cerca de $49,000 y llegó a subir de madrugada a $49,600. Hacia las 06:50 KST del 2 de enero el New York Post informó de que “el presidente Trump aprobaría nuevos ataques a gran escala contra Irán” y bitcoin cayó de $49,147 directo a $47,400.8. En una hora se liquidaron más de $150 M en largos (unos $165 M en todo el cripto) y más de 60.000 operadores resultaron afectados. Trump dijo que “nada es inminente” y la Casa Blanca no ha confirmado, pero con las acciones, bonos y petróleo de EE. UU. cerrados por Año Nuevo, bitcoin con poca liquidez recibió primero el golpe de aversión al riesgo. El fondo sumó el bono a 10 años en 5.20–5.21%, el índice del dólar en 107.44, las actas del FOMC de diciembre apuntando a más subidas, el cierre de 2026 en −43.6% y la primera salida neta anual de ETF de −$7.3 mil M. A las 07:35 KST cotiza cerca de $47,950 (−3.5%). Arriba: $47,800–48,250 → $49,330–49,830 → $50,170–52,085; abajo: $47,400 → $47,200 → $46,000–46,500."
  ],
  [
   "¿Puedo decidir mis operaciones solo con el pulso del mercado?",
   "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — similitud de suelo (bottom.html), puntuación de sobrecalentamiento (peak.html) y posición del halving (halving.html). Esta página no es asesoramiento de inversión."
  ],
  [
   "¿Dónde puedo comprobar las cifras y declaraciones originales?",
   "El botón ‘Ver original en X’ de cada tarjeta lleva directamente a la publicación. Las cifras corresponden a publicaciones públicas a 2027-01-02 07:40 KST y pueden cambiar después."
  ]
 ],
 "faq3_html": "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — <a href=\"/es/bottom.html\">similitud con el suelo</a>, <a href=\"/es/peak.html\">puntuación de sobrecalentamiento</a>, <a href=\"/es/halving.html\">posición del halving</a> — y esta página no es asesoramiento de inversión.",
 "disc_title": "Aviso al inversor · Fuentes",
 "disc": "Esta página es información que resume 5 publicaciones disponibles públicamente en X (Twitter) del 1 al 2 de enero de 2027 y no es asesoramiento de inversión ni recomendación de compra o venta. Una muestra de n=5 no tiene representatividad estadística. Abra el enlace <strong>Ver original en X</strong> de cada tarjeta para comprobar el texto original y el contexto. Las cifras citadas corresponden a las publicaciones originales y pueden cambiar después. Los criptoactivos son de alto riesgo y se puede perder todo el principal. <a href=\"/es/about.html#disclaimer\">Descargo completo</a>",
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
 "foot_bottom_l": "Fuentes del pulso: 5 publicaciones públicas de X del 1–2 ene 2027 (enlace original en cada tarjeta) · muestra n=5",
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
 "keywords": "比特币 市场脉搏, 比特币 情绪, 今天比特币 为什么, X 推特 观点, 比特币 市场温度, 伊朗 空袭, 多头爆仓, 空头挤压, 清算地图, 现货ETF, 恐惧贪婪指数, SOPR, 实现价格",
 "author": "Chiyong Kim | BT Cycle 运营者",
 "tw_title": "比特币市场脉搏：今天为什么动了？ | BT Cycle",
 "tw_desc": "比特币涨跌原因与投资者情绪，不用难词，用一张图和 3 句话轻松看懂的每日简报。",
 "art_headline": "今天比特币为什么动了 — 用 5 条 X 观点看市场脉搏（2027-01-02）",
 "art_desc": "把 2027-01-01 至 2027-01-02 在 X（推特）公开的 5 条观点分成乐观、中性、防御的市场情绪快照，附今日市场温度、涨跌原因和资金流向要点。",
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
 "eyebrow": "Bitcoin Market Pulse · 2027-01-02",
 "h1": "今天的比特币，<span class=\"hl\">为什么</span>动了？",
 "lead": "我们收集了 2027-01-01 至 2027-01-02 在 X（推特）公开的 5 条市场观点，分成<strong>乐观、中性、防御</strong>。样本很小（n=5），请只当作感受气氛的参考。没见过的术语在下方<a class=\"pulse-term\" href=\"#easy-picture\">轻松看懂图</a>里用一句话解释。",
 "stamp1": "基准 2027-01-02 07:40 KST",
 "stamp2": "X 公开帖样本 n=5",
 "stamp3": "不是投资建议",
 "gauge_k": "今日市场温度",
 "gauge_verdict": "<span class=\"hl\">防御·中性 各40%</span> — “伊朗空袭”快讯把 BTC 打到 $47,400，多头 $1.5 亿爆仓",
 "gauge_n": "样本 n=5 · 2027-01-01~2027-01-02",
 "gauge_aria": "市场观点温度计：乐观1条20%，中性2条40%，防御2条40% — 防御与中性各占40%",
 "gauge_read": "市场观点为<strong>中性40% · 防御40% · 乐观20%</strong>。12/31 曾冲到 <strong>$51,657</strong> 的比特币，年末收在 <strong>$49,316（−43.6%）</strong>，1/1 全天在 <strong>$49,000</strong> 附近撑住，凌晨还一度涨到 <strong>$49,600</strong>（07:07 KST）。但 1/2 <strong>06:50 KST</strong> 前后，《纽约邮报》报道特朗普总统预计将批准对伊朗的新一轮大规模空袭，比特币从 $49,147 直接跌到 <strong>$47,400.8</strong>。一小时内超过 <strong>$1.5 亿</strong>多头被强制平仓，逾 6 万名交易者受损。特朗普称“并不迫在眉睫”，白宫未予确认；但由于元旦休市、其他市场全部关闭，流动性最薄的比特币最先挨打。<strong>07:35 KST 约 $47,950（−3.5%）</strong>。乐观（20%）依据 @cryptorover 的“<strong>红年之后连绿三年</strong>”周期表；中性（40%）依据 @CryptoOnchain 的“<strong>NEUTRAL——资金费率仍为正、美国现货折价</strong>”与 @Tesla_Optimus_K 整理的“<strong>2027 年预测 6 万至 10 万美元，利率与 AI 是关键变量</strong>”；防御（40%）依据 @xwincapital 的“<strong>XWIN 指数 37/100，小幅下跌、寻找底部</strong>”与 @CryptoPatel 的“<strong>2027 年弱手会被打掉，但也可能是底部吸筹之年</strong>”。",
 "l_opt": "乐观",
 "l_neu": "中性",
 "l_def": "防御",
 "l_opt_n": "1 条",
 "l_neu_n": "2 条",
 "l_def_n": "2 条",
 "why_h": "今天为什么涨跌",
 "why_p": "上涨的理由 · 回落的理由 · 资金流向 — 用 3 张卡片说清。",
 "up_badge": "↑ 上涨的理由",
 "up_k": "凌晨触及 $49,600 · 以太坊 +2.4% · 巨鲸吸筹与 $26 亿待命资金",
 "up_num": "$49,600",
 "up_p": "1/1 白天比特币在 <strong>$49,000</strong> 附近撑住——按 XWIN 统计为 $49,131.84（24 小时 +0.09%），以太坊 <strong>$1,620.78（+2.39%）</strong>，比比特币强 2.3 个百分点。凌晨（快讯前）还一度涨到 <strong>$49,600</strong>（@_Investinq，07:07 KST）。撑住它的有三个因素。① <strong>巨鲸吸筹与需求反转</strong>——12 月巨鲸持仓 30 天内增加逾 10%，30 天表观需求从 11/22 的 <strong>−52.1 万 BTC</strong> 转为 12/28 的 <strong>+76.3 万 BTC</strong>，改善约 <strong>128 万 BTC</strong>（CryptoQuant、XWIN）。② <strong>交易所待命资金</strong>——截至 12/31 的 30 天内，交易所 ERC-20 稳定币余额增加约 <strong>$26 亿</strong>（币安 +$29 亿）。③ <strong>ETF 的最后一周</strong>——12/31 美国<strong>现货 ETF</strong> 净流出 −$3,240 万（IBIT −$670 万、FBTC −$2,570 万），但 12/24 至 31 日五个交易日合计 <strong>+$4.376 亿</strong>（2026 全年 −$73 亿）。而且上方堆着空头（<strong>$558M、85%</strong>），只要收复 <strong>$47,800~48,250</strong>，就可能触发强制回补一路拉到 <strong>$49,330</strong>。",
 "down_badge": "↓ 回落的理由",
 "down_k": "《纽约邮报》“特朗普将批准伊朗空袭” · 一小时多头 $1.5 亿爆仓 · 10 年期 5.2%·2026 年 −43.6%",
 "down_num": "$47,400",
 "down_p": "1/2 <strong>06:50 KST</strong> 前后，《纽约邮报》援引消息人士报道“特朗普总统预计将批准对伊朗的新一轮大规模空袭”，比特币从 <strong>$49,147</strong> 直接跌到 <strong>$47,400.8</strong>（@MarketDecoder_）。一小时内超过 <strong>$1.5 亿</strong>多头仓位被强制平仓（全加密市场约 $1.65 亿），逾 6 万名交易者受影响，最大单笔爆仓为币安 $960 万。特朗普说“并不迫在眉睫”，白宫也未确认，目前仍属报道阶段；但元旦休市使美国股市、国债、原油期货全部关闭，流动性最薄的比特币最先被砸。背景同样沉重：美国 10 年期国债收益率 <strong>5.20~5.21%</strong>、美元指数 <strong>107.44</strong>、12 月 FOMC 纪要暗示继续加息、布伦特 $90.33（+7.1%）与 WTI $80.87（+5.9%）油价走高、2026 年比特币 <strong>−43.6%</strong>（$87,498→$49,316，1 月高点 $96,955、12 月低点 $43,021）、美国现货 ETF 首次年度净流出 <strong>−$73 亿</strong>。<strong>07:35 KST 现约 $47,950（−3.5%）</strong>，Upbit 64,930,000 韩元（−2.72%）。",
 "flow_badge": "⇄ 资金流要点",
 "flow_k": "清算地图 85% 是上方空头（$558M） · $50,170~52,085 最密集 · 三大交易所未平仓 $108 亿（−3.9%）",
 "flow_num": "$558M",
 "flow_p": "<a class=\"pulse-term\" href=\"#pulseGlossary\">清算地图</a>再次翻转。06:52 KST 扫掉 <strong>$47,400</strong> 后，近处多头大多被清掉，如今近处清算的 <strong>85%</strong> 是价格上方的空头（<strong>$5.58 亿</strong>），下方多头仅 <strong>$9,700 万</strong>（15%），空头最密集在 <strong>$50,170~52,085</strong>（@MarketDecoder_）。短周期 RSI 为 20~24，属超卖。收复 <strong>$47,800~48,250</strong>（5 分钟均线带）可打开到 <strong>$49,330</strong> 以上的空头挤压空间；跌破 <strong>$47,400</strong> 则先看 $47,200，再看 <strong>$46,000~46,500</strong>（20 日均线附近）。衍生品热度退潮：据 XWIN，三大交易所比特币<a class=\"pulse-term\" href=\"#pulseGlossary\">未平仓合约</a> <strong>$108 亿（−3.9%）</strong>，<a class=\"pulse-term\" href=\"#pulseGlossary\">资金费率</a> <strong>−0.0006%/8 小时</strong>，24 小时爆仓缩至约 $3,736 万（韩国简报显示资金费率 +0.0039%、币安多头占 66%）。CryptoQuant 每日简报（1/1 18:02 KST）为 <strong>NEUTRAL</strong>：资金费率 +0.0071%（7 日均值 +0.0054%）、Coinbase 溢价 −0.1361（7 日均值 −0.0964）。长期数据方面：调整 <a class=\"pulse-term\" href=\"#pulseGlossary\">SOPR</a> 0.969（12/29）→0.989（12/30）→<strong>0.974</strong>（12/31）；12/31 已实现亏损 $7.96 亿、已实现盈利 $1.92 亿（4.15 倍）；<a class=\"pulse-term\" href=\"#pulseGlossary\">实现价格</a> <strong>$49,256</strong>（短期持有者 $56,594、长期持有者 $46,226）；交易所储备 114.5 万 BTC（30 天净流入 +14,793 BTC）；7 日<a class=\"pulse-term\" href=\"#pulseGlossary\">现货 CVD</a> −$7,279 万、期货 CVD +$16.3 亿，方向相反。恐惧贪婪指数 19，DVOL 56.1。接下来的关口：1/4 美股与 ETF 恢复 → 1/5 ISM·JOLTS → 1/8 就业 → 1/13 CPI → 1/26~27 FOMC。",
 "easy_eyebrow": "Easy Picture Guide",
 "easy_h": "今日轻松图解",
 "easy_p": "先把难懂的数字放一放，先用<strong>一张图 + 大白话</strong>来看。",
 "easy_badge": "图片基准 2027-01-02 07:40 KST",
 "infog": {
  "kicker": "轻松看懂比特币",
  "title": "2027 年首个交易日 — “伊朗空袭”快讯把 $49,000 砸到 $47,400，多头 $1.5 亿爆仓",
  "sub": "元旦休市、所有市场关闭之际，一则《纽约邮报》快讯把比特币打到 $47,400，随后回到 $47,950 — 今天就看三个数字。",
  "b1_h": "1. 价格：凌晨 $49,600 → $47,400 → 约 $47,950",
  "b1_note": "1/1 全天在 $49,000 附近撑住，06:50 KST 前后“特朗普将批准伊朗空袭”的快讯让它从 $49,147 直接跌到 $47,400.8。现在约 $47,950（−3.5%）。",
  "lad_high_e": "↑ 天花板（凌晨高点）",
  "lad_high_v": "$49,600",
  "lad_now_e": "● 现在（07:35 KST）",
  "lad_now_v": "约 $47,950",
  "lad_low_e": "↓ 底部（快讯后扫单）",
  "lad_low_v": "$47,400",
  "b1_aria": "天花板 49,600 美元 · 现在约 47,950 美元 · 底部 47,400 美元",
  "b1_key": "要点：收复 $47,800~48,250 可扫掉上方空头，上看 $49,330；跌破 $47,400 则先看 $47,200，再看 $46,000~46,500。空袭并未得到确认（特朗普“并不迫在眉睫”，白宫未确认）。",
  "b2_h": "2. 供需：清算地图 85% 是上方空头 — $5.58 亿",
  "b2_note": "一小时内超 $1.5 亿多头被强制平仓（逾 6 万交易者、最大为币安 $960 万），如今近处清算的 85% 是上方空头（$5.58 亿），$50,170~52,085 最密集。",
  "m_have": "上方空头 $558M (85%)",
  "m_gap": "下方多头 $97M (15%)",
  "m_have_w": "85%",
  "m_gap_w": "15%",
  "m_aria": "清算地图：上方空头 5.58 亿美元（85%）、下方多头 9,700 万美元（15%）— 空头最密集 50,170~52,085 美元",
  "cap_left": "↑ 空头爆仓（上方 · $50,170~52,085）",
  "cap_right": "↓ 多头爆仓（下方 · $97M）",
  "b3_h": "3. 资金：12/31 ETF −$32.4M — 五个交易日 +$4.4 亿，2026 年 −$73 亿",
  "b3_note": "12/31 美国现货 ETF 净流出 −$3,240 万（IBIT −$670 万、FBTC −$2,570 万），但 12/24 至 31 日五个交易日合计 +$4.376 亿，2026 全年 −$73 亿，为首个年度净流出。",
  "d_plus_e": "最近 5 个交易日 ETF（12/24~31）",
  "d_plus_v": "+$437.6M",
  "d_minus_e": "2026 年 ETF 累计（首个净流出年）",
  "d_minus_v": "−$73 亿",
  "d_aria": "12 月 24~31 日现货 ETF +4.376 亿美元 · 2026 年累计 −73 亿美元",
  "b4_h": "所以现在可以这样看",
  "c1_t": "上方：$47,800~48,250 → $49,330~49,830 → $50,170~52,085",
  "c1_d": "只要收复 $47,800~48,250（5 分钟线）就可能触发空头回补，上到 $49,330 以上。$49,330~50,000 是空头与卖单重叠区。",
  "c2_t": "下方：$47,400 → $47,200 → $46,000~46,500",
  "c2_d": "若跌破 $47,400，$47,200 是第一个磁石，再往下是 20 日均线附近的 $46,000~46,500 安全网。",
  "c3_t": "日程：1/4 美股·ETF 恢复 → 1/5 ISM·JOLTS → 1/8 就业 → 1/13 CPI → 1/26~27 FOMC",
  "c3_d": "因假期，ETF、股市、原油数据从 1/4（周一）恢复正常。此前流动性稀薄，一条标题就能引发大幅波动。",
  "foot": "轻松看懂图 · 不构成投资建议 · 基准 2027-01-02 07:40 KST"
 },
 "figcap": "图 1. 2027 年首个交易日 — 凌晨 <strong>$49,600</strong> → 快讯后 <strong>$47,400</strong> → <strong>07:35 KST 约 $47,950（−3.5%）</strong> · 清算地图上方空头 <strong>$558M（85%）</strong> 对下方多头 <strong>$97M</strong> · ETF 12/31 <strong>−$32.4M</strong>·五个交易日 <strong>+$437.6M</strong>·2026 年 <strong>−$73 亿</strong>。数字基准 2027-01-02 07:40 KST。",
 "sum_k": "3 秒总结",
 "sum1_b": "1/1 约 $49,000 → 凌晨 $49,600 → 06:50 KST“伊朗空袭”快讯跌到 $47,400.8 → 现在约 $47,950（−3.5%）。一小时多头 $1.5 亿爆仓。",
 "sum1_s": "特朗普称“并不迫在眉睫”，白宫未确认。并非已发生的空袭，而是假期稀薄流动性下被快讯砸出的急跌。",
 "sum2_b": "清算地图 85% 是上方空头（$558M）— 集中在 $50,170~52,085。下方多头仅 $97M。",
 "sum2_s": "收复 $47,800~48,250 是反弹第一道门。跌破 $47,400 则看 $47,200 → $46,000~46,500。",
 "sum3_b": "10 年期 5.20%、美元指数 107.44、12 月 FOMC 暗示继续加息、2026 年 −43.6%。恐惧贪婪 19。",
 "sum3_s": "12/31 ETF −$32.4M，2026 年 −$73 亿首现净流出。1/4 美股·ETF 恢复，1/8 就业，1/13 CPI，1/26~27 FOMC。",
 "gloss_title": "难懂的术语，一句话讲清",
 "gloss": [
  [
   "爆仓（强制平仓）",
   "加杠杆的人亏到扛不住时，交易所强制平掉仓位。今天凌晨多头（押上涨的一方）$1.5 亿以上被平仓"
  ],
  [
   "空头挤压",
   "借币卖出的人（空头）因价格上涨被迫买回的现象。上方 $5.58 亿空头就是下一次挤压的燃料"
  ],
  [
   "清算地图",
   "杠杆头寸被强制卖出或买回的价位地图。价格会像磁铁一样被吸向这些区间"
  ],
  [
   "多头 / 空头（杠杆）",
   "多头＝押涨，空头＝押跌。10 倍杠杆下，反向波动 10% 本金就归零"
  ],
  [
   "现货 ETF",
   "在证券账户里买的比特币产品。净流入＝钱进来，净流出＝钱出去"
  ],
  [
   "资金费率 / 未平仓合约",
   "期货中多空互相支付的费用（为正则多头付）和尚未平掉的合约数量。今天资金费率 +0.0039%、三大交易所未平仓 $108 亿（−3.9%）"
  ],
  [
   "实现价格",
   "全部比特币的平均买入成本。现价在上方多数人盈利，下方为亏损区（今天约 $49,256）"
  ],
  [
   "恐惧贪婪指数（19）",
   "0~100 的市场情绪温度计。19 是“极度恐惧”，非常害怕（与昨天同水平）"
  ],
  [
   "SOPR（0.974）",
   "看卖出的币是否比买价卖得高。低于 1 说明亏损卖出更多（12/31 已实现亏损 $7.96 亿 vs 盈利 $1.92 亿）"
  ],
  [
   "现货 CVD / 期货 CVD",
   "买卖累计差额。近 7 日现货 −$7,279 万（卖占优）对期货 +$16.3 亿（买占优），方向相反"
  ],
  [
   "MVRV / 实现市值",
   "市值 ÷ 链上平均成本（今天约 1.0）。实现市值按每枚币最后一次移动的价格估值；2026 年从 $1.121 万亿降至 $9,946 亿（−11.3%）"
  ],
  [
   "泡菜溢价",
   "韩国交易所比海外贵多少。今天 Upbit 64,930,000 韩元，比海外高约 +2.28%"
  ],
  [
   "DVOL（波动率指数）",
   "期权市场对未来 30 天比特币波动幅度的预期（56.1），高于过去一年约 89% 的时段"
  ],
  [
   "表观需求（Apparent Demand）",
   "把超过新挖出量的累积视为“新增需求”的指标。30 天需求从 11/22 的 −52 万 BTC 转为 12/28 的 +76 万 BTC"
  ]
 ],
 "views_h": "人物与机构的 5 个观点",
 "views_p": "2027-01-01 至 2027-01-02 X 公开帖要点 — 每张卡片的<strong>查看 X 原文</strong>可直接核实。",
 "views_badge": "n=5 样本",
 "plain": "简单来说",
 "src": "查看 X 原文 ↗",
 "views": [
  {
   "cls": "opt",
   "tag": "乐观 · 周期表“红年之后连绿三年”",
   "date": "2027-01-02",
   "handle": "@cryptorover",
   "role": "",
   "summary": "“比特币周期会重复”：2014 红 → 2015、2016、2017 绿，2018 红 → 2019、2020、2021 绿，2022 红 → 2023、2024、2025 绿，并打着问号问“2026 红 → 2027、2028、2029 绿？”。同一天他还写道“巨鲸正像疯子一样买入量子恐惧，散户在恐慌抛售，最大的钱包却在做相反的事”，以及“2027 年的比特币空头挤压将令人难忘”。但有一点：表中把 2025 年标为绿色，而统计显示 2025 年其实是小幅下跌（约 −6%），这个模式是否照旧还需观察。",
   "plain": "靠“红年之后三年绿”的旧规律和“巨鲸买恐惧”的观察得出的乐观论。但表里 2025 年标为绿色，因此不宜照单全收。"
  },
  {
   "cls": "neu",
   "tag": "中性 · CryptoQuant 日报“NEUTRAL”",
   "date": "2027-01-01",
   "handle": "@CryptoOnchain",
   "role": "",
   "summary": "CryptoQuant 系 @CryptoOnchain 的 1/1 比特币日报为“NEUTRAL（中性）”。资金费率 +0.0071%（7 日均值 +0.0054%），仍为正但不看涨；24 小时爆仓为空头 $6,143 万对多头 $2,163 万（合计 $8,306 万，高于 7 日均值 $4,108 万）；Coinbase 溢价 −0.1361（7 日均值 −0.0964），显示美国现货需求偏弱。报告把整体 CPI 3.68%（前值 3.91%）列为风险。此简报为 1/1 18:02 KST，早于伊朗快讯（06:50 KST）。",
   "plain": "“方向还没定”的诊断。资金费率仍为正，美国现货却在折价交易——信号互相矛盾。"
  },
  {
   "cls": "neu",
   "tag": "中性 · 2027 年预测 6 万至 10 万美元",
   "date": "2027-01-01",
   "handle": "@Tesla_Optimus_K",
   "role": "",
   "summary": "韩国 X 账号 @Tesla_Optimus_K 整理的 2027 年比特币展望。按 CoinMarketCap，2026 年 1/1 至 12/30 比特币跌约 43%（以太坊 −46%、Solana −51%、XRP −58%），海外机构与企业的今年预测落在 6 万至 10 万美元之间。DigitalX 金民胜（김민승）中心长表示“去年是利率预期叠加关税、战争、AI 等外部冲击拖累下跌，今年利率与 AI 仍是关键变量”，“投机周期已经结束，资金只会涌向有真实盈利模式的一方”。美国本月 18 日起实施稳定币监管（GENIUS 法），韩国数字资产基本法的立法时点也受关注，业界把稳定币与 AI 代理支付视为成长轴。",
   "plain": "今年价格预测在 6 万至 10 万美元之间分歧，但比起数字，利率、AI 和纳入监管才是今年更重要的变量。"
  },
  {
   "cls": "def",
   "tag": "防御 · XWIN 指数 37/100",
   "date": "2027-01-02",
   "handle": "@xwincapital",
   "role": "",
   "summary": "XWIN CAPITAL INDEX（2027-01-02）为 37/100，比前一日 39 降 2 分，仍在“小幅下跌（20~39）·寻找底部”区间。报告称“大额持有者的吸筹与待命资金继续增加，同时长期持有的币开始活跃。焦点在于现货需求能否充分吸收卖压”。市场摘要：比特币 $49,131.84（24 小时 +0.09%）、以太坊 $1,620.78（+2.39%）；12/31 美国现货 ETF −$3,240 万（IBIT −$670 万、FBTC −$2,570 万），最近 5 个交易日合计 +$4.376 亿；155 天以上未动的长期持有币占比从 79.5% 降至 70.8%，30 天内约 175 万 BTC 移动；12 月巨鲸持仓 30 天内增加 10% 以上；交易所 ERC-20 稳定币余额 30 天内增约 $26 亿（币安 +$29 亿）；调整 SOPR 0.969（12/29）→0.989（12/30）→0.974（12/31）；已实现亏损 $7.96 亿对已实现盈利 $1.92 亿（4.15 倍）；实现价格 $49,256、短期持有者 $56,594、长期持有者 $46,226；恐惧贪婪 19、DVOL 56.1。",
   "plain": "37 分仍在“小幅下跌”区间，但巨鲸在买、长期持币在被卖——买方与卖方正在角力。"
  },
  {
   "cls": "def",
   "tag": "防御 · “弱手”被打掉的 2027 年",
   "date": "2027-01-01",
   "handle": "@CryptoPatel",
   "role": "",
   "summary": "@CryptoPatel 写道“2027 年不会杀死加密，但会杀死很多加密资产组合”。他回顾 2026 年：比特币收在约 $49,400（−43%），较 $126K 高点低约 60%，史上首次连续两年下跌，被盗约 $100 亿，是最糟的一年。他的 2027 年概率：跌破 $41K 低点 45%，创历史新高只有 10~15%，量子计算机真正偷走币的概率不到 1%，但“量子标题”引发 10% 以上急跌的概率为 60%。目前回撤 −67%，浅于 2018 年（−84%）和 2022 年（−77%）——“重演 2022 年约 $29K，重演 2018 年约 $20K”——但他仍说“像 2015、2018、2022 年那样，好的吸筹年份感觉从来不好”，并强调分批买入、不用杠杆、分散交易所等生存法则。",
   "plain": "底部可能还没到，先活下来——这是防御视角。不过他也认为这可能是底部区域分批吸筹的一年。"
  }
 ],
 "cross_h": "短期观点是噪音，判断要和长期指标一起看",
 "cross_lead": "今天的 X 观点是<strong>乐观 20% · 中性 40% · 防御 40%</strong>，防御与中性各占 40%。用 BT Cycle 的 3 个长期指标交叉确认现在的位置。",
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
   "市场脉搏的乐观、中性、防御比例如何计算？",
   "以 2027-01-01 至 2027-01-02 在 X（推特）公开的市场方向相关帖子 5 条为样本，分为乐观 1 条（20%）、中性·观望 2 条（40%）、谨慎·防御 2 条（40%）。样本仅 5 条（n=5），没有统计代表性，只是感受市场气氛的参考指标。"
  ],
  [
   "今天比特币为什么涨跌？",
   "1/1 比特币在 $49,000 附近撑住，凌晨一度涨到 $49,600。1/2 06:50 KST 前后，《纽约邮报》报道“特朗普总统预计将批准对伊朗的新一轮大规模空袭”，比特币从 $49,000 一线直接跌到 $47,400.8。一小时内多头 $1.5 亿以上（全市场约 $1.65 亿）被平仓，逾 6 万交易者受影响。特朗普称“并不迫在眉睫”，白宫未确认；但元旦休市令美国股市、国债、原油全部关闭，流动性最薄的比特币最先承压。背景还叠加 10 年期 5.20~5.21%、美元指数 107.44、12 月 FOMC 纪要暗示继续加息、2026 年收于 −43.6%、美国现货 ETF 首次年度净流出 −$73 亿。07:35 KST 约 $47,950（−3.5%）。上方 $47,800~48,250 → $49,330~49,830 → $50,170~52,085，下方 $47,400 → $47,200 → $46,000~46,500。"
  ],
  [
   "只看市场脉搏就能决定买卖吗？",
   "不行。市场脉搏是整理短期观点和新闻材料的参考资料。实际判断请结合 BT Cycle 的长期指标——低点相似度（bottom.html）、过热分数（peak.html）和减半位置（halving.html）一起交叉确认。本页不是投资建议。"
  ],
  [
   "引用的数字与发言原文在哪里核实？",
   "每张观点卡片的“查看 X 原文”按钮可直接跳转到该帖。数字以 2027-01-02 07:40 KST 公开帖所示为准，之后价格与资金指标可能变化。"
  ]
 ],
 "faq3_html": "不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——<a href=\"/zh/bottom.html\">底部相似度</a>、<a href=\"/zh/peak.html\">过热分数</a>、<a href=\"/zh/halving.html\">减半位置</a>——一起交叉确认，本页不是投资建议。",
 "disc_title": "投资提示 · 来源声明",
 "disc": "本页是汇总 2027-01-01 至 2027-01-02 在 X（推特）公开的 5 条帖子的信息资料，不构成投资建议或买卖推荐。样本 n=5 没有统计代表性。请通过每张卡片的<strong>查看 X 原文</strong>链接核实原文和语境。引用数字以原帖所示为准，之后可能变化。加密资产是高风险资产，可能损失全部本金。<a href=\"/zh/about.html#disclaimer\">完整免责声明</a>",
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
 "foot_bottom_l": "市场脉搏来源：2027-01-01~2027-01-02 X 公开帖 5 条（各卡片原文链接）· 样本 n=5",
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
                "datePublished": "2027-01-02",
                "dateModified": "2027-01-02",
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
    """순수 HTML/CSS '새해 첫 거래일 — ‘이란 공습’ 속보에 $49,000 → $47,400, 롱 $1.5억 청산' 인포그래픽 (6개국어 공통 구조, 2027-01-02)."""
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
<meta property="article:published_time" content="2027-01-02T07:40:00+09:00">
<meta property="article:modified_time" content="2027-01-02T07:40:00+09:00">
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
