#!/usr/bin/env python3
"""시장 펄스(pulse.html) 5개 외국어판 생성기 (en·de·ja·es·zh) — 2026-12-26 갱신.

한국어 pulse.html(기준 2026-12-26 07:15 KST)의 구조·수치·X 원문 URL 5건·
기준 시각·면책 고지를 그대로 옮기고, '오늘의 쉬운 그림 해설'(산타랠리 3가지 확인)은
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
    "https://x.com/the_defi_report/status/2136391691686834526",
    "https://x.com/gaah_im/status/2136417388715200837",
    "https://x.com/LimWiseman/status/2136581857810727371",
    "https://x.com/JoeBitcoin_/status/2136517919676797348",
    "https://x.com/RatesAndCrypto/status/2136586416674996490",
]

# ---------------------------------------------------------------------------
# 언어별 문구
# ---------------------------------------------------------------------------
T = {}

T["en"] = dict(
    title="Why did Bitcoin move today? Market pulse at a glance | BT Cycle",
    desc="Today's reasons Bitcoin rose or fell, and investor sentiment — explained in one picture and 3 lines every morning. Optimistic 40% · Neutral 20% · Defensive 40%.",
    keywords="bitcoin market pulse, bitcoin sentiment, why did bitcoin move today, X twitter views, bitcoin market temperature, Santa rally, options expiry settlement, spot ETF net inflow, fear and greed index, max pain",
    author="Chiyong Kim | BT Cycle operator",
    tw_title="Bitcoin Market Pulse: why Bitcoin moved today | BT Cycle",
    tw_desc="Bitcoin's rise and fall reasons and investor sentiment, explained without jargon in one picture and 3 lines every morning.",
    art_headline="Why Bitcoin moved today — market pulse from 5 X views (2026-12-26)",
    art_desc="A market-sentiment snapshot that splits 5 public X (Twitter) views from Dec 25–26, 2026 into optimistic, neutral and defensive, with today's market temperature, reasons for the move and flow points.",
    art_about="Bitcoin market sentiment",
    bc2="Market Pulse",
    skip="Skip to content", menu_open="Open menu", nav_aria="Main menu", lang_aria="Language",
    nav=[("/en/", "Dashboard"), ("/en/pulse.html", "Pulse"), ("/en/bottom.html", "Bottom"),
         ("/en/peak.html", "Peak"), ("/en/halving.html", "Halving"), ("/en/wallets.html", "Wallets"),
         ("/en/altcoins.html", "Altcoins"), ("/en/cashflow.html", "Cashflow"),
         ("/en/why-bitcoin.html", "Why Bitcoin"), ("/en/guides/", "Guides"),
         ("/en/about.html", "About"), ("/contact.html", "Contact")],
    eyebrow="Bitcoin Market Pulse · 2026-12-26",
    h1='Today\u2019s Bitcoin: <span class="hl">why</span> did it move?',
    lead='We gathered 5 public market views posted on X (Twitter) on Dec 25–26, 2026 and split them into <strong>optimistic, neutral and defensive</strong>. The sample is small (n=5), so please read it only as a reference for the mood. Unfamiliar terms are explained in one line in the <a class="pulse-term" href="#easy-picture">easy picture guide</a> below.',
    stamp1="As of 2026-12-26 07:15 KST", stamp2="X public posts sample n=5", stamp3="Not investment advice",
    gauge_k="Today\u2019s market temperature",
    gauge_verdict='<span class="hl">Optimistic and Defensive</span> neck and neck',
    gauge_n="Sample n=5 · Dec 25–26, 2026",
    gauge_aria="Market view thermometer: optimistic 2 posts 40%, neutral 1 post 20%, defensive 2 posts 40% — optimistic and defensive neck and neck",
    gauge_read="Optimistic and Defensive are tied at <strong>40%</strong> each, with Neutral at only 20%. The Christmas break back above $50,000 and the Dec 24 ETF inflow of +$281.7M back the optimistic side, while thin holiday volume and Glassnode’s historical warning that the bottom may not be in keep the defensive case alive.",
    l_opt="Optimistic", l_neu="Neutral", l_def="Defensive",
    l_opt_n="2 posts", l_neu_n="1 post", l_def_n="2 posts",
    why_h="Why it rose and fell today",
    why_p="The reasons it rose, the reasons it gave back, and flows — in three cards.",
    up_badge="↑ Why it rose", up_k="Intraday high", up_num="$50,681",
    up_p='On <strong>Dec 24</strong>, US <a class="pulse-term" href="#pulseGlossary"><strong>spot ETFs</strong></a> drew <strong class="nowrap">+$281.7M</strong> net inflow (FBTC +$140.8M, IBIT +$135.7M) for a second straight day, and Bitcoin <strong>reclaimed $50,000 on Christmas Day</strong> in thin holiday trading — tapping <strong class="nowrap">$50,681</strong> on Coinbase, back above $50,000 for the first time in two weeks.',
    down_badge="↓ Why it gave back", down_k="After expiry settlement", down_num="$49,697",
    down_p='At <strong>17:00 KST on Dec 25</strong>, about <strong class="nowrap">$9.3B</strong> of Deribit BTC <a class="pulse-term" href="#pulseGlossary">options</a> settled at <strong class="nowrap">$49,697.15</strong> — <strong>17% below the $60,000 <a class="pulse-term" href="#pulseGlossary">max pain</a></strong>, leaving every call from $50,000 up worthless. With thin holiday volume (24h spot ~11.9K BTC, <strong class="nowrap">−39%</strong> below its 30-day average), price could not hold $50,000 and slipped back to around $49,300.',
    flow_badge="⇄ Flow point", flow_k="Dec 24 ETF net inflow · December still negative", flow_num="+$281.7M",
    flow_p='On <strong>Dec 24</strong> US spot ETFs took in <strong class="nowrap">+$281.7M</strong> net (FBTC +$140.8M, IBIT +$135.7M) — a second straight day of inflow — yet the holiday week is only barely positive (<strong class="nowrap">+$7.6M</strong>) and December’s cumulative flow is still <strong class="nowrap">−$1.7B</strong> after a record <strong class="nowrap">−$6.2B</strong> in November. ETFs hold 5.7% of BTC supply, down from a 6.8% peak. Fear &amp; Greed sits at <strong>15 (extreme fear)</strong>, <a class="pulse-term" href="#pulseGlossary">dominance</a> 54.4%.',
    easy_eyebrow="Easy Picture Guide",
    easy_h="Today\u2019s easy picture guide",
    easy_p='Put the hard numbers down for a moment and look first at <strong>one picture + plain words</strong>.',
    easy_badge="Picture as of 2026-12-26 07:15 KST",
    infog=dict(
        kicker="Bitcoin in plain words",
        title="Santa rally — real or not? Check 3 numbers",
        sub="Bitcoin reclaimed $50,000 on Christmas Day and now sits near $50,000 — three numbers show whether this bounce is real.",
        b1_h="1. Price: it passed $50,000, but the gate is $51,000",
        b1_note="It tapped $50,681 on Coinbase and now trades near $50,000, up 2.1% in 24 hours.",
        lad_high_e="↑ Gate (Dec 9 high · Glassnode $51,000)",
        lad_high_v="$51,100",
        lad_now_e="● Now (07:14 KST)",
        lad_now_v="about $50,000",
        lad_low_e="↓ Support (short-term)",
        lad_low_v="$48,000~48,500",
        b1_aria="Gate $51,100 · now about $50,000 · support $48,000~48,500",
        b1_key="Key point: $50,000 is only a psychological line — the real test is holding above $51,000 once real liquidity returns.",
        b2_h="2. Volume: only 61% of usual",
        b2_note="With the Christmas holidays, 24h spot volume is about 11.9K BTC — 39% below its 30-day average.",
        m_have="Today 61%",
        m_gap="Short 39%",
        m_aria="Volume 61% of usual, 39% short",
        cap_left="↑ 24h spot 11.9K BTC",
        cap_right="↓ −39% vs 30-day average",
        b3_h="3. ETF money: in for a day, still out for the month",
        b3_note="Dec 24 US spot ETF net inflow (2nd straight day) vs December cumulative net outflow",
        d_plus_e="Dec 24 one day (FBTC +$140.8M · IBIT +$135.7M)",
        d_plus_v="+$281.7M",
        d_minus_e="December cumulative (after −$6.2B in Nov)",
        d_minus_v="−$1.7B",
        d_aria="Dec 24 one day +$281.7M, December cumulative −$1.7B",
        b4_h="So here’s how to read it now",
        c1_t="Price: it needs to clear and hold $51,000~$51,100",
        c1_d="The holiday gate Glassnode flagged. Until then, this can still be a range bounce.",
        c2_t="Volume and ETF money have to follow",
        c2_d="Today’s volume is 61% of usual. December ETFs are −$1.7B — watch whether inflows last several days.",
        c3_t="On-chain, it is slowly improving",
        c3_d="MVRV 0.97 (near the average purchase price) · SOPR 0.99 (near breakeven); loss-selling is down 82% from early December.",
        foot="Plain-language infographic · Not investment advice · As of 2026-12-26 07:15 KST",
    ),
    figcap="Figure 1. Santa-rally check — intraday <strong>$50,681</strong> → about <strong>$50,000</strong>, gate <strong>$51,100</strong> · volume at <strong>61%</strong> of usual (−39%) · Dec 24 ETF <strong>+$281.7M</strong> vs December cumulative <strong>−$1.7B</strong>. Figures as of 2026-12-26 07:15 KST.",
    sum_k="3-second summary",
    sum1_b="Bitcoin reclaimed $50,000 on Christmas Day. Intraday high: $50,681.", sum1_s="It is now around $50,000. The gate that decides whether this is a real turn is $51,000~$51,100.",
    sum2_b="But volume is only 61% of usual.", sum2_s="24h spot was 11.9K BTC — <em>39% below</em> the 30-day average in thin holiday trade.",
    sum3_b="ETFs took in +$281.7M in a day, but December is still −$1.7B.", sum3_s="Dec 24 was a welcome inflow, yet the month is still net out. Fear &amp; Greed is 15 (extreme fear).",
    gloss_title="Hard terms, one line each",
    gloss=[
        ("Call / Put", "Call = a bet that price goes up · Put = a bet that price goes down"),
           ("Max pain", "The price where option sellers earn the most. It pulls the price toward it"),
           ("Options expiry", "On a set date options contracts end and settle in cash. Prices often swing around expiry"),
           ("Spot ETF", "A Bitcoin product bought through a brokerage account. Net inflow = money coming in, net outflow = money leaving"),
           ("MVRV (0.97)", "Whether today’s price is above or below people’s average purchase price. Below 1 means the average holder is at a loss"),
           ("SOPR (0.99)", "Whether sellers sold at a profit or a loss. Below 1 means more people are selling at a loss"),
           ("Z-score (200-day, −3.06)", "How far price sits from its average, in standard deviations. −3 means very far below"),
           ("Dominance (54.4%)", "Bitcoin’s share (%) of the whole crypto market. Falling dominance means money is spreading into altcoins")],
    views_h="5 views from people and institutions",
    views_p="Key points from public X posts of Dec 25–26, 2026 — open <strong>View original on X</strong> on each card to check directly.",
    views_badge="n=5 sample",
    plain="In plain words", src="View original on X ↗",
    views=[
        dict(cls="opt", tag="Optimistic", date="2026-12-25", handle="@the_defi_report", role="",
             summary="Selling pressure is easing. Loss-takers’ entity-adjusted realized losses are down 82% from their early-December peak, and realized profits sent to exchanges are down 93%, sitting 31% below pre-capitulation levels. But ETFs still see net outflows — their holdings are 5.7% of BTC supply, down from a 6.8% peak. Selling is easing, yet ETF money is still leaving.",
             plain="People selling at a loss have fallen sharply. But money is still leaving ETFs."),
        dict(cls="opt", tag="Optimistic · On-chain", date="2026-12-25", handle="@gaah_im", role="",
             summary='Since the October 2025 high, price has made lower lows, but its 200-day price <a class="pulse-term" href="#pulseGlossary">Z-score</a> has made higher lows — a bullish divergence. The final lows of 2015, 2018 and 2022 on daily closes all came with this same divergence. The Dec 5 daily low (−3.06) was above November 2025 (−3.66).',
             plain="Prices went lower, but the “how far below average” score got less bad. The last three big bottoms looked the same."),
        dict(cls="neu", tag="Neutral · Watching", date="2026-12-26", handle="@LimWiseman", role="",
             summary='At 06:56 KST on Dec 26, Bitcoin was around $49,400, up 1.7% on the day and testing $50,000. Fear &amp; Greed held at 15 (extreme fear), US spot ETFs saw about $282M net inflow on Dec 24, and <a class="pulse-term" href="#pulseGlossary">dominance</a> edged up to 54.4%. Short-term resistance $50,500~$51,000, support $48,000~$48,500. ETF flows have turned positive and the post-Christmas bounce is being tested — watching in extreme fear.',
             plain="Price is knocking on $50,000 while the fear index stays at 15 (very scared). Money came into ETFs. $50,500~51,000 is the ceiling and $48,000~48,500 the floor while watching."),
        dict(cls="def", tag="Defensive · Data check", date="2026-12-26", handle="@JoeBitcoin_", role="",
             summary="Santa-rally narrative check: BTC tapped $50,681 on Coinbase but slipped back to about $49,336 on thin holiday volume — 24h spot ~11.9K BTC, 39% below its 30-day average. The Christmas Eve ETF inflow of $281.7M (FBTC +$140.8M, IBIT +$135.7M) only nudged the holiday week to +$7.6M, and December US spot ETFs are still down $1.7B after a record −$6.2B in November. Deribit’s ~$9.3B options expiry settled at $49,697.15 — 17% below the $60K max pain — leaving every call from $50K up worthless, with Fear &amp; Greed stuck at 15.",
             plain="It touched $50,000, but volume is almost 40% below usual. Money out of ETFs this month (−$1.7B) is still larger, and the fear index is still 15."),
        dict(cls="def", tag="Defensive · History", date="2026-12-26", handle="@RatesAndCrypto", role="",
             summary="A check against Glassnode’s history: its Dec 22 report flagged $51,000 as the key holiday test — “Clearing $50,000 gets the holiday headline. Holding above $51,000 once real liquidity returns is the actual trade.” Of 15 prior crashes Glassnode tracked, 12 produced an upside breakout but 6 of those 12 failed within three months; of 7 large crashes since 2018, 6 closed below their initial low within three months (by less than 1% to more than 20%).",
             plain="In the past, many “this is the bottom” bounces sank again within three months. The real confirmation is holding above $51,000."),
    ],
    cross_h="Short-term views are noise — judge with the long-term indicators",
    cross_lead="Today’s X views are <strong>optimistic 40% · neutral 20% · defensive 40%</strong> — optimistic and defensive are neck and neck. Cross-check where we stand on BT Cycle’s three long-term indicators.",
    cross_cards=[("/en/bottom.html", "Bottom", "Bottom similarity score", "How close to a bottom on long-term indicators →"),
                 ("/en/peak.html", "Peak", "Overheat score", "How overheated by long-term indicators →"),
                 ("/en/halving.html", "Halving", "Halving position", "Where we are in the 4-year cycle →")],
    operator_note="<strong>Operator\u2019s note</strong> — Short-term noise is loud, but check real trading decisions against the long-term indicators (bottom · overheat) as well.",
    faq_h="Frequently asked questions",
    faq=[
        ("How are the market pulse’s optimistic, neutral and defensive percentages calculated?",
         "We sampled the 5 public posts about market direction on X (Twitter) from Dec 25–26, 2026, and classified them as optimistic 2 (40%), neutral·watching 1 (20%), cautious·defensive 2 (40%). With only 5 posts (n=5), there is no statistical representativeness; it is a reference indicator for reading the market mood."),
        ("Why did Bitcoin rise or fall today?",
         "The upside came from US spot ETFs drawing +$281.7M net inflow on Dec 24 (FBTC +$140.8M, IBIT +$135.7M, a second straight day) as Bitcoin reclaimed $50,000 on Christmas Day and tapped $50,681 on Coinbase. On the other side, about $9.3B of Deribit options settled at $49,697.15 at 17:00 KST on Dec 25 — 17% below the $60,000 max pain, leaving every call from $50,000 up worthless — and volume was 39% below its 30-day average, giving back to around $49,300. December spot ETF flows are still −$1.7B."),
        ("Can I decide to trade based on the market pulse alone?",
         "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle’s long-term indicators — bottom similarity (bottom.html), overheat score (peak.html) and halving position (halving.html). This page is not investment advice."),
        ("Where can I check the original source of the figures and quotes?",
         "Each view card’s ‘View original on X’ button takes you straight to that X post. The figures are the values shown in public posts as of 07:15 KST on 2026-12-26; prices and flow indicators may change afterwards."),
    ],
    faq3_html='No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle\u2019s long-term indicators — <a href="/en/bottom.html">bottom similarity</a>, <a href="/en/peak.html">overheat score</a> and <a href="/en/halving.html">halving position</a>. This page is not investment advice.',
    disc_title="Investor notice · Sources",
    disc='This page is information summarising 5 posts publicly available on X (Twitter) on Dec 25–26, 2026 and is not investment advice nor a recommendation to buy or sell. A sample of n=5 has no statistical representativeness. Open the <strong>View original on X</strong> link on each view card to check the original text and context. Quoted figures are as shown in the original posts and may change afterwards. Crypto assets are high-risk and you can lose your entire principal. <a href="/en/about.html#disclaimer">Full disclaimer</a>',
    foot_brand="Free tools and guides for reading the Bitcoin cycle in numbers. Not a buy signal — a calculator so you can decide for yourself.",
    foot_tools_h="Tools",
    foot_tools=[("/en/", "Cycle dashboard"), ("/en/pulse.html", "Today\u2019s market pulse"), ("/en/bottom.html", "Bottom dashboard"),
                ("/en/peak.html", "Peak predictor"), ("/en/cashflow.html", "Cashflow calculator (FIRE)"), ("/en/why-bitcoin.html", "Why Bitcoin"),
                ("/en/strategies.html", "Strategies &amp; backtest"), ("/en/wallets.html", "Wallets comparison"),
                ("/en/halving.html", "Halving &amp; cycle"), ("/en/altcoins.html", "Altcoin top 30")],
    foot_site_h="Site",
    foot_site=[("/en/guides/", "Guides"), ("/en/about.html", "About &amp; data sources"), ("/contact.html", "Contact")],
    foot_privacy=("/en/privacy.html", "Privacy policy"), foot_terms=("/en/terms.html", "Terms of use"),
    foot_disc="For information only; not investment advice. Prices may be delayed or inaccurate. © <span data-year>2026</span> BT Cycle. All rights reserved.",
    foot_bottom_l="Market pulse sources: 5 public X posts of Dec 25–26, 2026 (original link on each card) · sample n=5",
    foot_links=[("/en/privacy.html", "Privacy"), ("/en/terms.html", "Terms"), ("/en/about.html", "Operator"),
                ("/en/about.html#verification", "Methodology"), ("/en/about.html#sources", "Data sources"),
                ("/en/about.html#disclaimer", "Disclaimer")],
)

T["de"] = dict(
    title="Warum bewegte sich Bitcoin heute? Marktpuls auf einen Blick | BT Cycle",
    desc="Warum Bitcoin heute stieg oder fiel und wie die Anlegerstimmung ist — jeden Morgen in einem Bild und 3 Zeilen einfach erklärt. Optimistisch 40% · Neutral 20% · Defensiv 40%.",
    keywords="Bitcoin Marktpuls, Bitcoin Stimmung, warum Bitcoin heute, X Twitter Stimmen, Bitcoin Markttemperatur, Santarally, Optionsverfall Abrechnung, Spot-ETF Nettozufluss, Fear und Greed Index, Max Pain",
    author="Chiyong Kim | Betreiber von BT Cycle",
    tw_title="Bitcoin-Marktpuls: Warum Bitcoin heute bewegte | BT Cycle",
    tw_desc="Gründe für Bitcoins Anstieg und Rückfall und die Anlegerstimmung, ohne Fachjargon in einem Bild und 3 Zeilen erklärt.",
    art_headline="Warum sich Bitcoin heute bewegte — Marktpuls aus 5 X-Stimmen (2026-12-26)",
    art_desc="Ein Stimmungsbild des Marktes: 5 öffentliche X-Posts (Twitter) vom 25.–26.12.2026, geteilt in optimistisch, neutral und defensiv, mit heutiger Markttemperatur, Gründen für die Bewegung und Kapitalfluss-Punkten.",
    art_about="Bitcoin-Marktstimmung",
    bc2="Marktpuls",
    skip="Zum Inhalt springen", menu_open="Menü öffnen", nav_aria="Hauptmenü", lang_aria="Sprache",
    nav=[("/de/", "Dashboard"), ("/de/pulse.html", "Puls"), ("/de/bottom.html", "Boden"),
         ("/de/peak.html", "Top"), ("/de/halving.html", "Halving"), ("/de/wallets.html", "Wallets"),
         ("/de/altcoins.html", "Altcoins"), ("/de/cashflow.html", "Cashflow"),
         ("/de/why-bitcoin.html", "Warum Bitcoin"), ("/de/guides/", "Guides"),
         ("/de/about.html", "Über"), ("/contact.html", "Kontakt")],
    eyebrow="Bitcoin Market Pulse · 2026-12-26",
    h1='Bitcoin heute: <span class="hl">Warum</span> bewegte er sich?',
    lead='Wir haben 5 öffentliche Marktmeinungen auf X (Twitter) vom 25.–26.12.2026 gesammelt und in <strong>optimistisch, neutral und defensiv</strong> geteilt. Die Stichprobe ist klein (n=5) — bitte nur als Anhaltspunkt für die Stimmung lesen. Unbekannte Begriffe stehen unten im <a class="pulse-term" href="#easy-picture">einfachen Bild-Guide</a> in einer Zeile erklärt.',
    stamp1="Stand 2026-12-26 07:15 KST", stamp2="Öffentliche X-Posts, Stichprobe n=5", stamp3="Keine Anlageberatung",
    gauge_k="Heutige Markttemperatur",
    gauge_verdict='<span class="hl">Optimistisch und Defensiv</span> gleichauf',
    gauge_n="Stichprobe n=5 · 25.–26.12.2026",
    gauge_aria="Thermometer der Marktmeinungen: optimistisch 2 Posts 40%, neutral 1 Post 20%, defensiv 2 Posts 40% — optimistisch und defensiv gleichauf",
    gauge_read="Optimistisch und Defensiv liegen mit je <strong>40%</strong> gleichauf, neutral nur bei 20%. Der Sprung über $50,000 an Weihnachten und der ETF-Zufluss von +$281.7M am 24.12. stützen die optimistische Seite — dünnes Feiertagsvolumen und Glassnodes historische Warnung, dass der Boden noch nicht bestätigt ist, halten die defensive Seite am Leben.",
    l_opt="Optimistisch", l_neu="Neutral", l_def="Defensiv",
    l_opt_n="2 Posts", l_neu_n="1 Post", l_def_n="2 Posts",
    why_h="Warum stieg und fiel es heute",
    why_p="Gründe für den Anstieg · Gründe für den Rückzug · Kapitalfluss — in drei Karten.",
    up_badge="↑ Grund für den Anstieg", up_k="Intraday-Hoch", up_num="$50,681",
    up_p='Am <strong>24.12.</strong> zogen US-<a class="pulse-term" href="#pulseGlossary"><strong>Spot-ETFs</strong></a> den zweiten Tag in Folge <strong class="nowrap">+$281.7M</strong> Nettozufluss an (FBTC +$140.8M, IBIT +$135.7M), und Bitcoin <strong>eroberte an Weihnachten $50,000 zurück</strong> — im dünnen Feiertagshandel bis <strong class="nowrap">$50,681</strong> auf Coinbase, erstmals seit zwei Wochen wieder über $50,000.',
    down_badge="↓ Grund für den Rückzug", down_k="Nach der Verfallsabrechnung", down_num="$49,697",
    down_p='Am <strong>25.12. um 17:00 KST</strong> wurden rund <strong class="nowrap">$9.3B</strong> Deribit-BTC-<a class="pulse-term" href="#pulseGlossary">Optionen</a> bei <strong class="nowrap">$49,697.15</strong> abgerechnet — <strong>17% unter dem <a class="pulse-term" href="#pulseGlossary">Max Pain</a> von $60,000</strong>; alle Calls ab $50,000 verfielen wertlos. Wegen des dünnen Feiertagsvolumens (24h Spot ~11.9K BTC, <strong class="nowrap">−39%</strong> unter dem 30-Tage-Schnitt) hielt der Kurs $50,000 nicht und rutschte auf rund $49,300 zurück.',
    flow_badge="⇄ Kapitalfluss", flow_k="ETF-Nettozufluss am 24.12. · Dezember weiter negativ", flow_num="+$281.7M",
    flow_p='Am <strong>24.12.</strong> nahmen US-Spot-ETFs <strong class="nowrap">+$281.7M</strong> netto auf (FBTC +$140.8M, IBIT +$135.7M) — der zweite Zuflusstag in Folge. Doch die Feiertagswoche ist kaum positiv (<strong class="nowrap">+$7.6M</strong>) und der Dezember steht nach einem Rekordabfluss von <strong class="nowrap">−$6.2B</strong> im November noch bei <strong class="nowrap">−$1.7B</strong>. ETFs halten 5.7% des BTC-Angebots (Hoch: 6.8%). Fear &amp; Greed bei <strong>15 (extreme Angst)</strong>, <a class="pulse-term" href="#pulseGlossary">Dominanz</a> 54.4%.',
    easy_eyebrow="Easy Picture Guide",
    easy_h="Heutige Bild-Erklärung — ganz einfach",
    easy_p='Die schwierigen Zahlen kurz beiseitelegen und zuerst <strong>ein Bild + einfache Worte</strong> ansehen.',
    easy_badge="Bildstand 2026-12-26 07:15 KST",
    infog=dict(
        kicker="Bitcoin einfach erklärt",
        title="Santarally — echt oder nicht? Drei Zahlen prüfen",
        sub="An Weihnachten eroberte Bitcoin $50,000 zurück, jetzt liegt es bei rund $50,000 — drei Zahlen zeigen, ob dieser Anstieg echt ist.",
        b1_h="1. Kurs: über $50,000 — aber die Hürde liegt bei $51,000",
        b1_note="Bis $50,681 auf Coinbase getippt, jetzt bei rund $50,000 (+2.1% in 24 Stunden).",
        lad_high_e="↑ Hürde (Hoch 9.12. · Glassnode $51,000)",
        lad_high_v="$51,100",
        lad_now_e="● Jetzt (07:14 KST)",
        lad_now_v="ca. $50,000",
        lad_low_e="↓ Unterstützung (kurzfristig)",
        lad_low_v="$48,000~48,500",
        b1_aria="Hürde $51,100 · jetzt ca. $50,000 · Unterstützung $48,000~48,500",
        b1_key="Kernpunkt: $50,000 ist nur eine psychologische Linie — der echte Test ist, ob es nach Rückkehr echter Liquidität über $51,000 hält.",
        b2_h="2. Volumen: nur 61% des Normalniveaus",
        b2_note="Wegen der Weihnachtsfeiertage liegt das 24h-Spotvolumen bei rund 11.9K BTC — 39% unter dem 30-Tage-Schnitt.",
        m_have="Heute 61%",
        m_gap="Fehlt 39%",
        m_aria="Volumen 61% des Normalniveaus, 39% fehlen",
        cap_left="↑ 24h Spot 11.9K BTC",
        cap_right="↓ −39% vs. 30-Tage-Schnitt",
        b3_h="3. ETF-Geld: an einem Tag rein, im Monat noch raus",
        b3_note="US-Spot-ETF-Nettozufluss am 24.12. (2. Tag in Folge) vs. Dezember kumuliert netto raus",
        d_plus_e="24.12. ein Tag (FBTC +$140.8M · IBIT +$135.7M)",
        d_plus_v="+$281.7M",
        d_minus_e="Dezember kumuliert (nach −$6.2B im Nov.)",
        d_minus_v="−$1.7B",
        d_aria="24.12. ein Tag +$281.7M, Dezember kumuliert −$1.7B",
        b4_h="So liest man es jetzt",
        c1_t="Kurs: muss $51,000~$51,100 überschreiten und halten",
        c1_d="Die Feiertagshürde, die Glassnode nannte. Bis dahin kann es eine Rallye innerhalb der Range bleiben.",
        c2_t="Volumen und ETF-Geld müssen nachziehen",
        c2_d="Heutiges Volumen 61% des Normalniveaus. Dezember-ETFs −$1.7B — schauen Sie, ob Zuflüsse mehrere Tage anhalten.",
        c3_t="On-Chain wird es langsam besser",
        c3_d="MVRV 0.97 (nahe Einstiegskurs) · SOPR 0.99 (nahe Break-even); Verlustverkäufe 82% unter Anfang Dezember.",
        foot="Einfaches Erklär-Bild · Keine Anlageberatung · Stand 2026-12-26 07:15 KST",
    ),
    figcap="Abbildung 1. Santarally-Check — intraday <strong>$50,681</strong> → rund <strong>$50,000</strong>, Hürde <strong>$51,100</strong> · Volumen bei <strong>61%</strong> des Normalniveaus (−39%) · ETF am 24.12. <strong>+$281.7M</strong> vs. Dezember kumuliert <strong>−$1.7B</strong>. Zahlen mit Stand 2026-12-26 07:15 KST.",
    sum_k="3-Sekunden-Zusammenfassung",
    sum1_b="An Weihnachten eroberte Bitcoin $50,000 zurück. Intraday-Hoch: $50,681.", sum1_s="Jetzt liegt der Kurs bei rund $50,000. Die Hürde, die über einen echten Umbruch entscheidet, ist $51,000~$51,100.",
    sum2_b="Doch das Volumen liegt nur bei 61% des Normalniveaus.", sum2_s="24h Spot 11.9K BTC — <em>39% unter</em> dem 30-Tage-Schnitt im dünnen Feiertagshandel.",
    sum3_b="ETFs nahmen an einem Tag +$281.7M auf, doch der Dezember steht noch bei −$1.7B.", sum3_s="Der 24.12. war ein willkommener Zufluss, der Monat aber noch netto negativ. Fear &amp; Greed bei 15 (extreme Angst).",
    gloss_title="Schwierige Begriffe, in einer Zeile einfach",
    gloss=[
        ("Call / Put", "Call = Wette auf „steigt“ · Put = Wette auf „fällt“"),
           ("Max Pain", "Der Kurs, bei dem Optionsverkäufer am meisten verdienen. Er zieht den Kurs dorthin"),
           ("Optionsverfall", "An einem festen Termin enden Optionskontrakte und werden in Cash abgerechnet. Rund um den Verfall schwankt der Kurs oft"),
           ("Spot-ETF", "Bitcoin-Produkt über ein Wertpapierdepot. Nettozufluss = Geld kommt rein, Nettoabfluss = Geld geht raus"),
           ("MVRV (0.97)", "Zeigt, ob der Kurs über oder unter dem durchschnittlichen Einkaufspreis liegt. Unter 1 = Durchschnitt hält Verlust"),
           ("SOPR (0.99)", "Zeigt, ob Verkäufer mit Gewinn oder Verlust verkauft haben. Unter 1 = mehr Verkäufe mit Verlust"),
           ("Z-Score (200 Tage, −3.06)", "Zeigt in Standardabweichungen, wie weit der Kurs vom Durchschnitt entfernt ist. −3 = sehr weit darunter"),
           ("Dominanz (54.4%)", "Anteil (%) von Bitcoin am gesamten Krypto-Markt. Sinkt sie, verteilt sich Geld auf Altcoins")],
    views_h="5 Stimmen von Personen und Institutionen",
    views_p="Kernpunkte öffentlicher X-Posts vom 25.–26.12.2026 — öffnen Sie <strong>Original auf X ansehen</strong> auf jeder Karte, um direkt nachzulesen.",
    views_badge="n=5 Stichprobe",
    plain="Einfach gesagt", src="Original auf X ansehen ↗",
    views=[
        dict(cls="opt", tag="Optimistisch", date="2026-12-25", handle="@the_defi_report", role="",
             summary="Der Verkaufsdruck lässt nach. Die realisierten Verluste der Verlustverkäufer (entity-adjusted) liegen 82% unter dem Höchststand Anfang Dezember, und die an Börsen gesendeten realisierten Gewinne sind um 93% gefallen — 31% unter dem Niveau vor der Kapitulation. Die ETFs sehen aber weiter Nettoabflüsse und halten nur noch 5.7% des BTC-Angebots (Hoch: 6.8%): Der Verkauf lässt nach, doch ETF-Geld fließt noch ab.",
             plain="Wer mit Verlust verkauft hat, verkauft deutlich weniger. Aber aus den ETFs fließt noch Geld ab."),
        dict(cls="opt", tag="Optimistisch · On-Chain", date="2026-12-25", handle="@gaah_im", role="",
             summary='Seit dem Hoch im Oktober 2025 macht der Kurs tiefere Tiefs, der 200-Tage-Preis-<a class="pulse-term" href="#pulseGlossary">Z-Score</a> aber höhere Tiefs — eine bullische Divergenz. Die letzten Tiefs 2015, 2018 und 2022 kamen auf Tagesschlussbasis alle mit derselben Divergenz. Das Tagestief vom 5.12. (−3.06) lag über dem von November 2025 (−3.66).',
             plain="Der Kurs fiel tiefer, doch der „wie weit unter dem Durchschnitt“-Score wurde weniger schlimm. Die letzten drei großen Böden sahen genauso aus."),
        dict(cls="neu", tag="Neutral · Abwarten", date="2026-12-26", handle="@LimWiseman", role="",
             summary='Stand 26.12. 06:56 KST: Bitcoin um $49,400, +1.7% zum Vortag, testet $50,000. Fear &amp; Greed unverändert 15 (extreme Angst), US-Spot-ETFs am 24.12. rund $282M Nettozufluss, <a class="pulse-term" href="#pulseGlossary">Dominanz</a> leicht auf 54.4%. Kurzfristiger Widerstand $50,500~$51,000, Unterstützung $48,000~$48,500. ETF-Zuflüsse sind zurück und die Erholung nach Weihnachten wird getestet — in extremer Angst abwarten.',
             plain="Der Kurs klopft an $50,000, der Angstindex bleibt bei 15 (sehr große Angst). Geld kam über ETFs herein. $50,500~51,000 gilt als Decke, $48,000~48,500 als Boden — und man schaut zu."),
        dict(cls="def", tag="Defensiv · Faktencheck", date="2026-12-26", handle="@JoeBitcoin_", role="",
             summary="Santarally-Narrativcheck: BTC tippte auf Coinbase $50,681 an, rutschte aber bei dünnem Feiertagsvolumen auf rund $49,336 zurück — 24h Spot ~11.9K BTC, 39% unter dem 30-Tage-Schnitt. Der ETF-Zufluss an Heiligabend von $281.7M (FBTC +$140.8M, IBIT +$135.7M) hob die Feiertagswoche nur auf +$7.6M; US-Spot-ETFs stehen im Dezember nach einem Rekord von −$6.2B im November weiter bei −$1.7B. Der ~$9.3B-Optionsverfall bei Deribit rechnete zu $49,697.15 ab — 17% unter dem Max Pain von $60K —, sodass alle Calls ab $50K wertlos verfielen; Fear &amp; Greed bleibt bei 15.",
             plain="Es berührte $50,000, doch das Volumen liegt fast 40% unter normal. Das ETF-Geld, das diesen Monat abfloss (−$1.7B), ist noch größer, und der Angstindex ist weiter 15."),
        dict(cls="def", tag="Defensiv · Geschichte", date="2026-12-26", handle="@RatesAndCrypto", role="",
             summary="Ein Abgleich mit Glassnodes Historie: Der Bericht vom 22.12. nannte $51,000 als die entscheidende Feiertagsprüfung — „Clearing $50,000 gets the holiday headline. Holding above $51,000 once real liquidity returns is the actual trade.“ Von 15 früheren Crashs, die Glassnode verfolgte, folgte bei 12 ein Ausbruch nach oben, doch 6 davon scheiterten innerhalb von drei Monaten; von 7 großen Crashs seit 2018 schlossen 6 innerhalb von drei Monaten unter ihrem ersten Tief (um weniger als 1% bis über 20%).",
             plain="Früher sanken viele „Das ist der Boden“-Erholungen innerhalb von drei Monaten noch tiefer. Die echte Bestätigung ist, über $51,000 zu halten."),
    ],
    cross_h="Kurzfristige Stimmen sind Lärm — urteilen Sie mit den Langfrist-Indikatoren",
    cross_lead="Die heutigen X-Stimmen sind <strong>optimistisch 40% · neutral 20% · defensiv 40%</strong> — optimistisch und defensiv liegen gleichauf. Prüfen Sie unsere Lage mit den drei Langfrist-Indikatoren von BT Cycle gegen.",
    cross_cards=[("/de/bottom.html", "Boden", "Bodenähnlichkeits-Score", "Nähe zum Boden aus Langfrist-Indikatoren →"),
                 ("/de/peak.html", "Top", "Überhitzungs-Score", "Überhitzung aus Langfrist-Indikatoren →"),
                 ("/de/halving.html", "Halving", "Halving-Position", "Wo wir im 4-Jahres-Zyklus stehen →")],
    operator_note="<strong>Notiz des Betreibers</strong> — Kurzfristiger Lärm ist laut, aber echte Handelsentscheidungen bitte auch gegen die Langfrist-Indikatoren (Boden · Überhitzung) prüfen.",
    faq_h="Häufige Fragen",
    faq=[
        ("Wie werden die Prozentwerte optimistisch, neutral und defensiv im Marktpuls berechnet?",
         "Als Stichprobe dienten 5 öffentliche Posts zur Marktrichtung auf X (Twitter) vom 25.–26.12.2026; eingeteilt in optimistisch 2 (40%), neutral/abwarten 1 (20%), vorsichtig/defensiv 2 (40%). Bei nur 5 Posts (n=5) gibt es keine statistische Repräsentativität — es ist ein Referenzwert für die Marktstimmung."),
        ("Warum stieg oder fiel Bitcoin heute?",
         "Anstieg: US-Spot-ETFs zogen am 24.12. +$281.7M Nettozufluss an (FBTC +$140.8M, IBIT +$135.7M, zweiter Tag in Folge), Bitcoin eroberte an Weihnachten $50,000 zurück und tippte auf Coinbase $50,681 an. Rückfall: Rund $9.3B Deribit-Optionen wurden am 25.12. um 17:00 KST bei $49,697.15 abgerechnet — 17% unter dem Max Pain von $60,000, alle Calls ab $50,000 verfielen wertlos — und das Volumen lag 39% unter dem 30-Tage-Schnitt, zurück auf rund $49,300. Die Dezember-ETF-Flüsse stehen weiter bei −$1.7B."),
        ("Kann ich allein anhand des Marktpulses über Käufe und Verkäufe entscheiden?",
         "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche Entscheidung mit den Langfrist-Indikatoren von BT Cycle — Bodenähnlichkeit (bottom.html), Überhitzungs-Score (peak.html), Halving-Position (halving.html) — gegenprüfen. Diese Seite ist keine Anlageberatung."),
        ("Wo kann ich die zitierten Zahlen und Aussagen im Original prüfen?",
         "Über die Schaltfläche ‘Original auf X ansehen’ auf jeder Stimmenkarte gelangt man direkt zum jeweiligen X-Post. Die Zahlen sind die in öffentlichen Posts angezeigten Werte mit Stand 2026-12-26 07:15 KST; Preise und Kapitalflussdaten können sich danach ändern."),
    ],
    faq3_html='Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche Entscheidung mit den Langfrist-Indikatoren von BT Cycle — <a href="/de/bottom.html">Bodenähnlichkeit</a>, <a href="/de/peak.html">Überhitzungs-Score</a>, <a href="/de/halving.html">Halving-Position</a> — gegenprüfen. Diese Seite ist keine Anlageberatung.',
    disc_title="Anlegerhinweis · Quellenangabe",
    disc='Diese Seite ist eine Informationsauswertung von 5 öffentlich auf X (Twitter) am 25.–26.12.2026 geposteten Beiträgen und keine Anlageberatung oder Kauf-/Verkaufsempfehlung. Eine Stichprobe von n=5 ist nicht statistisch repräsentativ. Über den Link <strong>Original auf X ansehen</strong> auf jeder Karte können Sie Originaltext und Kontext direkt prüfen. Die zitierten Zahlen entsprechen den Angaben in den Originalposts und können sich danach ändern. Kryptoanlagen sind hochriskant; ein Totalverlust des Einsatzes ist möglich. <a href="/de/about.html#disclaimer">Vollständiger Haftungshinweis</a>',
    foot_brand="Kostenlose Werkzeuge und Guides, um den Bitcoin-Zyklus in Zahlen zu lesen. Kein Kaufsignal — ein Rechner, damit Sie selbst entscheiden können.",
    foot_tools_h="Werkzeuge",
    foot_tools=[("/de/", "Zyklus-Dashboard"), ("/de/pulse.html", "Heutiger Marktpuls"), ("/de/bottom.html", "Boden-Dashboard"),
                ("/de/peak.html", "Top-Prognose"), ("/de/cashflow.html", "Cashflow-Rechner (FIRE)"), ("/de/why-bitcoin.html", "Warum Bitcoin"),
                ("/de/strategies.html", "Strategien &amp; Backtest"), ("/de/wallets.html", "Wallets-Vergleich"),
                ("/de/halving.html", "Halving &amp; Zyklus"), ("/de/altcoins.html", "Altcoins Top 30")],
    foot_site_h="Seite",
    foot_site=[("/de/guides/", "Guides"), ("/de/about.html", "Über die Seite &amp; Datenquellen"), ("/contact.html", "Kontakt")],
    foot_privacy=("/de/privacy.html", "Datenschutzerklärung"), foot_terms=("/de/terms.html", "Nutzungsbedingungen"),
    foot_disc="Nur zu Informationszwecken, keine Anlageberatung. Angezeigte Preise können verzögert oder ungenau sein. © <span data-year>2026</span> BT Cycle. Alle Rechte vorbehalten.",
    foot_bottom_l="Marktpuls-Quellen: 5 öffentliche X-Posts vom 25.–26.12.2026 (Original-Link auf jeder Karte) · Stichprobe n=5",
    foot_links=[("/de/privacy.html", "Datenschutz"), ("/de/terms.html", "Nutzungsbedingungen"), ("/de/about.html", "Betreiber"),
                ("/de/about.html#verification", "Methodik"), ("/de/about.html#sources", "Datenquellen"),
                ("/de/about.html#disclaimer", "Haftungshinweis")],
)

T["ja"] = dict(
    title="ビットコインは今日なぜ動いた？ 市場心理をひと目で | BT Cycle",
    desc="今日ビットコインが上がった・下がった理由と投資家心理を、図と3行でやさしく解説する毎朝のブリーフィング。楽観 40%・中立 20%・防御 40%。",
    keywords="ビットコイン 市場パルス, ビットコイン 心理, 今日 ビットコイン 理由, X みんなの見方, ビットコイン 市場温度, サンタラリー, オプション満期 清算, 現物ETF 純流入, 恐怖貪欲指数, マックスペイン",
    author="Chiyong Kim | BT Cycle 運営者",
    tw_title="ビットコイン市場パルス：今日なぜ動いた？ | BT Cycle",
    tw_desc="ビットコイン上昇・下落の理由と投資家心理を、むずかしい言葉なしで図と3行でやさしく見る毎朝のブリーフィングです。",
    art_headline="今日のビットコインはなぜ動いたか — Xの見方5件から見る市場パルス（2026-12-26）",
    art_desc="2026-12-25~26のX（Twitter）公開投稿5件を楽観・中立・防御に分け、今日の市場温度と上がった・下がった理由、需給のポイントをまとめた市場心理スナップショット。",
    art_about="ビットコインの市場心理",
    bc2="市場パルス",
    skip="本文へスキップ", menu_open="メニューを開く", nav_aria="メインメニュー", lang_aria="言語",
    nav=[("/ja/", "ダッシュボード"), ("/ja/pulse.html", "パルス"), ("/ja/bottom.html", "底値"),
         ("/ja/peak.html", "天井"), ("/ja/halving.html", "半減期"), ("/ja/wallets.html", "ウォレット比較"),
         ("/ja/altcoins.html", "アルトコイン"), ("/ja/cashflow.html", "キャッシュフロー"),
         ("/ja/why-bitcoin.html", "ビットコイン入門"), ("/ja/guides/", "ガイド"),
         ("/ja/about.html", "このサイト"), ("/contact.html", "お問い合わせ")],
    eyebrow="Bitcoin Market Pulse · 2026-12-26",
    h1='今日のビットコイン、<span class="hl">なぜ</span>動いた？',
    lead='X（Twitter）に2026-12-25~26に公開された市場の見方5件を集め、<strong>楽観・中立・防御</strong>に分けました。件数が少ない（n=5）ので、雰囲気を読む参考としてだけ見てください。初めての用語は下の<a class="pulse-term" href="#easy-picture">やさしい図解</a>で一行にまとめています。',
    stamp1="基準 2026-12-26 07:15 KST", stamp2="X 公開投稿サンプル n=5", stamp3="投資助言ではありません",
    gauge_k="今日の市場温度",
    gauge_verdict='<span class="hl">楽観と防御が拮抗</span>',
    gauge_n="サンプル n=5 · 2026-12-25~26",
    gauge_aria="市場の見方の温度計：楽観 2件 40%、中立 1件 20%、防御 2件 40% で楽観と防御が拮抗",
    gauge_read="楽観と防御が<strong>40%ずつで並び</strong>、中立は20%にとどまりました。クリスマスに$50,000を再び超え、12/24のETFに+$281.7Mが入ったことは楽観材料。一方で、休日の薄い出来高と「底はまだ確認されていない」というグラスノードの歴史的な警告が防御材料として残っています。",
    l_opt="楽観", l_neu="中立", l_def="防御",
    l_opt_n="2件", l_neu_n="1件", l_def_n="2件",
    why_h="今日なぜ上がった・下がった",
    why_p="上がった材料 · 戻された材料 · 需給 — 3枚でまとめました。",
    up_badge="↑ 上がった理由", up_k="日中高値", up_num="$50,681",
    up_p='<strong>12/24の米現物ETF</strong>に<strong class="nowrap">+$281.7M</strong>の純流入（FBTC +$140.8M、IBIT +$135.7M）が2日連続で入り、クリスマスの薄い取引のなかビットコインが<strong>$50,000を奪回</strong>。コインベースで日中<strong class="nowrap">$50,681</strong>までタッチし、2週間ぶりに$50,000台を回復しました。',
    down_badge="↓ 戻された理由", down_k="満期清算のあと", down_num="$49,697",
    down_p='<strong>12/25 17:00 KST</strong>、デリビットのBTC<a class="pulse-term" href="#pulseGlossary">オプション</a>約<strong class="nowrap">$9.3B</strong>が<strong class="nowrap">$49,697.15</strong>で清算されました — <strong>$60,000の<a class="pulse-term" href="#pulseGlossary">マックスペイン</a>を17%下回る</strong>水準で、$50,000以上のコールはすべて無価値になりました。休日の薄い出来高（24時間現物 約11.9K BTC、30日平均比<strong class="nowrap">−39%</strong>）もあり、$50,000を保てず$49,300付近まで戻しました。',
    flow_badge="⇄ 需給ポイント", flow_k="12/24 ETF純流入 · 12月累計はまだマイナス", flow_num="+$281.7M",
    flow_p='<strong>12/24</strong>の米現物ETFは<strong class="nowrap">+$281.7M</strong>の純流入（FBTC +$140.8M、IBIT +$135.7M）で2日連続の流入となりました。ただ休日の週はようやくプラス（<strong class="nowrap">+$7.6M</strong>）、12月累計は11月の記録的な<strong class="nowrap">−$6.2B</strong>流出のあと依然<strong class="nowrap">−$1.7B</strong>です。ETFの保有量はBTC供給の5.7%（ピーク6.8%）。恐怖貪欲指数は<strong>15（極端な恐怖）</strong>、<a class="pulse-term" href="#pulseGlossary">ドミナンス</a>54.4%。',
    easy_eyebrow="Easy Picture Guide",
    easy_h="今日のやさしい図解",
    easy_p='難しい数字はいったん脇に置いて、<strong>図1枚＋やさしい言葉</strong>で先に見ます。',
    easy_badge="図の基準 2026-12-26 07:15 KST",
    infog=dict(
        kicker="やさしいビットコイン用語",
        title="サンタラリー、本物？ 3つの数字で確認",
        sub="クリスマスに$50,000を再び超え、今は約$50,000 — 本物の反発か、3つの数字で見ます。",
        b1_h="1. 価格：$50,000は超えたが、関門は$51,000",
        b1_note="コインベースで日中$50,681までタッチ、今は約$50,000（24時間 +2.1%）。",
        lad_high_e="↑ 関門（12/9高値 · グラスノード $51,000）",
        lad_high_v="$51,100",
        lad_now_e="● 今（07:14 KST）",
        lad_now_v="約$50,000",
        lad_low_e="↓ サポート（短期）",
        lad_low_v="$48,000~48,500",
        b1_aria="関門 $51,100 · 今 約$50,000 · サポート $48,000~48,500",
        b1_key="ポイント：$50,000は心理的な線にすぎません — 実際の流動性が戻ったあと$51,000を上回って保てるかが本当の試金石です。",
        b2_h="2. 出来高：普段の61%しかない",
        b2_note="クリスマス連休で24時間現物出来高は約11.9K BTC — 30日平均より39%少ないです。",
        m_have="今日 61%",
        m_gap="不足 39%",
        m_aria="出来高 普段の61%、不足39%",
        cap_left="↑ 24時間現物 11.9K BTC",
        cap_right="↓ 30日平均比 −39%",
        b3_h="3. ETFマネー：1日は入ったが、月ではまだ流出",
        b3_note="12/24 米現物ETF純流入（2日連続） vs 12月累計純流出",
        d_plus_e="12/24 1日（FBTC +$140.8M · IBIT +$135.7M）",
        d_plus_v="+$281.7M",
        d_minus_e="12月累計（11月 −$6.2Bのあと）",
        d_minus_v="−$1.7B",
        d_aria="12/24 1日 +$281.7M、12月累計 −$1.7B",
        b4_h="では今はどう見ればいい？",
        c1_t="価格：$51,000~$51,100を超えて保てるか",
        c1_d="グラスノードが挙げた連休の関門。それまではレンジ内の反発かもしれません。",
        c2_t="出来高とETFマネーが続くか",
        c2_d="今日の出来高は普段の61%。12月のETFは−$1.7B — 流入が数日続くかを見ます。",
        c3_t="オンチェーンは少しずつ改善中",
        c3_d="MVRV 0.97（平均購入価格付近）· SOPR 0.99（損益分岐付近）、損失売りは12月初旬より−82%。",
        foot="やさしい解説インフォグラフィック · 投資助言ではありません · 2026-12-26 07:15 KST 基準",
    ),
    figcap="図1. サンタラリー点検 — 日中<strong>$50,681</strong> → 約<strong>$50,000</strong>、関門<strong>$51,100</strong> · 出来高は普段の<strong>61%</strong>（−39%）· 12/24 ETF <strong>+$281.7M</strong> vs 12月累計<strong>−$1.7B</strong>。数字は2026-12-26 07:15 KST基準です。",
    sum_k="3秒まとめ",
    sum1_b="クリスマスにビットコインが$50,000を奪回しました。日中高値は$50,681。", sum1_s="今は約$50,000付近。本当の転換かどうかを分ける関門は$51,000~$51,100です。",
    sum2_b="でも出来高は普段の61%しかありません。", sum2_s="24時間現物は11.9K BTC — 30日平均より<em>39%少ない</em>休日の薄い取引です。",
    sum3_b="ETFは1日で+$281.7M入りましたが、12月はまだ−$1.7B。", sum3_s="12/24の流入は歓迎ですが、月合計はまだ流出中。恐怖貪欲指数は15（極端な恐怖）です。",
    gloss_title="難しい用語を一行でやさしく",
    gloss=[
        ("コール / プット", "コール＝「上がる」に賭けるもの · プット＝「下がる」に賭けるもの"),
           ("マックスペイン", "オプションを売った側が最も儲かる価格。価格をそちらへ引っ張ります"),
           ("オプション満期", "決まった日に契約が終わり現金で精算されること。満期の前後は価格が揺れやすいです"),
           ("現物ETF", "証券口座で買えるビットコイン商品。純流入＝お金が入る、純流出＝お金が出る"),
           ("MVRV（0.97）", "今の価格がみんなの平均購入価格より高いか低いかを見る指標。1を下回ると平均は含み損"),
           ("SOPR（0.99）", "売った人が利益だったか損失だったかを見る指標。1を下回ると損失売りのほうが多い"),
           ("Zスコア（200日、−3.06）", "価格が平均からどれだけ離れているかを標準偏差で表した点数。−3はかなり下という意味"),
           ("ドミナンス（54.4%）", "コイン市場全体でビットコインが占める割合（%）。下がるとお金がアルトコインに広がる意味")],
    views_h="人物・機関の見方 5",
    views_p="2026-12-25~26 X公開投稿の要旨 — 各カードの<strong>Xの原文を見る</strong>から直接確認してください。",
    views_badge="n=5 サンプル",
    plain="やさしく言うと", src="Xの原文を見る ↗",
    views=[
        dict(cls="opt", tag="楽観", date="2026-12-25", handle="@the_defi_report", role="",
             summary="売り圧力が和らいでいます。損失売りの実現損失（エンティティ調整）は12月初旬のピークから82%減り、取引所へ送られる実現利益も93%減って、投げ売り（capitulation）直前の水準より31%低いです。ただETFは依然として純流出で、保有量はBTC供給の5.7%（ピーク6.8%）に低下 — 売りは減ってもETFのお金はまだ出ています。",
             plain="損して売る人は大きく減りました。ただETFからはまだお金が出ています。"),
        dict(cls="opt", tag="楽観 · オンチェーン", date="2026-12-25", handle="@gaah_im", role="",
             summary='2025年10月の高値以降、価格は安値切り下げを続けていますが、200日価格<a class="pulse-term" href="#pulseGlossary">Zスコア</a>は切り上げています — 強気のダイバージェンスです。2015・2018・2022年の日足終値の最終底もすべて同じダイバージェンスを伴って出ました。12/5の日足安値（−3.06）は2025年11月（−3.66）より高い水準です。',
             plain="価格は下がりましたが、「平均からどれだけ下か」の点数は良くなっています。過去3回の大きな底も同じ形でした。"),
        dict(cls="neu", tag="中立 · 様子見", date="2026-12-26", handle="@LimWiseman", role="",
             summary='12/26 06:56 KST時点、ビットコインは$49,400付近（前日比+1.7%）で$50,000をテスト中。恐怖強欲指数15（極端な恐怖）を維持、12/24の米現物ETFは約$282Mの純流入、<a class="pulse-term" href="#pulseGlossary">ドミナンス</a>は54.4%へ小幅上昇。短期レジスタンス$50,500~$51,000、サポート$48,000~$48,500。ETFの流入転換とクリスマス後の戻りを試すなか、極端な恐怖のなかで様子見です。',
             plain="価格は$50,000の扉を叩き、恐怖指数は15（とても怖い）のまま。ETFにはお金が入りました。$50,500~51,000を天井、$48,000~48,500を底と見て見守っています。"),
        dict(cls="def", tag="防御 · データ検証", date="2026-12-26", handle="@JoeBitcoin_", role="",
             summary="サンタラリーのナラティブ検証：コインベースで$50,681までタッチしましたが、休日の薄い出来高（24時間現物 約11.9K BTC、30日平均比−39%）のなか$49,336付近まで戻されました。イブのETF流入$281.7M（FBTC +$140.8M、IBIT +$135.7M）で休日の週はようやく+$7.6M、米現物ETFは11月の記録的な−$6.2Bのあと12月も−$1.7Bです。デリビットの約$9.3Bオプション満期は$49,697.15で清算 — $60Kのマックスペインを17%下回り、$50K以上のコールはすべて無価値になりました。恐怖強欲指数は15のままです。",
             plain="いったん$50,000を付けましたが、出来高は普段より40%近く少ない。今月ETFから出たお金（−$1.7B）の方がまだ大きく、恐怖指数は15のままです。"),
        dict(cls="def", tag="防御 · 歴史", date="2026-12-26", handle="@RatesAndCrypto", role="",
             summary="グラスノードの歴史と照らし合わせました。12/22のレポートは$51,000を連休の重要な試金石として挙げ、「$50,000を抜くのは休日の見出し、実際の流動性が戻ったあと$51,000以上を保てるかが本当の取引だ」としています。グラスノードが追った過去15回の暴落のうち12回は上抜けが起きましたが、そのうち6回は3か月以内に失敗し、2018年以降の大きな暴落7回のうち6回は3か月以内に最初の安値を下回って引けました（下げ幅は1%未満から20%超まで）。",
             plain="過去にも「これが底」という反発が3か月以内にさらに下げた例が多くありました。本当の確認は$51,000より上で保てるかです。"),
    ],
    cross_h="短期の見方はノイズ、判断は長期指標と一緒に",
    cross_lead="今日のXの見方は<strong>楽観40% · 中立20% · 防御40%</strong>で、楽観と防御が拮抗しています。BT Cycleの長期指標3種で今の位置をクロスチェックしてください。",
    cross_cards=[("/ja/bottom.html", "底値予測", "底値類似度スコア", "長期指標で見る底値への近さ →"),
                 ("/ja/peak.html", "天井予測", "過熱スコア", "長期指標で見る過熱度合い →"),
                 ("/ja/halving.html", "半減期", "半減期ポジション", "4年サイクルでの今の位置 →")],
    operator_note="<strong>運営者メモ</strong> — 短期のノイズはうるさいものの、実際の売買判断は長期指標（底値・過熱）と一緒にクロスチェックしてください。",
    faq_h="よくある質問",
    faq=[
        ("市場パルスの楽観・中立・防御の割合はどう計算していますか？",
         "2026-12-25~26にX（Twitter）で公開された市場の方向に関する投稿5件をサンプルとし、楽観2件（40%）、中立・様子見1件（20%）、慎重・防御2件（40%）に分類しました。サンプルが5件（n=5）しかなく統計的な代表性はありませんが、市場の雰囲気を読む参考指標です。"),
        ("今日ビットコインが上がった・下がった理由は何ですか？",
         "上がった材料は、12/24の米現物ETFに+$281.7Mの純流入（FBTC +$140.8M、IBIT +$135.7M、2日連続）が入ったことと、クリスマスに$50,000を奪回しコインベースで$50,681までタッチしたことです。反対に、12/25 17:00 KSTにデリビットの約$9.3Bオプションが$49,697.15で清算され（$60,000のマックスペインより17%下、$50,000以上のコールはすべて無価値）、出来高も30日平均より39%少なかったため$49,300付近まで戻しました。12月のETF累計は依然−$1.7Bです。"),
        ("市場パルスだけを見て売買を判断してもいいですか？",
         "いいえ。市場パルスは短期の見方とニュース材料をまとめた参考資料です。実際の判断はBT Cycleの長期指標である底値類似度（bottom.html）、過熱スコア（peak.html）、半減期ポジション（halving.html）と一緒にクロスチェックしてください。このページは投資助言ではありません。"),
        ("引用した数値と発言の原文はどこで確認できますか？",
         "各見方カードの「Xの原文を見る」ボタンから該当のX投稿へ直接移動できます。数値は2026-12-26 07:15 KST時点で公開投稿に表示された値で、その後の価格・需給指標は変わる場合があります。"),
    ],
    faq3_html='いいえ。市場パルスは短期の見方とニュース材料をまとめた参考資料です。実際の判断はBT Cycleの長期指標である<a href="/ja/bottom.html">底値類似度</a>、<a href="/ja/peak.html">過熱スコア</a>、<a href="/ja/halving.html">半減期ポジション</a>と一緒にクロスチェックしてください。このページは投資助言ではありません。',
    disc_title="投資上の注意 · 出典表示",
    disc='このページは2026-12-25~26にX（Twitter）で公開された5件の投稿を要約した情報提供資料であり、投資助言・売買の推奨ではありません。サンプルn=5には統計的な代表性がありません。各見方カードの<strong>Xの原文を見る</strong>リンクから原文と文脈を直接確認してください。引用した数値は元の投稿に表示された値に基づくもので、その後変わる場合があります。暗号資産は元本の全額を失う可能性がある高リスク資産です。<a href="/ja/about.html#disclaimer">免責事項全文</a>',
    foot_brand="ビットコインのサイクルを数字で読むための無料ツールとガイド。買いシグナルではなく、ご自身で判断するための計算機です。",
    foot_tools_h="ツール",
    foot_tools=[("/ja/", "サイクルダッシュボード"), ("/ja/pulse.html", "今日の市場パルス"), ("/ja/bottom.html", "底値ダッシュボード"),
                ("/ja/peak.html", "天井予測"), ("/ja/cashflow.html", "キャッシュフロー計算機（FIRE）"), ("/ja/why-bitcoin.html", "ビットコイン入門"),
                ("/ja/strategies.html", "戦略比較とバックテスト"), ("/ja/wallets.html", "ウォレット比較"),
                ("/ja/halving.html", "半減期とサイクル"), ("/ja/altcoins.html", "アルトコイン TOP30")],
    foot_site_h="サイト",
    foot_site=[("/ja/guides/", "ガイド"), ("/ja/about.html", "このサイトとデータ出典"), ("/contact.html", "お問い合わせ")],
    foot_privacy=("/ja/privacy.html", "プライバシーポリシー"), foot_terms=("/ja/terms.html", "利用規約"),
    foot_disc="情報提供のみを目的としており、投資勧誘ではありません。表示価格は遅延したり不正確な場合があります。© <span data-year>2026</span> BT Cycle. 無断転載を禁じます。",
    foot_bottom_l="市場パルスの出典：2026-12-25~26 の X 公開投稿 5 件（各カードの原文リンク）· サンプル n=5",
    foot_links=[("/ja/privacy.html", "プライバシー"), ("/ja/terms.html", "利用規約"), ("/ja/about.html", "運営者"),
                ("/ja/about.html#verification", "方法論"), ("/ja/about.html#sources", "データ出典"),
                ("/ja/about.html#disclaimer", "免責事項")],
)

T["es"] = dict(
    title="¿Por qué se movió Bitcoin hoy? Pulso del mercado de un vistazo | BT Cycle",
    desc="Por qué subió o bajó Bitcoin hoy y el sentimiento de los inversores — explicado cada mañana en una imagen y 3 líneas. Optimista 40% · Neutral 20% · Defensivo 40%.",
    keywords="pulso del mercado de Bitcoin, sentimiento de Bitcoin, por qué subió Bitcoin hoy, opiniones en X Twitter, temperatura del mercado de Bitcoin, rally de Santaclós, liquidación de vencimiento de opciones, ETF spot flujo neto, índice de miedo y codicia, max pain",
    author="Chiyong Kim | Operador de BT Cycle",
    tw_title="Pulso del mercado de Bitcoin: ¿por qué se movió hoy? | BT Cycle",
    tw_desc="Motivos de la subida y bajada de Bitcoin y el sentimiento de los inversores, explicados sin tecnicismos en una imagen y 3 líneas.",
    art_headline="¿Por qué se movió Bitcoin hoy? — pulso del mercado con 5 miradas de X (2026-12-26)",
    art_desc="Una instantánea del sentimiento del mercado: 5 publicaciones públicas en X (Twitter) del 25–26 de diciembre de 2026 divididas en optimista, neutral y defensivo, con la temperatura del mercado, los motivos del movimiento y los puntos de flujo.",
    art_about="sentimiento del mercado de Bitcoin",
    bc2="Pulso del mercado",
    skip="Saltar al contenido", menu_open="Abrir menú", nav_aria="Menú principal", lang_aria="Idioma",
    nav=[("/es/", "Panel"), ("/es/pulse.html", "Pulso"), ("/es/bottom.html", "Suelo"),
         ("/es/peak.html", "Techo"), ("/es/halving.html", "Halving"), ("/es/wallets.html", "Billeteras"),
         ("/es/altcoins.html", "Altcoins"), ("/es/cashflow.html", "Flujo de caja"),
         ("/es/why-bitcoin.html", "Por qué Bitcoin"), ("/es/guides/", "Guías"),
         ("/es/about.html", "Acerca de"), ("/contact.html", "Contacto")],
    eyebrow="Pulso del mercado de Bitcoin · 2026-12-26",
    h1='Bitcoin hoy: <span class="hl">¿por qué</span> se movió?',
    lead='Reunimos 5 opiniones públicas de mercado publicadas en X (Twitter) entre el 25 y 26 de diciembre de 2026 y las dividimos en <strong>optimista, neutral y defensivo</strong>. La muestra es pequeña (n=5), así que tómelo solo como referencia del ambiente. Los términos que aparecen por primera vez están explicados en una línea en la <a class="pulse-term" href="#easy-picture">guía con imágenes fáciles</a> de abajo.',
    stamp1="Corte 2026-12-26 07:15 KST", stamp2="Publicaciones públicas en X, muestra n=5", stamp3="No es asesoramiento de inversión",
    gauge_k="Temperatura del mercado de hoy",
    gauge_verdict='<span class="hl">Optimista y defensivo</span> empatados',
    gauge_n="Muestra n=5 · 25–26 dic 2026",
    gauge_aria="Termómetro de opiniones del mercado: optimista 2 publicaciones 40%, neutral 1 publicación 20%, defensivo 2 publicaciones 40% — optimista y defensivo empatados",
    gauge_read="Optimista y Defensivo empatan con <strong>40%</strong> cada uno, y Neutral queda en solo 20%. El regreso por encima de $50,000 en Navidad y la entrada de +$281.7M en los ETF el 24/12 respaldan el lado optimista, mientras el bajo volumen festivo y la advertencia histórica de Glassnode de que el suelo podría no estar confirmado mantienen vivo el lado defensivo.",
    l_opt="Optimista", l_neu="Neutral", l_def="Defensivo",
    l_opt_n="2 publicaciones", l_neu_n="1 publicación", l_def_n="2 publicaciones",
    why_h="Por qué subió y bajó hoy",
    why_p="Lo que lo subió · lo que lo devolvió · el flujo — en tres tarjetas.",
    up_badge="↑ Por qué subió", up_k="Máximo intradía", up_num="$50,681",
    up_p='El <strong>24/12</strong> los <a class="pulse-term" href="#pulseGlossary"><strong>ETF spot</strong></a> de EE. UU. registraron <strong class="nowrap">+$281.7M</strong> de entrada neta (FBTC +$140.8M, IBIT +$135.7M), segundo día seguido, y Bitcoin <strong>recuperó los $50,000 en Navidad</strong> con poco volumen festivo — tocó <strong class="nowrap">$50,681</strong> en Coinbase, por encima de $50,000 por primera vez en dos semanas.',
    down_badge="↓ Por qué se devolvió", down_k="Tras la liquidación del vencimiento", down_num="$49,697",
    down_p='El <strong>25/12 a las 17:00 KST</strong>, unas <strong class="nowrap">$9.3B</strong> en <a class="pulse-term" href="#pulseGlossary">opciones</a> de BTC de Deribit se liquidaron en <strong class="nowrap">$49,697.15</strong> — <strong>17% por debajo del <a class="pulse-term" href="#pulseGlossary">max pain</a> de $60,000</strong>, dejando sin valor todas las call desde $50,000. Con poco volumen festivo (24h spot ~11.9K BTC, <strong class="nowrap">−39%</strong> frente al promedio de 30 días), el precio no sostuvo $50,000 y volvió a unos $49,300.',
    flow_badge="⇄ Punto de flujo", flow_k="Entrada neta ETF del 24/12 · diciembre sigue negativo", flow_num="+$281.7M",
    flow_p='El <strong>24/12</strong> los ETF spot de EE. UU. recibieron <strong class="nowrap">+$281.7M</strong> netos (FBTC +$140.8M, IBIT +$135.7M), segundo día de entrada seguido; aun así la semana festiva apenas queda positiva (<strong class="nowrap">+$7.6M</strong>) y diciembre acumula <strong class="nowrap">−$1.7B</strong> tras el récord de <strong class="nowrap">−$6.2B</strong> en noviembre. Los ETF tienen el 5.7% del suministro de BTC (máximo: 6.8%). Miedo y Codicia en <strong>15 (miedo extremo)</strong>, <a class="pulse-term" href="#pulseGlossary">dominancia</a> 54.4%.',
    easy_eyebrow="Easy Picture Guide",
    easy_h="La guía fácil en imágenes de hoy",
    easy_p='Deje los números difíciles por un momento y mire primero <strong>una imagen + palabras sencillas</strong>.',
    easy_badge="Imagen con corte 2026-12-26 07:15 KST",
    infog=dict(
        kicker="Bitcoin en palabras simples",
        title="¿Rally de Santaclós, de verdad? 3 números para comprobarlo",
        sub="En Navidad volvió a superar los $50,000 y ahora ronda $50,000 — tres números dicen si este rebote es real.",
        b1_h="1. Precio: superó $50,000, pero la puerta es $51,000",
        b1_note="Tocó $50,681 en Coinbase y ahora ronda $50,000 (+2.1% en 24 horas).",
        lad_high_e="↑ Puerta (máximo del 9/12 · Glassnode $51,000)",
        lad_high_v="$51,100",
        lad_now_e="● Ahora (07:14 KST)",
        lad_now_v="unos $50,000",
        lad_low_e="↓ Soporte (corto plazo)",
        lad_low_v="$48,000~48,500",
        b1_aria="Puerta $51,100 · ahora unos $50,000 · soporte $48,000~48,500",
        b1_key="Clave: $50,000 es solo una línea psicológica — la prueba real es sostener más de $51,000 cuando vuelva la liquidez de verdad.",
        b2_h="2. Volumen: solo el 61% de lo normal",
        b2_note="Por las fiestas navideñas, el volumen spot de 24h es de unos 11.9K BTC — 39% menos que su promedio de 30 días.",
        m_have="Hoy 61%",
        m_gap="Falta 39%",
        m_aria="Volumen 61% de lo normal, falta 39%",
        cap_left="↑ 24h spot 11.9K BTC",
        cap_right="↓ −39% vs promedio de 30 días",
        b3_h="3. Dinero de ETF: entra un día, en el mes aún sale",
        b3_note="Entrada neta de ETF spot de EE. UU. el 24/12 (2.º día seguido) vs salida neta acumulada de diciembre",
        d_plus_e="24/12 un día (FBTC +$140.8M · IBIT +$135.7M)",
        d_plus_v="+$281.7M",
        d_minus_e="Acumulado de diciembre (tras −$6.2B en nov.)",
        d_minus_v="−$1.7B",
        d_aria="24/12 un día +$281.7M, acumulado de diciembre −$1.7B",
        b4_h="Entonces, ¿cómo se lee ahora?",
        c1_t="Precio: tiene que superar y sostener $51,000~$51,100",
        c1_d="La puerta de las fiestas que señaló Glassnode. Hasta entonces puede ser un rebote dentro del rango.",
        c2_t="El volumen y el dinero de los ETF tienen que acompañar",
        c2_d="El volumen de hoy es el 61% de lo normal. Los ETF de diciembre están en −$1.7B — mire si las entradas duran varios días.",
        c3_t="En cadena, va mejorando poco a poco",
        c3_d="MVRV 0.97 (cerca del precio medio de compra) · SOPR 0.99 (cerca del punto de equilibrio); las ventas con pérdida bajan 82% frente a principios de diciembre.",
        foot="Infografía en palabras simples · No es asesoramiento de inversión · Corte 2026-12-26 07:15 KST",
    ),
    figcap="Figura 1. Chequeo del rally de Santaclós — <strong>$50,681</strong> intradía → unos <strong>$50,000</strong>, puerta <strong>$51,100</strong> · volumen al <strong>61%</strong> de lo normal (−39%) · ETF del 24/12 <strong>+$281.7M</strong> vs acumulado de diciembre <strong>−$1.7B</strong>. Cifras con corte a 2026-12-26 07:15 KST.",
    sum_k="Resumen en 3 segundos",
    sum1_b="Bitcoin recuperó los $50,000 en Navidad. Máximo intradía: $50,681.", sum1_s="Ahora está cerca de $50,000. La puerta que decide si es un giro real es $51,000~$51,100.",
    sum2_b="Pero el volumen es solo el 61% de lo normal.", sum2_s="24h spot 11.9K BTC — <em>39% menos</em> que el promedio de 30 días en un mercado festivo débil.",
    sum3_b="Los ETF recibieron +$281.7M en un día, pero diciembre sigue en −$1.7B.", sum3_s="El 24/12 fue una entrada bienvenida, pero el mes sigue en salida neta. Miedo y Codicia en 15 (miedo extremo).",
    gloss_title="Términos difíciles, en una línea fácil",
    gloss=[
        ("Call / Put", "Call = apostar a que «sube» · Put = apostar a que «baja»"),
           ("Max Pain", "El precio en que los vendedores de opciones más ganan. Tira del precio hacia ese lado"),
           ("Vencimiento de opciones", "Un día fijo los contratos de opciones terminan y se liquidan en efectivo. Alrededor del vencimiento el precio suele moverse mucho"),
           ("ETF spot", "Producto de Bitcoin que se compra en una cuenta de valores. Entrada neta = entra dinero, salida neta = sale dinero"),
           ("MVRV (0.97)", "Indicador de si el precio actual está por encima o por debajo del precio medio de compra. Por debajo de 1, el promedio pierde"),
           ("SOPR (0.99)", "Indicador de si quien vendió ganó o perdió. Por debajo de 1, hay más gente vendiendo con pérdida"),
           ("Z-score (200 días, −3.06)", "Cuánto se aleja el precio de su promedio, en desviaciones estándar. −3 significa muy por debajo"),
           ("Dominancia (54.4%)", "Porcentaje (%) de Bitcoin en todo el mercado de cripto. Si baja, el dinero se reparte hacia las altcoins")],
    views_h="5 miradas de personas e instituciones",
    views_p="Resumen de publicaciones públicas en X del 25–26 de diciembre de 2026 — pulse <strong>Ver original en X</strong> en cada tarjeta para comprobarlo directamente.",
    views_badge="Muestra n=5",
    plain="En palabras simples", src="Ver original en X ↗",
    views=[
        dict(cls="opt", tag="Optimista", date="2026-12-25", handle="@the_defi_report", role="",
             summary="La presión de venta se está aliviando. Las pérdidas realizadas de quienes venden con pérdida (ajustadas por entidad) bajan 82% desde su pico de principios de diciembre, y las ganancias realizadas enviadas a los exchanges cayeron 93% — 31% por debajo de los niveles previos a la capitulación. Pero los ETF siguen con salidas netas y tienen el 5.7% del suministro de BTC (máximo: 6.8%): las ventas aflojan, pero el dinero de los ETF aún se va.",
             plain="Quienes vendían con pérdida han reducido mucho. Pero de los ETF todavía sale dinero."),
        dict(cls="opt", tag="Optimista · On-chain", date="2026-12-25", handle="@gaah_im", role="",
             summary='Desde el máximo de octubre de 2025 el precio hace mínimos más bajos, pero su <a class="pulse-term" href="#pulseGlossary">Z-score</a> de precio a 200 días hace mínimos más altos — una divergencia alcista. Los mínimos finales de 2015, 2018 y 2022 en cierres diarios llegaron con esta misma divergencia. El mínimo diario del 5/12 (−3.06) estuvo por encima del de noviembre de 2025 (−3.66).',
             plain="El precio bajó más, pero el puntaje de «cuánto por debajo del promedio» mejoró. Los últimos tres grandes suelos se vieron igual."),
        dict(cls="neu", tag="Neutral · Esperando", date="2026-12-26", handle="@LimWiseman", role="",
             summary='A las 06:56 KST del 26/12, Bitcoin rondaba $49,400 (+1.7% en el día) y probaba $50,000. Miedo y Codicia se mantiene en 15 (miedo extremo), los ETF spot de EE. UU. recibieron unos $282M netos el 24/12 y la <a class="pulse-term" href="#pulseGlossary">dominancia</a> subió levemente a 54.4%. Resistencia de corto plazo $50,500~$51,000, soporte $48,000~$48,500. Con el flujo de ETF de vuelta a positivo y el rebote de después de Navidad a prueba: a observar en medio del miedo extremo.',
             plain="El precio golpea $50,000 y el índice de miedo sigue en 15 (mucho miedo). Entró dinero por los ETF. $50,500~51,000 es techo y $48,000~48,500 es suelo; ahora toca mirar."),
        dict(cls="def", tag="Defensivo · Chequeo de datos", date="2026-12-26", handle="@JoeBitcoin_", role="",
             summary="Chequeo del relato del rally de Santaclós: BTC tocó $50,681 en Coinbase pero volvió a unos $49,336 con poco volumen festivo — 24h spot ~11.9K BTC, 39% menos que su promedio de 30 días. La entrada de ETF en Nochebuena de $281.7M (FBTC +$140.8M, IBIT +$135.7M) solo dejó la semana festiva en +$7.6M, y los ETF spot de EE. UU. siguen en −$1.7B en diciembre tras el récord de −$6.2B en noviembre. El vencimiento de ~$9.3B en opciones de Deribit se liquidó en $49,697.15 — 17% por debajo del max pain de $60K — dejando sin valor todas las call desde $50K, y Miedo y Codicia sigue en 15.",
             plain="Tocó $50,000, pero el volumen está casi 40% por debajo de lo normal. El dinero que salió de los ETF este mes (−$1.7B) sigue siendo mayor, y el índice de miedo sigue en 15."),
        dict(cls="def", tag="Defensivo · Historia", date="2026-12-26", handle="@RatesAndCrypto", role="",
             summary="Un chequeo con la historia de Glassnode: su informe del 22/12 señaló $51,000 como la prueba clave de las fiestas — «Clearing $50,000 gets the holiday headline. Holding above $51,000 once real liquidity returns is the actual trade.» De 15 caídas anteriores que Glassnode siguió, 12 tuvieron ruptura al alza pero 6 de esas 12 fracasaron en tres meses; de 7 grandes caídas desde 2018, 6 cerraron por debajo de su mínimo inicial en tres meses (desde menos de 1% hasta más de 20%).",
             plain="Antes, muchos rebotes de «este es el suelo» volvieron a hundirse en tres meses. La confirmación real es sostener más de $51,000."),
    ],
    cross_h="La mirada de corto plazo es ruido; juzgue con los indicadores de largo plazo",
    cross_lead="Las miradas de X de hoy son <strong>optimista 40% · neutral 20% · defensivo 40%</strong> — optimista y defensivo empatan. Compruebe dónde estamos con los tres indicadores de largo plazo de BT Cycle.",
    cross_cards=[("/es/bottom.html", "Suelo", "Puntuación de similitud con el suelo", "Cercanía al suelo según indicadores de largo plazo →"),
                 ("/es/peak.html", "Techo", "Puntuación de sobrecalentamiento", "Grado de sobrecalentamiento a largo plazo →"),
                 ("/es/halving.html", "Halving", "Posición del halving", "Dónde estamos en el ciclo de 4 años →")],
    operator_note="<strong>Nota del operador</strong> — El ruido de corto plazo es fuerte, pero cruce las decisiones reales con los indicadores de largo plazo (suelo · sobrecalentamiento).",
    faq_h="Preguntas frecuentes",
    faq=[
        ("¿Cómo se calculan los porcentajes optimista, neutral y defensivo del pulso del mercado?",
         "Tomamos como muestra 5 publicaciones públicas sobre la dirección del mercado en X (Twitter) del 25–26 de diciembre de 2026 y las clasificamos en optimista 2 (40%), neutral/en espera 1 (20%), cauteloso/defensivo 2 (40%). Con solo 5 publicaciones (n=5) no hay representatividad estadística; es un indicador de referencia para leer el ambiente del mercado."),
        ("¿Por qué subió o bajó Bitcoin hoy?",
         "Lo que lo subió: los ETF spot de EE. UU. recibieron +$281.7M netos el 24/12 (FBTC +$140.8M, IBIT +$135.7M, segundo día seguido), Bitcoin recuperó $50,000 en Navidad y tocó $50,681 en Coinbase. En contra: un vencimiento de unos $9.3B en opciones de Deribit se liquidó en $49,697.15 el 25/12 a las 17:00 KST — 17% por debajo del max pain de $60,000, dejando sin valor todas las call desde $50,000 — y el volumen fue 39% menor que el promedio de 30 días, devolviendo hacia $49,300. El acumulado de ETF de diciembre sigue en −$1.7B."),
        ("¿Puedo decidir compras o ventas mirando solo el pulso del mercado?",
         "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — similitud con el suelo (bottom.html), puntuación de sobrecalentamiento (peak.html), posición del halving (halving.html) — y esta página no es asesoramiento de inversión."),
        ("¿Dónde puedo ver el original de las cifras y declaraciones citadas?",
         "En el botón ‘Ver original en X’ de cada tarjeta de mirada pasa directamente a esa publicación de X. Las cifras son las que muestran las publicaciones públicas con corte a 2026-12-26 07:15 KST; los precios y datos de flujo pueden variar después."),
    ],
    faq3_html='No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — <a href="/es/bottom.html">similitud con el suelo</a>, <a href="/es/peak.html">puntuación de sobrecalentamiento</a>, <a href="/es/halving.html">posición del halving</a> — y esta página no es asesoramiento de inversión.',
    disc_title="Aviso al inversor · Fuentes",
    disc='Esta página es material informativo que resume 5 publicaciones públicas en X (Twitter) del 25–26 de diciembre de 2026 y no es asesoramiento de inversión ni recomendación de compra o venta. Una muestra n=5 no tiene representatividad estadística. En el enlace <strong>Ver original en X</strong> de cada tarjeta puede comprobar el texto y el contexto originales. Las cifras citadas se basan en los valores mostrados en las publicaciones originales y pueden cambiar después. Los criptoactivos son activos de alto riesgo en los que puede perder todo el capital. <a href="/es/about.html#disclaimer">Aviso legal completo</a>',
    foot_brand="Herramientas y guías gratuitas para leer el ciclo de Bitcoin en cifras. No es una señal de compra: es una calculadora para que decidas tú.",
    foot_tools_h="Herramientas",
    foot_tools=[("/es/", "Panel del ciclo"), ("/es/pulse.html", "Pulso del mercado de hoy"), ("/es/bottom.html", "Panel de suelo"),
                ("/es/peak.html", "Predictor de techo"), ("/es/cashflow.html", "Calculadora de flujo de caja (FIRE)"), ("/es/why-bitcoin.html", "Por qué Bitcoin"),
                ("/es/strategies.html", "Estrategias y backtest"), ("/es/wallets.html", "Comparación de billeteras"),
                ("/es/halving.html", "Halving y ciclo"), ("/es/altcoins.html", "Top 30 altcoins")],
    foot_site_h="Sitio",
    foot_site=[("/es/guides/", "Guías"), ("/es/about.html", "Acerca de y fuentes de datos"), ("/contact.html", "Contacto")],
    foot_privacy=("/es/privacy.html", "Política de privacidad"), foot_terms=("/es/terms.html", "Términos de uso"),
    foot_disc="Solo información; no es asesoramiento de inversión. Los precios pueden ir con retraso o ser inexactos. © <span data-year>2026</span> BT Cycle. Todos los derechos reservados.",
    foot_bottom_l="Fuentes del pulso del mercado: 5 publicaciones públicas en X del 25–26 de diciembre de 2026 (enlace original en cada tarjeta) · muestra n=5",
    foot_links=[("/es/privacy.html", "Privacidad"), ("/es/terms.html", "Términos"), ("/es/about.html", "Operador"),
                ("/es/about.html#verification", "Metodología"), ("/es/about.html#sources", "Fuentes de datos"),
                ("/es/about.html#disclaimer", "Aviso legal")],
)

T["zh"] = dict(
    title="比特币今天为什么涨跌？一眼看懂市场情绪 | BT Cycle",
    desc="用一张图和 3 句话轻松讲清今天比特币涨跌的原因与投资者情绪，每天早晨的观点简报。乐观 40% · 中性 20% · 防御 40%。",
    keywords="比特币市场脉搏, 比特币情绪, 比特币今天为什么, X 推特观点, 比特币市场温度, 圣诞行情, 期权到期结算, 现货 ETF 净流入, 恐惧贪婪指数, 最大痛点",
    author="Chiyong Kim | BT Cycle 运营者",
    tw_title="比特币市场脉搏：今天为什么动了？ | BT Cycle",
    tw_desc="比特币涨跌原因与投资者情绪，不用难词，用一张图和 3 句话轻松看懂的每日简报。",
    art_headline="今天的比特币为什么动了 — 从 X 的 5 条观点看市场脉搏（2026-12-26）",
    art_desc="把 2026-12-25~26 X（推特）公开的 5 条帖子分为乐观、中性、防御，整理今日市场温度、涨跌原因与资金流要点的市场情绪快照。",
    art_about="比特币市场情绪",
    bc2="市场脉搏",
    skip="跳至内容", menu_open="打开菜单", nav_aria="主菜单", lang_aria="语言",
    nav=[("/zh/", "仪表盘"), ("/zh/pulse.html", "市场脉搏"), ("/zh/bottom.html", "底部"),
         ("/zh/peak.html", "顶部"), ("/zh/halving.html", "减半"), ("/zh/wallets.html", "钱包"),
         ("/zh/altcoins.html", "山寨币"), ("/zh/cashflow.html", "现金流"),
         ("/zh/why-bitcoin.html", "为什么选择比特币"), ("/zh/guides/", "指南"),
         ("/zh/about.html", "关于"), ("/contact.html", "联系我们")],
    eyebrow="比特币市场脉搏 · 2026-12-26",
    h1='今天的比特币，<span class="hl">为什么</span>动了？',
    lead='我们收集了 2026-12-25~26 在 X（推特）上公开的 5 条市场观点，分为<strong>乐观、中性、防御</strong>。样本很小（n=5），请只作为了解市场氛围的参考。第一次见到的术语，下面<a class="pulse-term" href="#easy-picture">轻松图解</a>里都用一句话解释了。',
    stamp1="基准 2026-12-26 07:15 KST", stamp2="X 公开帖样本 n=5", stamp3="不是投资建议",
    gauge_k="今日市场温度",
    gauge_verdict='<span class="hl">乐观与防御</span>势均力敌',
    gauge_n="样本 n=5 · 2026-12-25~26",
    gauge_aria="市场观点温度计：乐观 2 条 40%，中性 1 条 20%，防御 2 条 40%，乐观与防御势均力敌",
    gauge_read="乐观和防御各占 <strong>40%</strong> 打成平手，中性只有 20%。圣诞节重新站上 $50,000 以及 12/24 ETF 净流入 +$281.7M 是乐观理由；而节假日稀薄的成交量和 Glassnode「底部可能还没确认」的历史警告，仍支撑着防御一方。",
    l_opt="乐观", l_neu="中性", l_def="防御",
    l_opt_n="2 条", l_neu_n="1 条", l_def_n="2 条",
    why_h="今天为什么涨跌",
    why_p="上涨的理由 · 回落的理由 · 资金流向 — 用 3 张卡片说清。",
    up_badge="↑ 上涨的理由", up_k="盘中高点", up_num="$50,681",
    up_p='<strong>12/24</strong> 美国<a class="pulse-term" href="#pulseGlossary"><strong>现货 ETF</strong></a>净流入 <strong class="nowrap">+$281.7M</strong>（FBTC +$140.8M，IBIT +$135.7M），连续第二个交易日；比特币<strong>在圣诞节重新站上 $50,000</strong>，在 Coinbase 盘中一度触及 <strong class="nowrap">$50,681</strong>，两周来首次回到 $50,000 上方。',
    down_badge="↓ 回落的理由", down_k="到期结算之后", down_num="$49,697",
    down_p='<strong>12/25 17:00 KST</strong>，Deribit 约 <strong class="nowrap">$9.3B</strong> 的 BTC <a class="pulse-term" href="#pulseGlossary">期权</a>在 <strong class="nowrap">$49,697.15</strong> 结算 — 比 <strong>$60,000 的<a class="pulse-term" href="#pulseGlossary">最大痛点</a>低 17%</strong>，$50,000 以上的看涨期权全部作废。叠加节假日稀薄的成交量（24 小时现货约 11.9K BTC，比 30 日均值 <strong class="nowrap">−39%</strong>），价格没能守住 $50,000，回落到 $49,300 附近。',
    flow_badge="⇄ 资金流要点", flow_k="12/24 ETF 净流入 · 12 月仍为净流出", flow_num="+$281.7M",
    flow_p='<strong>12/24</strong> 美国现货 ETF 净流入 <strong class="nowrap">+$281.7M</strong>（FBTC +$140.8M，IBIT +$135.7M），连续第二个交易日流入；但节假日这一周只是勉强转正（<strong class="nowrap">+$7.6M</strong>），12 月累计在 11 月创纪录的 <strong class="nowrap">−$6.2B</strong> 之后仍为 <strong class="nowrap">−$1.7B</strong>。ETF 持有 BTC 供应量的 5.7%（高点 6.8%）。恐惧贪婪指数 <strong>15（极度恐慌）</strong>，<a class="pulse-term" href="#pulseGlossary">主导地位</a> 54.4%。',
    easy_eyebrow="Easy Picture Guide",
    easy_h="今日轻松图解",
    easy_p='先把难懂的数字放一放，先用<strong>一张图 + 大白话</strong>来看。',
    easy_badge="图表基准 2026-12-26 07:15 KST",
    infog=dict(
        kicker="比特币轻松术语",
        title="圣诞行情是真的吗？用 3 个数字核实",
        sub="圣诞节重新站上 $50,000，现在约 $50,000 — 用三个数字看这波反弹是真是假。",
        b1_h="1. 价格：超了 $50,000，但关口在 $51,000",
        b1_note="在 Coinbase 盘中触及 $50,681，现在约 $50,000（24 小时 +2.1%）。",
        lad_high_e="↑ 关口（12/9 高点 · Glassnode $51,000）",
        lad_high_v="$51,100",
        lad_now_e="● 现在（07:14 KST）",
        lad_now_v="约 $50,000",
        lad_low_e="↓ 支撑（短期）",
        lad_low_v="$48,000~48,500",
        b1_aria="关口 $51,100 · 现在约 $50,000 · 支撑 $48,000~48,500",
        b1_key="重点：$50,000 只是心理线 — 真正的考验是真实流动性回来后能否守住 $51,000 上方。",
        b2_h="2. 成交量：只有平时的 61%",
        b2_note="圣诞节假期，24 小时现货成交量约 11.9K BTC — 比 30 日均值低 39%。",
        m_have="今天 61%",
        m_gap="少了 39%",
        m_aria="成交量 平时的61%，少了39%",
        cap_left="↑ 24 小时现货 11.9K BTC",
        cap_right="↓ 比 30 日均值 −39%",
        b3_h="3. ETF 资金：一天流入，一个月还在流出",
        b3_note="12/24 美国现货 ETF 净流入（连续第 2 天）vs 12 月累计净流出",
        d_plus_e="12/24 一天（FBTC +$140.8M · IBIT +$135.7M）",
        d_plus_v="+$281.7M",
        d_minus_e="12 月累计（11 月 −$6.2B 之后）",
        d_minus_v="−$1.7B",
        d_aria="12/24 一天 +$281.7M，12 月累计 −$1.7B",
        b4_h="那现在该怎么看？",
        c1_t="价格：要突破并守住 $51,000~$51,100",
        c1_d="Glassnode 点出的假期关口。在此之前，也可能只是区间内的反弹。",
        c2_t="成交量和 ETF 资金要跟上",
        c2_d="今天成交量是平时的 61%。12 月 ETF 是 −$1.7B — 看流入能不能连续几天。",
        c3_t="链上数据在慢慢变好",
        c3_d="MVRV 0.97（接近平均买入价）· SOPR 0.99（接近盈亏平衡），亏损卖出比 12 月初减少 82%。",
        foot="轻松图解 · 不是投资建议 · 基准 2026-12-26 07:15 KST",
    ),
    figcap="图 1. 圣诞行情检查 — 盘中 <strong>$50,681</strong> → 约 <strong>$50,000</strong>，关口 <strong>$51,100</strong> · 成交量为平时的 <strong>61%</strong>（−39%）· 12/24 ETF <strong>+$281.7M</strong> vs 12 月累计 <strong>−$1.7B</strong>。数字基准为 2026-12-26 07:15 KST。",
    sum_k="3 秒总结",
    sum1_b="比特币在圣诞节重新站上 $50,000。盘中高点 $50,681。", sum1_s="现在约 $50,000 附近。判断是不是真正反转的关口是 $51,000~$51,100。",
    sum2_b="但成交量只有平时的 61%。", sum2_s="24 小时现货 11.9K BTC — 比 30 日均值 <em>少 39%</em>，是节假日稀薄的成交。",
    sum3_b="ETF 一天流入 +$281.7M，但 12 月仍为 −$1.7B。", sum3_s="12/24 的流入值得高兴，但这个月合计仍在流出。恐惧贪婪指数是 15（极度恐慌）。",
    gloss_title="难懂的术语，一句话讲清",
    gloss=[
        ("看涨 / 看跌（Call / Put）", "看涨 = 押「涨」 · 看跌 = 押「跌」"),
           ("最大痛点（Max Pain）", "期权卖方赚得最多的价格。它会把价格往这边拉"),
           ("期权到期（Options expiry）", "到了约定的日子，期权合约结束并按现金结算。到期前后价格容易波动"),
           ("现货 ETF", "用证券账户买的比特币产品。净流入 = 钱进来，净流出 = 钱出去"),
           ("MVRV（0.97）", "看现价高于还是低于大家平均买入成本。低于 1 说明平均在亏"),
           ("SOPR（0.99）", "看卖的人是赚了还是亏了。低于 1 说明亏着卖的人更多"),
           ("Z 分数（200 日，−3.06）", "用标准差表示价格离平均有多远。−3 说明远低于平均"),
           ("主导地位（54.4%）", "比特币在整个币市里的占比（%）。下降意味着资金流向山寨币")],
    views_h="人物与机构的 5 个观点",
    views_p="2026-12-25~26 X 公开帖要点 — 点每张卡片的<strong>查看 X 原文</strong>直接确认。",
    views_badge="n=5 样本",
    plain="简单来说", src="查看 X 原文 ↗",
    views=[
        dict(cls="opt", tag="乐观", date="2026-12-25", handle="@the_defi_report", role="",
             summary="卖压正在缓解。亏损卖出者的已实现亏损（按实体调整）比 12 月初高点减少 82%，转到交易所的已实现利润减少 93%——比投降（capitulation）前水平低 31%。但 ETF 仍是净流出，持有量占 BTC 供应量的 5.7%（高点 6.8%）：卖盘在减少，但 ETF 的钱还在流出。",
             plain="亏着卖的人大幅减少了。但 ETF 里的钱还在流出。"),
        dict(cls="opt", tag="乐观 · 链上", date="2026-12-25", handle="@gaah_im", role="",
             summary='自 2025 年 10 月高点以来，价格不断创新低，但 200 日价格<a class="pulse-term" href="#pulseGlossary">Z 分数</a>却在抬高 — 这是看涨背离。2015、2018、2022 年的日线最终底部都伴随着同样的背离。12/5 的日线低点（−3.06）高于 2025 年 11 月（−3.66）。',
             plain="价格更低了，但「离平均有多远」的分数反而没那么差了。过去三次大底也是这样。"),
        dict(cls="neu", tag="中性 · 观望", date="2026-12-26", handle="@LimWiseman", role="",
             summary='12/26 06:56 KST，比特币在 $49,400 一线（较前日 +1.7%），正在测试 $50,000。恐惧贪婪指数维持 15（极度恐慌），12/24 美国现货 ETF 约 $282M 净流入，<a class="pulse-term" href="#pulseGlossary">主导地位</a>小幅升至 54.4%。短期阻力 $50,500~$51,000，支撑 $48,000~$48,500。ETF 资金转正、圣诞节后反弹接受检验，在极度恐慌中观望。',
             plain="价格在敲 $50,000 的门，恐慌指数还是 15（非常害怕）。ETF 进了一些钱。$50,500~51,000 看作天花板，$48,000~48,500 看作地板，正在观察。"),
        dict(cls="def", tag="防御 · 数据核查", date="2026-12-26", handle="@JoeBitcoin_", role="",
             summary="圣诞行情叙事核查：BTC 在 Coinbase 盘中触及 $50,681，但在稀薄的假期成交量（24 小时现货约 11.9K BTC，比 30 日均值 −39%）下回落到 $49,336 附近。平安夜 ETF 流入 $281.7M（FBTC +$140.8M，IBIT +$135.7M），只把节假日这一周拉到 +$7.6M；美国现货 ETF 在 11 月创纪录的 −$6.2B 之后，12 月仍为 −$1.7B。Deribit 约 $9.3B 期权到期在 $49,697.15 结算 — 比 $60K 最大痛点低 17% — $50K 以上的看涨期权全部作废；恐惧贪婪指数仍停在 15。",
             plain="它碰了 $50,000，但成交量比平时少了近 40%。这个月 ETF 流出的钱（−$1.7B）还更大，恐慌指数还是 15。"),
        dict(cls="def", tag="防御 · 历史", date="2026-12-26", handle="@RatesAndCrypto", role="",
             summary="对照 Glassnode 的历史：12/22 的报告把 $51,000 列为假期关键考验 —「站上 $50,000 只能上头条；真正流动性回来后守住 $51,000 才是真正的交易。」Glassnode 追踪的过去 15 次暴跌中，有 12 次出现向上突破，但其中 6 次在三个月内失败；2018 年以来 7 次大暴跌中，有 6 次在三个月内收于最初低点之下（跌幅从不到 1% 到超过 20%）。",
             plain="过去很多「这就是底」的反弹，三个月内又跌得更深。真正的确认是守住 $51,000 上方。"),
    ],
    cross_h="短期观点是噪音，判断要和长期指标一起看",
    cross_lead="今天的 X 观点是<strong>乐观 40% · 中性 20% · 防御 40%</strong>，乐观与防御势均力敌。用 BT Cycle 的 3 个长期指标交叉确认现在的位置。",
    cross_cards=[("/zh/bottom.html", "底部预测", "底部相似度分数", "长期指标看的底部接近度 →"),
                 ("/zh/peak.html", "顶部预测", "过热分数", "长期指标看的过热程度 →"),
                 ("/zh/halving.html", "减半", "减半位置", "在 4 年周期中的位置 →")],
    operator_note="<strong>运营者笔记</strong> — 短期噪音很吵，但真实的买卖判断请和长期指标（底部·过热）一起交叉确认。",
    faq_h="常见问题",
    faq=[
        ("市场脉搏的乐观、中性、防御比例是怎么计算的？",
         "以 2026-12-25~26 在 X（推特）上公开的 5 条市场方向相关帖子为样本，分类为乐观 2 条（40%）、中性·观望 1 条（20%）、谨慎·防御 2 条（40%）。样本只有 5 条（n=5），没有统计代表性，只是解读市场氛围的参考指标。"),
        ("今天比特币为什么涨跌？",
         "上涨的利好是 12/24 美国现货 ETF 净流入 +$281.7M（FBTC +$140.8M，IBIT +$135.7M，连续第 2 天），比特币在圣诞节重新站上 $50,000，并在 Coinbase 盘中触及 $50,681。相反，12/25 17:00 KST Deribit 约 $9.3B 期权在 $49,697.15 结算（比 $60,000 最大痛点低 17%，$50,000 以上看涨期权全部作废），成交量又比 30 日均值低 39%，回落到 $49,300 附近。12 月 ETF 累计仍为 −$1.7B。"),
        ("只看市场脉搏就能决定买卖吗？",
         "不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——底部相似度（bottom.html）、过热分数（peak.html）、减半位置（halving.html）——一起交叉确认，本页不是投资建议。"),
        ("引用的数字和言论原文在哪里查看？",
         "点每张观点卡片的「查看 X 原文」按钮可直接跳到对应的 X 帖子。数字是 2026-12-26 07:15 KST 公开帖上显示的值，之后价格与资金流指标可能变化。"),
    ],
    faq3_html='不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——<a href="/zh/bottom.html">底部相似度</a>、<a href="/zh/peak.html">过热分数</a>、<a href="/zh/halving.html">减半位置</a>——一起交叉确认，本页不是投资建议。',
    disc_title="投资提示 · 来源声明",
    disc='本页是汇总 2026-12-25~26 在 X（推特）上公开的 5 条帖子的信息资料，不是投资建议，也不是买卖推荐。样本 n=5 没有统计代表性。请通过各观点卡片的<strong>查看 X 原文</strong>链接直接确认原文和语境。引用的数字以原帖显示的值为主，之后可能变化。加密资产属于可能损失全部本金的高风险资产。<a href="/zh/about.html#disclaimer">完整免责声明</a>',
    foot_brand="用于阅读比特币周期数字的免费工具和指南。不是购买信号 - 一个计算器，以便您可以自己决定。",
    foot_tools_h="工具",
    foot_tools=[("/zh/", "周期仪表盘"), ("/zh/pulse.html", "今日市场脉搏"), ("/zh/bottom.html", "底部仪表盘"),
                ("/zh/peak.html", "峰值预测器"), ("/zh/cashflow.html", "现金流计算器（FIRE）"), ("/zh/why-bitcoin.html", "为什么选择比特币"),
                ("/zh/strategies.html", "策略与回测"), ("/zh/wallets.html", "钱包对比"),
                ("/zh/halving.html", "减半&amp;周期"), ("/zh/altcoins.html", "山寨币前 30 名")],
    foot_site_h="站点",
    foot_site=[("/zh/guides/", "指南"), ("/zh/about.html", "关于和数据来源"), ("/contact.html", "联系我们")],
    foot_privacy=("/zh/privacy.html", "隐私政策"), foot_terms=("/zh/terms.html", "使用条款"),
    foot_disc="仅供参考；不是投资建议。价格可能会延迟或不准确。 © <span data-year>2026</span> BT Cycle。版权所有。",
    foot_bottom_l="市场脉搏来源：2026-12-25~26 X 公开帖 5 条（各卡片原文链接）· 样本 n=5",
    foot_links=[("/zh/privacy.html", "隐私"), ("/zh/terms.html", "使用条款"), ("/zh/about.html", "运营者"),
                ("/zh/about.html#verification", "方法论"), ("/zh/about.html#sources", "数据来源"),
                ("/zh/about.html#disclaimer", "免责声明")],
)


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
                "datePublished": "2026-12-26",
                "dateModified": "2026-12-26",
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
    """순수 HTML/CSS '산타랠리 3가지 확인' 인포그래픽 (6개국어 공통 구조, 2026-12-26)."""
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
                <span class="is-have">{info["m_have"]}</span>
                <span class="is-gap">{info["m_gap"]}</span>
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
<meta property="article:published_time" content="2026-12-26T07:15:00+09:00">
<meta property="article:modified_time" content="2026-12-26T07:15:00+09:00">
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
            <span class="pulse-seg is-opt" style="width:40%"><b>40%</b></span>
            <span class="pulse-seg is-neu" style="width:20%"><b>20%</b></span>
            <span class="pulse-seg is-def" style="width:40%"><b>40%</b></span>
          </div>
          <ul class="pulse-legend">
            <li class="is-opt">
              <span class="pulse-legend-k"><i aria-hidden="true"></i>{d["l_opt"]}</span>
              <strong>40%<em>{d["l_opt_n"]}</em></strong>
            </li>
            <li class="is-neu">
              <span class="pulse-legend-k"><i aria-hidden="true"></i>{d["l_neu"]}</span>
              <strong>20%<em>{d["l_neu_n"]}</em></strong>
            </li>
            <li class="is-def">
              <span class="pulse-legend-k"><i aria-hidden="true"></i>{d["l_def"]}</span>
              <strong>40%<em>{d["l_def_n"]}</em></strong>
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
