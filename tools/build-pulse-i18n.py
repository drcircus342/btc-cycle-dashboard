#!/usr/bin/env python3
"""시장 펄스(pulse.html) 5개 외국어판 생성기 (en·de·ja·es·zh).

한국어 pulse.html(기준 2026-12-25 07:00 KST, 최신 커밋)의 구조·수치·X 원문 URL 5건·
기준 시각·면책 고지를 그대로 옮기고, '오늘의 쉬운 그림 해설'(옵션 만기 인포그래픽)은
한글 PNG 대신 순수 HTML/CSS 인포그래픽(.pulse-infog)으로 각 언어에 맞게 그린다.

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
    "https://x.com/the_defi_report/status/2136009793835811038",
    "https://x.com/LimWiseman/status/2136207486801846670",
    "https://x.com/gaah_im/status/2136205302798147683",
    "https://x.com/CryptoAvengerUK/status/2136170681830097200",
    "https://x.com/JoeBitcoin_/status/2135893999483232573",
]

# ---------------------------------------------------------------------------
# 언어별 문구
# ---------------------------------------------------------------------------
T = {}

T["en"] = dict(
    title="Why did Bitcoin move today? Market pulse at a glance | BT Cycle",
    desc="Today's reasons Bitcoin rose or fell, and investor sentiment — explained in one picture and 3 lines every morning. Optimistic 20% · Neutral 40% · Defensive 40%.",
    keywords="bitcoin market pulse, bitcoin sentiment, why did bitcoin move today, X twitter views, bitcoin market temperature, spot ETF net inflow, core PCE, January rate hike, Christmas options expiry",
    author="Chiyong Kim | BT Cycle operator",
    tw_title="Bitcoin Market Pulse: why Bitcoin moved today | BT Cycle",
    tw_desc="Bitcoin's rise and fall reasons and investor sentiment, explained without jargon in one picture and 3 lines every morning.",
    art_headline="Why Bitcoin moved today — market pulse from 5 X views (2026-12-25)",
    art_desc="A market-sentiment snapshot that splits 5 public X (Twitter) views from Dec 24–25, 2026 into optimistic, neutral and defensive, with today's market temperature, reasons for the move and flow points.",
    art_about="Bitcoin market sentiment",
    bc2="Market Pulse",
    skip="Skip to content", menu_open="Open menu", nav_aria="Main menu", lang_aria="Language",
    nav=[("/en/", "Dashboard"), ("/en/pulse.html", "Pulse"), ("/en/bottom.html", "Bottom"),
         ("/en/peak.html", "Peak"), ("/en/halving.html", "Halving"), ("/en/wallets.html", "Wallets"),
         ("/en/altcoins.html", "Altcoins"), ("/en/cashflow.html", "Cashflow"),
         ("/en/why-bitcoin.html", "Why Bitcoin"), ("/en/guides/", "Guides"),
         ("/en/about.html", "About"), ("/contact.html", "Contact")],
    eyebrow="Bitcoin Market Pulse · 2026-12-25",
    h1='Today\u2019s Bitcoin: <span class="hl">why</span> did it move?',
    lead='We gathered 5 public market views posted on X (Twitter) on Dec 24–25, 2026 and split them into <strong>optimistic, neutral and defensive</strong>. The sample is small (n=5), so please read it only as a reference for the mood. Unfamiliar terms are explained in one line in the <a class="pulse-term" href="#easy-picture">easy picture guide</a> below.',
    stamp1="As of 2026-12-25 07:00 KST", stamp2="X public posts sample n=5", stamp3="Not investment advice",
    gauge_k="Today\u2019s market temperature",
    gauge_verdict='<span class="hl">Defensive-leaning</span> balance',
    gauge_n="Sample n=5 · Dec 24–25, 2026",
    gauge_aria="Market view thermometer: optimistic 1 post 20%, neutral 2 posts 40%, defensive 2 posts 40% — a defensive-leaning balance",
    gauge_read='Defensive has the largest share at <strong>40%</strong> (tied with Neutral), while Optimistic accounts for only 20%. Price bounced to just under $50,000 intraday, but with today\u2019s options expiry and rate worries ahead, it is too early to call a direction.',
    l_opt="Optimistic", l_neu="Neutral", l_def="Defensive",
    l_opt_n="1 post", l_neu_n="2 posts", l_def_n="2 posts",
    why_h="Why it rose and fell today",
    why_p="The reasons it rose, the reasons it gave back, and flows — in three cards.",
    up_badge="↑ Why it rose", up_k="Intraday high", up_num="$49,950",
    up_p='The <strong>US–China trade truce extension</strong> pushed Wall Street to a record close (S&amp;P 500 7,430.93, +0.71%), and on <strong>Dec 23 spot ETFs</strong> snapped a two-day outflow streak and turned to <strong class="nowrap">+$19.82M</strong> net inflow, touching <strong class="nowrap">$49,950</strong> intraday.',
    down_badge="↓ Why it gave back", down_k="After the pullback", down_num="$48,340",
    down_p='November <a class="pulse-term" href="#pulseGlossary" title="US inflation index excluding food and energy"><strong>core PCE at 3.4%</strong></a><span class="pulse-gloss-inline">(inflation index excluding food and energy)</span> lifted the odds of a <strong>January rate hike to 85%</strong>, and December <a class="pulse-term" href="#pulseGlossary" title="Bitcoin product bought through a brokerage account"><strong>spot ETF</strong></a> net outflows (<strong class="nowrap">~$2B</strong>) continued, giving back to around <strong class="nowrap">$48,340</strong>.',
    flow_badge="⇄ Flow point", flow_k="Dec 23 ETF net inflow · today\u2019s options expiry", flow_num="+$19.82M",
    flow_p='On <strong>Dec 23</strong> spot ETFs snapped a two-day outflow streak (<strong class="nowrap">−$293.9M</strong>) and turned to <strong class="nowrap">+$19.82M</strong> net inflow (IBIT +$58.65M, GBTC −$39.21M). Still, the 5-day total is <strong class="nowrap">−$350.9M</strong> and December\u2019s cumulative <strong class="nowrap">−$1.98B</strong>. At <strong>17:00 KST today</strong>, about <strong class="nowrap">$12B</strong> of BTC options expire (<a class="pulse-term" href="#pulseGlossary">calls</a> 63%, <a class="pulse-term" href="#pulseGlossary">max pain</a> $60K) awaits.',
    easy_eyebrow="Easy Picture Guide",
    easy_h="Today\u2019s easy picture guide",
    easy_p='Put the hard numbers down for a moment and look first at <strong>one picture + plain words</strong>.',
    easy_badge="Picture as of 2026-12-25 07:25 KST",
    infog=dict(
        kicker="Bitcoin in plain words",
        title="Today\u2019s 17:00 options expiry, at a glance",
        sub="The day when about $12B of \u201cprice bets\u201d settle all at once",
        b1_h="1. Where did people place their bets? (Call 63% vs Put 37%)",
        b1_note="Six out of ten bet \u201cup!\u201d, four bet \u201cdown!\u201d.",
        b1_call="Call (up) 63%", b1_put="Put (down) 37%",
        b1_cap1="↑ More expected the price to rise", b1_cap2="↓ Downside bets are 37%",
        b2_h="2. Where is the $60K max pain compared with now?",
        b2_note="The price where option sellers earn the most = $60,000",
        now_lbl="Now here!", pain_lbl="Max Pain (sellers win)",
        gap="Gap +$11,700!",
        key="Key point: the current price is far below, so many \u201cup\u201d call options are close to expiring worthless!",
        b3_h="3. So what happens at 5 p.m. today?",
        c1_t="Brief swings around 17:00",
        c1_d="Expiry settlement volume piles in and can make short-term volatility spike up and down.",
        c2_t="It won\u2019t just reach $60K",
        c2_d="A +24% jump in one day by 5 p.m. is realistically hard.",
        c3_t="The real direction comes after expiry",
        c3_d="Once the heavy bets are cleared, fresh flows set the direction again.",
        foot="Plain-language infographic · Not investment advice · As of 2026-12-25 07:25 KST",
    ),
    figcap='Figure 1. Today\u2019s <strong>17:00 KST</strong> options expiry of about <strong>$12B</strong> at a glance — call 63% vs put 37%, max pain $60,000, current price $48,300. Figures in the picture are as of 2026-12-25 07:25 KST.',
    sum_k="3-second summary",
    sum1_b="People bet 63% on \u201cup\u201d (calls).", sum1_s="On the other side, 37% is on \u201cdown\u201d (puts).",
    sum2_b="The price where option sellers earn the most is $60,000.", sum2_s='The current price of $48,300 is a full <em>+$11,700</em> away. The closer the price gets, the stronger the pull toward it.',
    sum3_b="Around 17:00 today it may swing for a while.", sum3_s="Once expiry settlement ends, fresh flows set the direction again.",
    gloss_title="Hard terms, one line each",
    gloss=[("Call / Put", "Call = a bet that price goes up · Put = a bet that price goes down"),
           ("Max pain", "The price where option sellers earn the most. It pulls the price toward it"),
           ("Core PCE", "US inflation index excluding food and energy. High readings make rate hikes more likely"),
           ("Spot ETF", "A Bitcoin product bought through a brokerage account. Net inflow = money coming in, net outflow = money leaving"),
           ("MVRV (0.95)", "Whether today\u2019s price is above or below people\u2019s average purchase price. Below 1 means the average holder is at a loss"),
           ("SOPR", "Whether sellers sold at a profit or a loss. Below 1 means more people are selling at a loss"),
           ("Dominance", "Bitcoin\u2019s share (%) of the whole crypto market. Falling dominance means money is spreading into altcoins")],
    views_h="5 views from people and institutions",
    views_p='Key points from public X posts of Dec 24–25, 2026 — open <strong>View original on X</strong> on each card to check directly.',
    views_badge="n=5 sample",
    plain="In plain words", src="View original on X ↗",
    views=[
        dict(cls="opt", tag="Optimistic", date="2026-12-24", handle="@the_defi_report", role="",
             summary='Is the fear excessive? Institutions acknowledge the risk yet keep expanding digital assets and hiring; the mining hashrate is only −15.8% below last year\u2019s high; and BTC <a class="pulse-term" href="#pulseGlossary">dominance</a> at 54% is the lowest since December 2024, similar to past bear-market bottoms.',
             plain='People are scared, but big institutions haven\u2019t left Bitcoin yet. Bitcoin\u2019s share (dominance 54%) has also fallen to levels seen at past bottoms.'),
        dict(cls="neu", tag="Neutral · Watching", date="2026-12-25", handle="@LimWiseman", role="",
             summary='Bitcoin steady around $48,380, slightly higher than the previous day. Fear &amp; Greed held at 13 (extreme fear), US spot ETFs saw a small net inflow of about $20M on Dec 23, <a class="pulse-term" href="#pulseGlossary">dominance</a> held at 54.2%. Short-term resistance $49,500~$50,000, support $46,500~$47,000. After the bounce in thin Christmas liquidity: watching.',
             plain='Price is holding at $48,380 and the fear index is still 13 (very scared). A little money came in through ETFs. $49,500~50,000 is seen as the ceiling and $46,500~47,000 as the floor while watching.'),
        dict(cls="neu", tag="Neutral · On-chain", date="2026-12-24", handle="@gaah_im", role="Citing the Alphractal SOPR trend signal",
             summary='The two <a class="pulse-term" href="#pulseGlossary">SOPR</a> moving-average lines fell below 0.99 for the first time since early 2023, but have not crossed yet. In both past cycles the signal came after the bottom — after the Dec 12, 2018 low of $3,400, early Jan 2019 ~$3,800; after the Nov 21, 2022 low of $15,800, early Jan 2023 ~$17,100.',
             plain='More people are selling at a loss than at a profit (SOPR below 0.99). But in the past, that signal came after the bottom was already in.'),
        dict(cls="def", tag="Defensive · Cautious", date="2026-12-24", handle="@CryptoAvengerUK", role="",
             summary='BTC is on day 20 below the realized price (~$49.4K, <a class="pulse-term" href="#pulseGlossary">MVRV 0.95</a>). After breaking below MVRV 1.0, the last two bear markets ran 134 more days in 2018~19 (another −34%) and 179 more days in 2022~23 (another −29%). The view: MVRV&lt;1 is not a bottom button but where the pain starts.',
             plain='Today\u2019s price is below people\u2019s average purchase price (MVRV 0.95, day 20). In the past, after falling below 1, it kept dropping for another 4~6 months.'),
        dict(cls="def", tag="Defensive · Macro", date="2026-12-24", handle="@JoeBitcoin_", role="",
             summary='Dec 23 close $47,003 (−2.03%), and the November <a class="pulse-term" href="#pulseGlossary">PCE</a> lifted the odds of a January rate hike to 85%. Neutral to cautious outlook; the key is whether the daily close holds $46,600~$47,000. A recovery above $47,500 opens $48,100→$49,500; a breakdown below $46,600 opens $46,073→$45,500. December spot ETF net outflows are about $2B.',
             plain='Concern about rate hikes (PCE) has the mood cautious. The point to watch is whether today\u2019s close holds $46,600~47,000.'),
    ],
    cross_h="Short-term views are noise — judge with the long-term indicators",
    cross_lead="Today\u2019s X views lean defensive — <strong>optimistic 20% · neutral 40% · defensive 40%</strong>. Cross-check where we stand on BT Cycle\u2019s three long-term indicators.",
    cross_cards=[("/en/bottom.html", "Bottom", "Bottom similarity score", "How close to a bottom on long-term indicators →"),
                 ("/en/peak.html", "Peak", "Overheat score", "How overheated by long-term indicators →"),
                 ("/en/halving.html", "Halving", "Halving position", "Where we are in the 4-year cycle →")],
    operator_note="<strong>Operator\u2019s note</strong> — Short-term noise is loud, but check real trading decisions against the long-term indicators (bottom · overheat) as well.",
    faq_h="Frequently asked questions",
    faq=[
        ("How are the market pulse\u2019s optimistic, neutral and defensive percentages calculated?",
         "We sampled the 5 public posts about market direction on X (Twitter) from Dec 24–25, 2026, and classified them as optimistic 1 (20%), neutral·watching 2 (40%), cautious·defensive 2 (40%). With only 5 posts (n=5), there is no statistical representativeness; it is a reference indicator for reading the market mood."),
        ("Why did Bitcoin rise or fall today?",
         "The upside came from the US–China trade truce extension pushing Wall Street to a record close (S&P 500 7,430.93) and US spot ETFs turning to +$19.82M net inflow on Dec 23, touching $49,950 intraday. On the other side, November core PCE at 3.4% lifted the odds of a January Fed rate hike to 85% and December spot ETF net outflows (~$2B) continued, giving back to around $48,340."),
        ("Can I decide to trade based on the market pulse alone?",
         "No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle\u2019s long-term indicators — bottom similarity (bottom.html), overheat score (peak.html) and halving position (halving.html). This page is not investment advice."),
        ("Where can I check the original source of the figures and quotes?",
         "Each view card\u2019s \u2018View original on X\u2019 button takes you straight to that X post. The figures are the values shown in public posts as of 07:00 KST on 2026-12-25; prices and flow indicators may change afterwards."),
    ],
    faq3_html='No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together with BT Cycle\u2019s long-term indicators — <a href="/en/bottom.html">bottom similarity</a>, <a href="/en/peak.html">overheat score</a> and <a href="/en/halving.html">halving position</a>. This page is not investment advice.',
    disc_title="Investor notice · Sources",
    disc='This page is information summarising 5 posts publicly available on X (Twitter) on Dec 24–25, 2026 and is not investment advice nor a recommendation to buy or sell. A sample of n=5 has no statistical representativeness. Open the <strong>View original on X</strong> link on each view card to check the original text and context. Quoted figures are as shown in the original posts and may change afterwards. Crypto assets are high-risk and you can lose your entire principal. <a href="/en/about.html#disclaimer">Full disclaimer</a>',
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
    foot_bottom_l="Market pulse sources: 5 public X posts of Dec 24–25, 2026 (original link on each card) · sample n=5",
    foot_links=[("/en/privacy.html", "Privacy"), ("/en/terms.html", "Terms"), ("/en/about.html", "Operator"),
                ("/en/about.html#verification", "Methodology"), ("/en/about.html#sources", "Data sources"),
                ("/en/about.html#disclaimer", "Disclaimer")],
)

T["de"] = dict(
    title="Warum bewegte sich Bitcoin heute? Marktpuls auf einen Blick | BT Cycle",
    desc="Warum Bitcoin heute stieg oder fiel und wie die Anlegerstimmung ist — jeden Morgen in einem Bild und 3 Zeilen einfach erklärt. Optimistisch 20% · Neutral 40% · Defensiv 40%.",
    keywords="Bitcoin Marktpuls, Bitcoin Stimmung, warum Bitcoin heute, X Twitter Stimmen, Bitcoin Markttemperatur, Spot-ETF Nettozufluss, Kern-PCE, Zinserhöhung Januar, Weihnachts-Optionsverfall",
    author="Chiyong Kim | Betreiber von BT Cycle",
    tw_title="Bitcoin-Marktpuls: Warum Bitcoin heute bewegte | BT Cycle",
    tw_desc="Gründe für Bitcoins Anstieg und Rückfall und die Anlegerstimmung, ohne Fachjargon in einem Bild und 3 Zeilen erklärt.",
    art_headline="Warum sich Bitcoin heute bewegte — Marktpuls aus 5 X-Stimmen (2026-12-25)",
    art_desc="Ein Stimmungsbild des Marktes: 5 öffentliche X-Posts (Twitter) vom 24.–25.12.2026, geteilt in optimistisch, neutral und defensiv, mit heutiger Markttemperatur, Gründen für die Bewegung und Kapitalfluss-Punkten.",
    art_about="Bitcoin-Marktstimmung",
    bc2="Marktpuls",
    skip="Zum Inhalt springen", menu_open="Menü öffnen", nav_aria="Hauptmenü", lang_aria="Sprache",
    nav=[("/de/", "Dashboard"), ("/de/pulse.html", "Puls"), ("/de/bottom.html", "Boden"),
         ("/de/peak.html", "Top"), ("/de/halving.html", "Halving"), ("/de/wallets.html", "Wallets"),
         ("/de/altcoins.html", "Altcoins"), ("/de/cashflow.html", "Cashflow"),
         ("/de/why-bitcoin.html", "Warum Bitcoin"), ("/de/guides/", "Guides"),
         ("/de/about.html", "Über"), ("/contact.html", "Kontakt")],
    eyebrow="Bitcoin Market Pulse · 2026-12-25",
    h1='Bitcoin heute: <span class="hl">Warum</span> bewegte er sich?',
    lead='Wir haben 5 öffentliche Marktmeinungen auf X (Twitter) vom 24.–25.12.2026 gesammelt und in <strong>optimistisch, neutral und defensiv</strong> geteilt. Die Stichprobe ist klein (n=5) — bitte nur als Anhaltspunkt für die Stimmung lesen. Unbekannte Begriffe stehen unten im <a class="pulse-term" href="#easy-picture">einfachen Bild-Guide</a> in einer Zeile erklärt.',
    stamp1="Stand 2026-12-25 07:00 KST", stamp2="Öffentliche X-Posts, Stichprobe n=5", stamp3="Keine Anlageberatung",
    gauge_k="Heutige Markttemperatur",
    gauge_verdict='<span class="hl">Defensiv leicht vorn</span> in der Balance',
    gauge_n="Stichprobe n=5 · 24.–25.12.2026",
    gauge_aria="Thermometer der Marktmeinungen: optimistisch 1 Post 20%, neutral 2 Posts 40%, defensiv 2 Posts 40% — Balance mit leichtem Übergewicht defensiv",
    gauge_read='Defensiv hat mit <strong>40%</strong> den größten Anteil (gleichauf mit Neutral), optimistisch blieb bei nur 20%. Intraday ging es bis knapp unter $50,000, doch vor dem heutigen Optionsverfall und der Zinslast ist es zu früh, eine Richtung festzulegen.',
    l_opt="Optimistisch", l_neu="Neutral", l_def="Defensiv",
    l_opt_n="1 Post", l_neu_n="2 Posts", l_def_n="2 Posts",
    why_h="Warum stieg und fiel es heute",
    why_p="Gründe für den Anstieg · Gründe für den Rückzug · Kapitalfluss — in drei Karten.",
    up_badge="↑ Grund für den Anstieg", up_k="Intraday-Hoch", up_num="$49,950",
    up_p='Die <strong>Verlängerung des US-chinesischen Handelsabkommens</strong> trieb die Wall Street auf ein Rekordhoch (S&amp;P 500 7,430.93, +0.71%), und am <strong>23.12.</strong> beendeten <strong>Spot-ETFs</strong> zwei Tage Abflüsse in Folge und drehten auf <strong class="nowrap">+$19.82M</strong> Nettozufluss — intraday wurden <strong class="nowrap">$49,950</strong> berührt.',
    down_badge="↓ Grund für den Rückzug", down_k="Nach dem Rückfall", down_num="$48,340",
    down_p='Der November-<a class="pulse-term" href="#pulseGlossary" title="US-Inflationsindex ohne Lebensmittel und Energie"><strong>Kern-PCE von 3.4%</strong></a><span class="pulse-gloss-inline">(Inflationsindex ohne Lebensmittel und Energie)</span> hob die Wahrscheinlichkeit einer <strong>Zinserhöhung im Januar auf 85%</strong>, und die <a class="pulse-term" href="#pulseGlossary" title="Bitcoin-Produkt über ein Wertpapierdepot"><strong>Spot-ETF</strong></a>-Nettoabflüsse im Dezember (<strong class="nowrap">~$2B</strong>) hielten an — der Kurs gab bis rund <strong class="nowrap">$48,340</strong> wieder ab.',
    flow_badge="⇄ Kapitalfluss", flow_k="ETF-Nettozufluss am 23.12. · heutiger Optionsverfall", flow_num="+$19.82M",
    flow_p='Am <strong>23.12.</strong> beendeten Spot-ETFs zwei Tage Abflüsse in Folge (<strong class="nowrap">−$293.9M</strong>) und drehten auf <strong class="nowrap">+$19.82M</strong> Nettozufluss (IBIT +$58.65M, GBTC −$39.21M). Allerdings: 5-Tage-Summe <strong class="nowrap">−$350.9M</strong>, Dezember kumuliert <strong class="nowrap">−$1.98B</strong>. Heute um <strong>17:00 KST</strong> wartet ein Optionsverfall über rund <strong class="nowrap">$12B</strong> BTC (<a class="pulse-term" href="#pulseGlossary">Calls</a> 63%, <a class="pulse-term" href="#pulseGlossary">Max Pain</a> $60K).',
    easy_eyebrow="Easy Picture Guide",
    easy_h="Heutige Bild-Erklärung — ganz einfach",
    easy_p='Die schwierigen Zahlen kurz beiseitelegen und zuerst <strong>ein Bild + einfache Worte</strong> ansehen.',
    easy_badge="Bildstand 2026-12-25 07:25 KST",
    infog=dict(
        kicker="Bitcoin einfach erklärt",
        title="Der Optionsverfall heute um 17:00 auf einen Blick",
        sub="Der Tag, an dem rund $12B „Preiswetten“ auf einmal abgerechnet werden",
        b1_h="1. Worauf haben die Leute gesetzt? (Call 63% vs. Put 37%)",
        b1_note="Sechs von zehn setzten auf „steigt!“, vier auf „fällt!“.",
        b1_call="Call (steigt) 63%", b1_put="Put (fällt) 37%",
        b1_cap1="↑ Mehr erwarteten steigende Kurse", b1_cap2="↓ Absicherung nach unten: 37%",
        b2_h="2. Wo liegt der Max Pain von $60K gegenüber dem aktuellen Kurs?",
        b2_note="Der Kurs, bei dem Optionsverkäufer am meisten verdienen = $60,000",
        now_lbl="Jetzt hier!", pain_lbl="Max Pain (Verkäufer gewinnen)",
        gap="Abstand +$11,700!",
        key="Kernpunkt: Der aktuelle Kurs liegt weit darunter — viele „steigt“-Call-Optionen laufen bald wertlos aus!",
        b3_h="3. Was passiert also heute um 17 Uhr?",
        c1_t="Kurzzeitiges Schwanken um 17:00",
        c1_d="Zum Abrechnungszeitpunkt drängt sich Volumen zusammen und die Volatilität kann kurz stark ausschlagen.",
        c2_t="Bis $60K geht es nicht einfach",
        c2_d="+24% an einem Tag bis 17 Uhr ist realistisch schwer.",
        c3_t="Die echte Richtung kommt nach dem Verfall",
        c3_d="Sobald die schweren Wetten abgerechnet sind, bestimmt neuer Kapitalfluss die Richtung neu.",
        foot="Einfaches Erklär-Bild · Keine Anlageberatung · Stand 2026-12-25 07:25 KST",
    ),
    figcap='Abbildung 1. Der heutige Optionsverfall um <strong>17:00 KST</strong> über rund <strong>$12B</strong> auf einen Blick — Call 63% vs. Put 37%, Max Pain $60,000, aktueller Kurs $48,300. Zahlen im Bild: Stand 2026-12-25 07:25 KST.',
    sum_k="3-Sekunden-Zusammenfassung",
    sum1_b="Die Leute setzten zu 63% auf „steigt“ (Call).", sum1_s="Auf „fällt“ (Put) liegen dagegen 37%.",
    sum2_b="Der Kurs, bei dem Optionsverkäufer am meisten verdienen, ist $60,000.", sum2_s='Vom aktuellen Kurs $48,300 sind das ganze <em>+$11,700</em> Abstand. Je näher der Kurs kommt, desto stärker zieht es dorthin.',
    sum3_b="Heute um 17:00 kann es kurz schwanken.", sum3_s="Nach der Verfallsabrechnung setzt neuer Kapitalfluss die Richtung neu.",
    gloss_title="Schwierige Begriffe, in einer Zeile einfach",
    gloss=[("Call / Put", "Call = Wette auf „steigt“ · Put = Wette auf „fällt“"),
           ("Max Pain", "Der Kurs, bei dem Optionsverkäufer am meisten verdienen. Er zieht den Kurs dorthin"),
           ("Kern-PCE", "US-Inflationsindex ohne Lebensmittel und Energie. Hoch = Zinserhöhung wahrscheinlicher"),
           ("Spot-ETF", "Bitcoin-Produkt über ein Wertpapierdepot. Nettozufluss = Geld kommt rein, Nettoabfluss = Geld geht raus"),
           ("MVRV (0.95)", "Zeigt, ob der Kurs über oder unter dem durchschnittlichen Einkaufspreis liegt. Unter 1 = Durchschnitt hält Verlust"),
           ("SOPR", "Zeigt, ob Verkäufer mit Gewinn oder Verlust verkauft haben. Unter 1 = mehr Verkäufe mit Verlust"),
           ("Dominanz", "Anteil (%) von Bitcoin am gesamten Krypto-Markt. Sinkt sie, verteilt sich Geld auf Altcoins")],
    views_h="5 Stimmen von Personen und Institutionen",
    views_p='Kernpunkte öffentlicher X-Posts vom 24.–25.12.2026 — öffnen Sie <strong>Original auf X ansehen</strong> auf jeder Karte, um direkt nachzulesen.',
    views_badge="n=5 Stichprobe",
    plain="Einfach gesagt", src="Original auf X ansehen ↗",
    views=[
        dict(cls="opt", tag="Optimistisch", date="2026-12-24", handle="@the_defi_report", role="",
             summary='Ist die Angststimmung übertrieben? Institutionen räumen Risiken ein, bauen aber Digital-Assets und Personal weiter aus; die Mining-Hashrate liegt nur −15.8% unter dem Vorjahreshoch, und die BTC-<a class="pulse-term" href="#pulseGlossary">Dominanz</a> von 54% ist so niedrig wie zuletzt im Dezember 2024 — ähnlich wie rund um frühere Bärenmarktböden.',
             plain='Die Leute haben Angst, doch große Institutionen sind noch nicht von Bitcoin weggelaufen. Auch der Bitcoin-Anteil (Dominanz 54%) ist so niedrig wie bei früheren Böden.'),
        dict(cls="neu", tag="Neutral · Abwarten", date="2026-12-25", handle="@LimWiseman", role="",
             summary='Bitcoin stabil um $48,380, leicht höher als am Vortag. Fear &amp; Greed bei 13 (extreme Angst) unverändert, US-Spot-ETF am 23.12. mit rund $20M leichtem Nettozufluss, <a class="pulse-term" href="#pulseGlossary">Dominanz</a> 54.2% gehalten. Kurzfristiger Widerstand $49,500~$50,000, Unterstützung $46,500~$47,000. Nach der Erholung bei dünner Weihnachtsliquidität: abwarten.',
             plain='Der Kurs hält $48,380, der Angstindex bleibt bei 13 (sehr große Angst). Etwas Geld kam über ETFs herein. $49,500~50,000 gilt als Decke, $46,500~47,000 als Boden — und man schaut zu.'),
        dict(cls="neu", tag="Neutral · On-Chain", date="2026-12-24", handle="@gaah_im", role="Zitiert das Alphractal-SOPR-Trendsignal",
             summary='Die <a class="pulse-term" href="#pulseGlossary">SOPR</a>-Durchschnittslinien sind erstmals seit Anfang 2023 unter 0.99 gefallen, aber noch nicht gekreuzt. In den letzten beiden Zyklen kam das Signal erst nach dem Tief — nach dem Tief von $3,400 am 12.12.2018 Anfang Januar 2019 ~$3,800, nach dem Tief von $15,800 am 21.11.2022 Anfang Januar 2023 ~$17,100.',
             plain='Mehr Leute verkaufen mit Verlust als mit Gewinn (SOPR unter 0.99). Früher kam ein solches Signal aber erst, nachdem der Boden schon gebildet war.'),
        dict(cls="def", tag="Defensiv · Vorsichtig", date="2026-12-24", handle="@CryptoAvengerUK", role="",
             summary='BTC ist den 20. Tag unter dem Realized Price (~$49.4K, <a class="pulse-term" href="#pulseGlossary">MVRV 0.95</a>). Nachdem MVRV 1.0 gebrochen hatte, liefen die letzten beiden Bärenmärkte 2018~19 noch 134 Tage (weitere −34%) und 2022~23 noch 179 Tage (weitere −29%). Die Sicht: MVRV&lt;1 ist kein Boden-Knopf, sondern der Anfang des Schmerzes.',
             plain='Der Kurs liegt unter dem durchschnittlichen Einkaufspreis der Leute (MVRV 0.95, 20. Tag). Früher ging es nach dem Fall unter 1 noch 4~6 Monate weiter abwärts.'),
        dict(cls="def", tag="Defensiv · Makro", date="2026-12-24", handle="@JoeBitcoin_", role="",
             summary='Schlusskurs am 23.12. $47,003 (−2.03%), nach den November-<a class="pulse-term" href="#pulseGlossary">PCE</a>-Daten 85% Wahrscheinlichkeit für eine Zinserhöhung im Januar. Neutral bis vorsichtig; entscheidend ist, ob der Tagesschluss $46,600~$47,000 hält. Bei Erholung über $47,500: $48,100→$49,500; bei Bruch unter $46,600: $46,073→$45,500. Die Spot-ETF-Nettoabflüsse im Dezember liegen bei rund $2B.',
             plain='Wegen der Zinssorgen (PCE) ist die Stimmung vorsichtig. Spannend ist, ob der heutige Schluss $46,600~47,000 hält.'),
    ],
    cross_h="Kurzfristige Stimmen sind Lärm — urteilen Sie mit den Langfrist-Indikatoren",
    cross_lead="Die heutigen X-Stimmen neigen defensiv — <strong>optimistisch 20% · neutral 40% · defensiv 40%</strong>. Prüfen Sie unsere Lage mit den drei Langfrist-Indikatoren von BT Cycle gegen.",
    cross_cards=[("/de/bottom.html", "Boden", "Bodenähnlichkeits-Score", "Nähe zum Boden aus Langfrist-Indikatoren →"),
                 ("/de/peak.html", "Top", "Überhitzungs-Score", "Überhitzung aus Langfrist-Indikatoren →"),
                 ("/de/halving.html", "Halving", "Halving-Position", "Wo wir im 4-Jahres-Zyklus stehen →")],
    operator_note="<strong>Notiz des Betreibers</strong> — Kurzfristiger Lärm ist laut, aber echte Handelsentscheidungen bitte auch gegen die Langfrist-Indikatoren (Boden · Überhitzung) prüfen.",
    faq_h="Häufige Fragen",
    faq=[
        ("Wie werden die Prozentwerte optimistisch, neutral und defensiv im Marktpuls berechnet?",
         "Als Stichprobe dienten 5 öffentliche Posts zur Marktrichtung auf X (Twitter) vom 24.–25.12.2026; eingeteilt in optimistisch 1 (20%), neutral/abwarten 2 (40%), vorsichtig/defensiv 2 (40%). Bei nur 5 Posts (n=5) gibt es keine statistische Repräsentativität — es ist ein Referenzwert für die Marktstimmung."),
        ("Warum stieg oder fiel Bitcoin heute?",
         "Anstieg: Die Verlängerung des US-chinesischen Handelsabkommens brachte die Wall Street auf ein Rekordhoch (S&P 500 7,430.93), und US-Spot-ETFs drehten am 23.12. auf +$19.82M Nettozufluss — intraday wurden $49,950 berührt. Rückfall: Der November-Kern-PCE von 3.4% hob die Wahrscheinlichkeit einer Fed-Zinserhöhung im Januar auf 85%, und die Spot-ETF-Nettoabflüsse im Dezember (~$2B) hielten an — zurück auf rund $48,340."),
        ("Kann ich allein anhand des Marktpulses über Käufe und Verkäufe entscheiden?",
         "Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche Entscheidung mit den Langfrist-Indikatoren von BT Cycle — Bodenähnlichkeit (bottom.html), Überhitzungs-Score (peak.html), Halving-Position (halving.html) — gegenprüfen. Diese Seite ist keine Anlageberatung."),
        ("Wo kann ich die zitierten Zahlen und Aussagen im Original prüfen?",
         "Über die Schaltfläche \u2018Original auf X ansehen\u2019 auf jeder Stimmenkarte gelangt man direkt zum jeweiligen X-Post. Die Zahlen sind die in öffentlichen Posts angezeigten Werte mit Stand 2026-12-25 07:00 KST; Preise und Kapitalflussdaten können sich danach ändern."),
    ],
    faq3_html='Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche Entscheidung mit den Langfrist-Indikatoren von BT Cycle — <a href="/de/bottom.html">Bodenähnlichkeit</a>, <a href="/de/peak.html">Überhitzungs-Score</a>, <a href="/de/halving.html">Halving-Position</a> — gegenprüfen. Diese Seite ist keine Anlageberatung.',
    disc_title="Anlegerhinweis · Quellenangabe",
    disc='Diese Seite ist eine Informationsauswertung von 5 öffentlich auf X (Twitter) am 24.–25.12.2026 geposteten Beiträgen und keine Anlageberatung oder Kauf-/Verkaufsempfehlung. Eine Stichprobe von n=5 ist nicht statistisch repräsentativ. Über den Link <strong>Original auf X ansehen</strong> auf jeder Karte können Sie Originaltext und Kontext direkt prüfen. Die zitierten Zahlen entsprechen den Angaben in den Originalposts und können sich danach ändern. Kryptoanlagen sind hochriskant; ein Totalverlust des Einsatzes ist möglich. <a href="/de/about.html#disclaimer">Vollständiger Haftungshinweis</a>',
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
    foot_bottom_l="Marktpuls-Quellen: 5 öffentliche X-Posts vom 24.–25.12.2026 (Original-Link auf jeder Karte) · Stichprobe n=5",
    foot_links=[("/de/privacy.html", "Datenschutz"), ("/de/terms.html", "Nutzungsbedingungen"), ("/de/about.html", "Betreiber"),
                ("/de/about.html#verification", "Methodik"), ("/de/about.html#sources", "Datenquellen"),
                ("/de/about.html#disclaimer", "Haftungshinweis")],
)

T["ja"] = dict(
    title="ビットコインは今日なぜ動いた？ 市場心理をひと目で | BT Cycle",
    desc="今日ビットコインが上がった・下がった理由と投資家心理を、図と3行でやさしく解説する毎朝のブリーフィング。楽観 20%・中立 40%・防御 40%。",
    keywords="ビットコイン 市場パルス, ビットコイン 心理, 今日 ビットコイン 理由, X みんなの見方, ビットコイン 市場温度, 現物ETF 純流入, コアPCE, 1月 利上げ, クリスマス オプション満期",
    author="Chiyong Kim | BT Cycle 運営者",
    tw_title="ビットコイン市場パルス：今日なぜ動いた？ | BT Cycle",
    tw_desc="ビットコイン上昇・下落の理由と投資家心理を、むずかしい言葉なしで図と3行でやさしく見る毎朝のブリーフィングです。",
    art_headline="今日のビットコインはなぜ動いたか — Xの見方5件から見る市場パルス（2026-12-25）",
    art_desc="2026-12-24~25のX（Twitter）公開投稿5件を楽観・中立・防御に分け、今日の市場温度と上がった・下がった理由、需給のポイントをまとめた市場心理スナップショット。",
    art_about="ビットコインの市場心理",
    bc2="市場パルス",
    skip="本文へスキップ", menu_open="メニューを開く", nav_aria="メインメニュー", lang_aria="言語",
    nav=[("/ja/", "ダッシュボード"), ("/ja/pulse.html", "パルス"), ("/ja/bottom.html", "底値"),
         ("/ja/peak.html", "天井"), ("/ja/halving.html", "半減期"), ("/ja/wallets.html", "ウォレット比較"),
         ("/ja/altcoins.html", "アルトコイン"), ("/ja/cashflow.html", "キャッシュフロー"),
         ("/ja/why-bitcoin.html", "ビットコイン入門"), ("/ja/guides/", "ガイド"),
         ("/ja/about.html", "このサイト"), ("/contact.html", "お問い合わせ")],
    eyebrow="Bitcoin Market Pulse · 2026-12-25",
    h1='今日のビットコイン、<span class="hl">なぜ</span>動いた？',
    lead='X（Twitter）に2026-12-24~25に公開された市場の見方5件を集め、<strong>楽観・中立・防御</strong>に分けました。件数が少ない（n=5）ので、雰囲気を読む参考としてだけ見てください。初めての用語は下の<a class="pulse-term" href="#easy-picture">やさしい図解</a>で一行にまとめています。',
    stamp1="基準 2026-12-25 07:00 KST", stamp2="X 公開投稿サンプル n=5", stamp3="投資助言ではありません",
    gauge_k="今日の市場温度",
    gauge_verdict='<span class="hl">防御優勢</span>のバランス',
    gauge_n="サンプル n=5 · 2026-12-24~25",
    gauge_aria="市場の見方の温度計：楽観 1件 20%、中立 2件 40%、防御 2件 40% で防御優勢のバランス",
    gauge_read='防御が<strong>40%で最も多く</strong>（中立と同数）、楽観は20%にとどまりました。日中は$50,000直前まで戻しましたが、今日のオプション満期と金利の重しを前に、方向を決めつけるのは早すぎます。',
    l_opt="楽観", l_neu="中立", l_def="防御",
    l_opt_n="1件", l_neu_n="2件", l_def_n="2件",
    why_h="今日なぜ上がった・下がった",
    why_p="上がった材料 · 戻された材料 · 需給 — 3枚でまとめました。",
    up_badge="↑ 上がった理由", up_k="日中高値", up_num="$49,950",
    up_p='<strong>米中の貿易停戦延長</strong>でウォール街が史上最高値（S&amp;P 500 7,430.93、+0.71%）で取引を終え、<strong>12/23の現物ETF</strong>が2日連続の流出を止めて<strong class="nowrap">+$19.82M</strong>の純流入に転じ、日中<strong class="nowrap">$49,950</strong>までタッチしました。',
    down_badge="↓ 戻された理由", down_k="戻した後", down_num="$48,340",
    down_p='11月の<a class="pulse-term" href="#pulseGlossary" title="食品とエネルギーを除いた米物価指数"><strong>コアPCE 3.4%</strong></a><span class="pulse-gloss-inline">（食品とエネルギーを除いた米物価指数）</span>で<strong>1月の利上げ確率が85%</strong>まで上がり、12月の<a class="pulse-term" href="#pulseGlossary" title="証券口座で買えるビットコイン商品"><strong>現物ETF</strong></a>の純流出（<strong class="nowrap">~$2B</strong>）が続き、<strong class="nowrap">$48,340</strong>付近まで戻しました。',
    flow_badge="⇄ 需給ポイント", flow_k="12/23 ETF純流入 · 今日のオプション満期", flow_num="+$19.82M",
    flow_p='<strong>12/23</strong>の現物ETFは2日連続の流出（<strong class="nowrap">−$293.9M</strong>）を止めて<strong class="nowrap">+$19.82M</strong>の純流入（IBIT +$58.65M、GBTC −$39.21M）。ただし5日合計<strong class="nowrap">−$350.9M</strong>、12月累計<strong class="nowrap">−$1.98B</strong>。今日<strong>17:00 KST</strong>には約<strong class="nowrap">$12B</strong>のBTCオプション満期（<a class="pulse-term" href="#pulseGlossary">コール</a> 63%、<a class="pulse-term" href="#pulseGlossary">マックスペイン</a> $60K）が控えています。',
    easy_eyebrow="Easy Picture Guide",
    easy_h="今日のやさしい図解",
    easy_p='難しい数字はいったん脇に置いて、<strong>図1枚＋やさしい言葉</strong>で先に見ます。',
    easy_badge="図の基準 2026-12-25 07:25 KST",
    infog=dict(
        kicker="やさしいビットコイン用語",
        title="今日17時のオプション満期をひと目で",
        sub="約$12Bの「価格の賭け札」が一斉に精算される日",
        b1_h="1. みんなはどっちに賭けた？（コール 63% vs プット 37%）",
        b1_note="10人のうち6人が「上がる！」、4人が「下がる！」に賭けました。",
        b1_call="コール（上がる）63%", b1_put="プット（下がる）37%",
        b1_cap1="↑ 上昇期待のほうがずっと多かった", b1_cap2="↓ 下落への備えは 37%",
        b2_h="2. マックスペイン $60K は今どこ？",
        b2_note="オプションを売った側が最も儲かる価格 = $60,000",
        now_lbl="今ここ！", pain_lbl="マックスペイン（売り手が有利）",
        gap="差 +$11,700！",
        key="ポイント：今の価格はずっと下 — 「上がる」コールオプションの多くが紙くず寸前！",
        b3_h="3. で、今日の午後5時に何が起きる？",
        c1_t="17:00前後はひととき上下に揺れる",
        c1_d="満期の精算玉が集まり、瞬間的に上下の変動が大きくなることがあります。",
        c2_t="$60Kまでまっすぐは行かない",
        c2_d="午後5時までに一日で+24%の急騰は現実的には難しいです。",
        c3_t="満期が終わってからの本当の方向",
        c3_d="重い賭け札が整理されてから、新しい需給で方向を取り直します。",
        foot="やさしい解説インフォグラフィック · 投資助言ではありません · 2026-12-25 07:25 KST 基準",
    ),
    figcap='図1. 今日<strong>17:00 KST</strong>の約<strong>$12B</strong>のオプション満期をひと目で — コール 63% vs プット 37%、マックスペイン $60,000、現在値 $48,300。図内の数字は2026-12-25 07:25 KST基準です。',
    sum_k="3秒まとめ",
    sum1_b="みんなは「上がる」（コール）に63%賭けました。", sum1_s="反対に「下がる」（プット）にも37%が賭けられています。",
    sum2_b="オプションを売った側が最も儲かる価格は$60,000。", sum2_s='今の価格$48,300とはなんと<em>+$11,700</em>の差。価格が上がるほどこちらに引っ張られる力が強まります。',
    sum3_b="今日17:00前後はひととき揺れるかもしれません。", sum3_s="満期の精算が終わると、新しい需給で方向を取り直します。",
    gloss_title="難しい用語を一行でやさしく",
    gloss=[("コール / プット", "コール＝「上がる」に賭けるもの · プット＝「下がる」に賭けるもの"),
           ("マックスペイン", "オプションを売った側が最も儲かる価格。価格をそちらへ引っ張ります"),
           ("コアPCE", "食品とエネルギーを除いた米物価指数。高いと利上げしやすくなります"),
           ("現物ETF", "証券口座で買えるビットコイン商品。純流入＝お金が入る、純流出＝お金が出る"),
           ("MVRV（0.95）", "今の価格がみんなの平均購入価格より高いか低いかを見る指標。1を下回ると平均は含み損"),
           ("SOPR", "売った人が利益だったか損失だったかを見る指標。1を下回ると損失売りのほうが多い"),
           ("ドミナンス", "コイン市場全体でビットコインが占める割合（%）。下がるとお金がアルトコインに広がる意味")],
    views_h="人物・機関の見方 5",
    views_p='2026-12-24~25 X公開投稿の要旨 — 各カードの<strong>Xの原文を見る</strong>から直接確認してください。',
    views_badge="n=5 サンプル",
    plain="やさしく言うと", src="Xの原文を見る ↗",
    views=[
        dict(cls="opt", tag="楽観", date="2026-12-24", handle="@the_defi_report", role="",
             summary='恐怖ムードは過剰か。機関はリスクを認めつつもデジタル資産の拡大・採用を続けており、マイニングのハッシュレートは昨年の高値比 −15.8% にとどまり、BTC <a class="pulse-term" href="#pulseGlossary">ドミナンス</a> 54%は2024年12月以来の低さで、過去の弱気相場の底のころと似ていると指摘しました。',
             plain='みんなは怖がっているけれど、大手機関はまだビットコインを離れていません。ビットコインの比率（ドミナンス54%）も過去の底のときのように低くなりました。'),
        dict(cls="neu", tag="中立 · 様子見", date="2026-12-25", handle="@LimWiseman", role="",
             summary='ビットコインは$48,380付近で安定、前日比はやや上昇。恐怖強欲指数13（極端な恐怖）を維持、12/23の米現物ETFは約$20Mの小幅な純流入、<a class="pulse-term" href="#pulseGlossary">ドミナンス</a>54.2%を維持。短期レジスタンス$49,500~$50,000、サポート$46,500~$47,000。クリスマスの薄い流動性のなかの戻り後は様子見です。',
             plain='価格は$48,380で踏ん張り、恐怖指数は13（とても怖い）のまま。ETFには少しお金が入りました。$49,500~50,000を天井、$46,500~47,000を底と見て見守っています。'),
        dict(cls="neu", tag="中立 · オンチェーン", date="2026-12-24", handle="@gaah_im", role="アルフラクタル SOPRトレンドシグナルを引用",
             summary='<a class="pulse-term" href="#pulseGlossary">SOPR</a>移動平均の2本が2023年初以来初めて0.99を下回りましたが、クロスはまだです。過去2サイクルともシグナルは底のあとに出ました — 2018年12月12日の底$3,400のあと2019年1月初旬 ~$3,800、2022年11月21日の底$15,800のあと2023年1月初旬 ~$17,100。',
             plain='損して売る人が利益で売る人より多くなりました（SOPR 0.99未満）。ただ過去には、そんなシグナルは底を打ったあとに出ました。'),
        dict(cls="def", tag="防御 · 慎重", date="2026-12-24", handle="@CryptoAvengerUK", role="",
             summary='BTCは実現価格（~$49.4K、<a class="pulse-term" href="#pulseGlossary">MVRV 0.95</a>）の下で20日目。MVRVが1.0を割ったあとの過去2回の弱気相場は、2018~19年が134日（さらに −34%）、2022~23年が179日（さらに −29%）続きました。MVRV&lt;1は底のボタンではなく苦しみの始まり、という見方です。',
             plain='今の価格はみんなの平均購入価格より下です（MVRV 0.95、20日目）。過去は1を下回ってからも4~6か月さらに下がりました。'),
        dict(cls="def", tag="防御 · マクロ", date="2026-12-24", handle="@JoeBitcoin_", role="",
             summary='12/23終値 $47,003（−2.03%）、11月の<a class="pulse-term" href="#pulseGlossary">PCE</a>で1月の利上げ確率85%。中立〜慎重の見通しで、日足終値が$46,600~$47,000を守れるかが鍵です。$47,500を回復すれば$48,100→$49,500、$46,600を割れば$46,073→$45,500。12月の現物ETF純流出は約$2Bです。',
             plain='利上げの心配（PCE）で慎重な雰囲気です。今日の終値が$46,600~47,000を守るかが注目点です。'),
    ],
    cross_h="短期の見方はノイズ、判断は長期指標と一緒に",
    cross_lead="今日のXの見方は<strong>楽観20% · 中立40% · 防御40%</strong>と防御寄りです。BT Cycleの長期指標3種で今の位置をクロスチェックしてください。",
    cross_cards=[("/ja/bottom.html", "底値予測", "底値類似度スコア", "長期指標で見る底値への近さ →"),
                 ("/ja/peak.html", "天井予測", "過熱スコア", "長期指標で見る過熱度合い →"),
                 ("/ja/halving.html", "半減期", "半減期ポジション", "4年サイクルでの今の位置 →")],
    operator_note="<strong>運営者メモ</strong> — 短期のノイズはうるさいものの、実際の売買判断は長期指標（底値・過熱）と一緒にクロスチェックしてください。",
    faq_h="よくある質問",
    faq=[
        ("市場パルスの楽観・中立・防御の割合はどう計算していますか？",
         "2026-12-24~25にX（Twitter）で公開された市場の方向に関する投稿5件をサンプルとし、楽観1件（20%）、中立・様子見2件（40%）、慎重・防御2件（40%）に分類しました。サンプルが5件（n=5）しかなく統計的な代表性はありませんが、市場の雰囲気を読む参考指標です。"),
        ("今日ビットコインが上がった・下がった理由は何ですか？",
         "上がった材料は、米中の貿易停戦延長でウォール街が史上最高値（S&P 500 7,430.93）で終え、12/23の米現物ETFが+$19.82Mの純流入に転じたことで、日中$49,950をタッチしました。反対に、11月コアPCE 3.4%で1月のFRB利上げ確率が85%まで上がり、12月の現物ETF純流出（~$2B）が続き、$48,340付近まで戻しました。"),
        ("市場パルスだけを見て売買を判断してもいいですか？",
         "いいえ。市場パルスは短期の見方とニュース材料をまとめた参考資料です。実際の判断はBT Cycleの長期指標である底値類似度（bottom.html）、過熱スコア（peak.html）、半減期ポジション（halving.html）と一緒にクロスチェックしてください。このページは投資助言ではありません。"),
        ("引用した数値と発言の原文はどこで確認できますか？",
         "各見方カードの「Xの原文を見る」ボタンから該当のX投稿へ直接移動できます。数値は2026-12-25 07:00 KST時点で公開投稿に表示された値で、その後の価格・需給指標は変わる場合があります。"),
    ],
    faq3_html='いいえ。市場パルスは短期の見方とニュース材料をまとめた参考資料です。実際の判断はBT Cycleの長期指標である<a href="/ja/bottom.html">底値類似度</a>、<a href="/ja/peak.html">過熱スコア</a>、<a href="/ja/halving.html">半減期ポジション</a>と一緒にクロスチェックしてください。このページは投資助言ではありません。',
    disc_title="投資上の注意 · 出典表示",
    disc='このページは2026-12-24~25にX（Twitter）で公開された5件の投稿を要約した情報提供資料であり、投資助言・売買の推奨ではありません。サンプルn=5には統計的な代表性がありません。各見方カードの<strong>Xの原文を見る</strong>リンクから原文と文脈を直接確認してください。引用した数値は元の投稿に表示された値に基づくもので、その後変わる場合があります。暗号資産は元本の全額を失う可能性がある高リスク資産です。<a href="/ja/about.html#disclaimer">免責事項全文</a>',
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
    foot_bottom_l="市場パルスの出典：2026-12-24~25 の X 公開投稿 5 件（各カードの原文リンク）· サンプル n=5",
    foot_links=[("/ja/privacy.html", "プライバシー"), ("/ja/terms.html", "利用規約"), ("/ja/about.html", "運営者"),
                ("/ja/about.html#verification", "方法論"), ("/ja/about.html#sources", "データ出典"),
                ("/ja/about.html#disclaimer", "免責事項")],
)

T["es"] = dict(
    title="¿Por qué se movió Bitcoin hoy? Pulso del mercado de un vistazo | BT Cycle",
    desc="Por qué subió o bajó Bitcoin hoy y el sentimiento de los inversores — explicado cada mañana en una imagen y 3 líneas. Optimista 20% · Neutral 40% · Defensivo 40%.",
    keywords="pulso del mercado de Bitcoin, sentimiento de Bitcoin, por qué subió Bitcoin hoy, opiniones en X Twitter, temperatura del mercado de Bitcoin, ETF spot flujo neto, PCE subyacente, subida de tasas enero, vencimiento de opciones de Navidad",
    author="Chiyong Kim | Operador de BT Cycle",
    tw_title="Pulso del mercado de Bitcoin: ¿por qué se movió hoy? | BT Cycle",
    tw_desc="Motivos de la subida y bajada de Bitcoin y el sentimiento de los inversores, explicados sin tecnicismos en una imagen y 3 líneas.",
    art_headline="¿Por qué se movió Bitcoin hoy? — pulso del mercado con 5 miradas de X (2026-12-25)",
    art_desc="Una instantánea del sentimiento del mercado: 5 publicaciones públicas en X (Twitter) del 24–25 de diciembre de 2026 divididas en optimista, neutral y defensivo, con la temperatura del mercado, los motivos del movimiento y los puntos de flujo.",
    art_about="sentimiento del mercado de Bitcoin",
    bc2="Pulso del mercado",
    skip="Saltar al contenido", menu_open="Abrir menú", nav_aria="Menú principal", lang_aria="Idioma",
    nav=[("/es/", "Panel"), ("/es/pulse.html", "Pulso"), ("/es/bottom.html", "Suelo"),
         ("/es/peak.html", "Techo"), ("/es/halving.html", "Halving"), ("/es/wallets.html", "Billeteras"),
         ("/es/altcoins.html", "Altcoins"), ("/es/cashflow.html", "Flujo de caja"),
         ("/es/why-bitcoin.html", "Por qué Bitcoin"), ("/es/guides/", "Guías"),
         ("/es/about.html", "Acerca de"), ("/contact.html", "Contacto")],
    eyebrow="Pulso del mercado de Bitcoin · 2026-12-25",
    h1='Bitcoin hoy: <span class="hl">¿por qué</span> se movió?',
    lead='Reunimos 5 opiniones públicas de mercado publicadas en X (Twitter) entre el 24 y 25 de diciembre de 2026 y las dividimos en <strong>optimista, neutral y defensivo</strong>. La muestra es pequeña (n=5), así que tómelo solo como referencia del ambiente. Los términos que aparecen por primera vez están explicados en una línea en la <a class="pulse-term" href="#easy-picture">guía con imágenes fáciles</a> de abajo.',
    stamp1="Corte 2026-12-25 07:00 KST", stamp2="Publicaciones públicas en X, muestra n=5", stamp3="No es asesoramiento de inversión",
    gauge_k="Temperatura del mercado de hoy",
    gauge_verdict='<span class="hl">Equilibrio con ventaja defensiva</span>',
    gauge_n="Muestra n=5 · 24–25 dic 2026",
    gauge_aria="Termómetro de opiniones del mercado: optimista 1 publicación 20%, neutral 2 publicaciones 40%, defensivo 2 publicaciones 40% — equilibrio con ventaja defensiva",
    gauge_read='Defensivo tiene la mayor cuota con <strong>40%</strong> (empate con Neutral), mientras que Optimista se quedó en 20%. Intradía rebotó hasta justo debajo de $50,000, pero con el vencimiento de opciones de hoy y la carga de tasas por delante, es muy pronto para fijar una dirección.',
    l_opt="Optimista", l_neu="Neutral", l_def="Defensivo",
    l_opt_n="1 publicación", l_neu_n="2 publicaciones", l_def_n="2 publicaciones",
    why_h="Por qué subió y bajó hoy",
    why_p="Lo que lo subió · lo que lo devolvió · el flujo — en tres tarjetas.",
    up_badge="↑ Por qué subió", up_k="Máximo intradía", up_num="$49,950",
    up_p='La <strong>prórroga de la tregua comercial entre EE. UU. y China</strong> llevó a Wall Street a un máximo histórico (S&amp;P 500 7,430.93, +0.71%), y el <strong>23/12 los ETF spot</strong> cortaron dos días seguidos de salidas y volvieron a <strong class="nowrap">+$19.82M</strong> de entrada neta, tocando <strong class="nowrap">$49,950</strong> intradía.',
    down_badge="↓ Por qué se devolvió", down_k="Tras devolver", down_num="$48,340",
    down_p='La <a class="pulse-term" href="#pulseGlossary" title="Índice de inflación de EE. UU. sin alimentos ni energía"><strong>PCE subyacente de noviembre en 3.4%</strong></a><span class="pulse-gloss-inline">(índice de inflación de EE. UU. sin alimentos ni energía)</span> elevó la probabilidad de una <strong>subida de tasas en enero al 85%</strong>, y las salidas netas del <a class="pulse-term" href="#pulseGlossary" title="Producto de Bitcoin que se compra en una cuenta de valores"><strong>ETF spot</strong></a> de diciembre (<strong class="nowrap">~$2B</strong>) siguieron, devolviendo hacia <strong class="nowrap">$48,340</strong>.',
    flow_badge="⇄ Punto de flujo", flow_k="Entrada neta ETF del 23/12 · vencimiento de opciones de hoy", flow_num="+$19.82M",
    flow_p='El <strong>23/12</strong> los ETF spot cortaron dos días seguidos de salidas (<strong class="nowrap">−$293.9M</strong>) y volvieron a <strong class="nowrap">+$19.82M</strong> de entrada neta (IBIT +$58.65M, GBTC −$39.21M). Aun así, el total de 5 días es <strong class="nowrap">−$350.9M</strong> y el acumulado de diciembre <strong class="nowrap">−$1.98B</strong>. Hoy a las <strong>17:00 KST</strong> espera un vencimiento de opciones de BTC de unos <strong class="nowrap">$12B</strong> (<a class="pulse-term" href="#pulseGlossary">call</a> 63%, <a class="pulse-term" href="#pulseGlossary">max pain</a> $60K).',
    easy_eyebrow="Easy Picture Guide",
    easy_h="La guía fácil en imágenes de hoy",
    easy_p='Deje los números difíciles por un momento y mire primero <strong>una imagen + palabras sencillas</strong>.',
    easy_badge="Imagen con corte 2026-12-25 07:25 KST",
    infog=dict(
        kicker="Bitcoin en palabras simples",
        title="El vencimiento de opciones de hoy a las 17:00, de un vistazo",
        sub="El día en que unos $12B en «apuestas de precio» se liquidan de golpe",
        b1_h="1. ¿A qué apostó la gente? (Call 63% vs Put 37%)",
        b1_note="Seis de cada diez apostaron a «¡sube!» y cuatro a «¡baja!».",
        b1_call="Call (sube) 63%", b1_put="Put (baja) 37%",
        b1_cap1="↑ Más gente esperaba subidas", b1_cap2="↓ Cobertura a la baja: 37%",
        b2_h="2. ¿Dónde está el Max Pain de $60K frente al precio actual?",
        b2_note="El precio en que los vendedores de opciones más ganan = $60,000",
        now_lbl="¡Aquí ahora!", pain_lbl="Max Pain (ganan los vendedores)",
        gap="¡Diferencia +$11,700!",
        key="Clave: el precio actual está muy por debajo, ¡así que muchas opciones call de «sube» están a punto de vencer sin valor!",
        b3_h="3. Entonces, ¿qué pasa hoy a las 5 p.m.?",
        c1_t="Oscilación breve alrededor de las 17:00",
        c1_d="Se junta el volumen del ajuste del vencimiento y la volatilidad puede dispararse un rato.",
        c2_t="No llega a $60K por arte de magia",
        c2_d="Subir +24% en un solo día hasta las 5 p.m. es difícil en la práctica.",
        c3_t="La dirección real llega tras el vencimiento",
        c3_d="Cuando se liquidan las apuestas pesadas, el nuevo flujo vuelve a marcar la dirección.",
        foot="Infografía en palabras simples · No es asesoramiento de inversión · Corte 2026-12-25 07:25 KST",
    ),
    figcap='Figura 1. El vencimiento de opciones de hoy a las <strong>17:00 KST</strong> por unos <strong>$12B</strong> de un vistazo — call 63% vs put 37%, max pain $60,000, precio actual $48,300. Cifras de la imagen con corte a 2026-12-25 07:25 KST.',
    sum_k="Resumen en 3 segundos",
    sum1_b="La gente apostó el 63% a que «sube» (call).", sum1_s="En cambio, el 37% apostó a que «baja» (put).",
    sum2_b="El precio en que los vendedores de opciones más ganan es $60,000.", sum2_s='El precio actual de $48,300 está a nada menos que <em>+$11,700</em> de diferencia. Cuanto más sube el precio, más fuerte es el tirón hacia ese lado.',
    sum3_b="Alrededor de las 17:00 de hoy puede oscilar un rato.", sum3_s="Cuando termina la liquidación del vencimiento, el nuevo flujo vuelve a marcar la dirección.",
    gloss_title="Términos difíciles, en una línea fácil",
    gloss=[("Call / Put", "Call = apostar a que «sube» · Put = apostar a que «baja»"),
           ("Max Pain", "El precio en que los vendedores de opciones más ganan. Tira del precio hacia ese lado"),
           ("PCE subyacente", "Índice de inflación de EE. UU. sin alimentos ni energía. Si es alto, es más fácil subir tasas"),
           ("ETF spot", "Producto de Bitcoin que se compra en una cuenta de valores. Entrada neta = entra dinero, salida neta = sale dinero"),
           ("MVRV (0.95)", "Indicador de si el precio actual está por encima o por debajo del precio medio de compra. Por debajo de 1, el promedio pierde"),
           ("SOPR", "Indicador de si quien vendió ganó o perdió. Por debajo de 1, hay más gente vendiendo con pérdida"),
           ("Dominancia", "Porcentaje (%) de Bitcoin en todo el mercado de cripto. Si baja, el dinero se reparte hacia las altcoins")],
    views_h="5 miradas de personas e instituciones",
    views_p='Resumen de publicaciones públicas en X del 24–25 de diciembre de 2026 — pulse <strong>Ver original en X</strong> en cada tarjeta para comprobarlo directamente.',
    views_badge="Muestra n=5",
    plain="En palabras simples", src="Ver original en X ↗",
    views=[
        dict(cls="opt", tag="Optimista", date="2026-12-24", handle="@the_defi_report", role="",
             summary='¿Es excesiva la ola de miedo? Las instituciones reconocen el riesgo pero siguen ampliando activos digitales y contratando; el hashrate de minería quedó en −15.8% frente al máximo del año pasado; y la <a class="pulse-term" href="#pulseGlossary">dominancia</a> de BTC en 54% está en su nivel más bajo desde diciembre de 2024, parecida a la de los suelos de anteriores mercados bajistas.',
             plain='La gente tiene miedo, pero las grandes instituciones todavía no se han ido de Bitcoin. El peso de Bitcoin (dominancia 54%) también bajó como en los suelos anteriores.'),
        dict(cls="neu", tag="Neutral · Esperando", date="2026-12-25", handle="@LimWiseman", role="",
             summary='Bitcoin estable en $48,380, ligeramente arriba frente al día anterior. Miedo y Codicia en 13 (miedo extremo) sin cambios, ETF spot de EE. UU. el 23/12 con unos $20M de entrada neta leve, <a class="pulse-term" href="#pulseGlossary">dominancia</a> en 54.2% se mantiene. Resistencia de corto plazo $49,500~$50,000, soporte $46,500~$47,000. Tras el rebote con baja liquidez navideña, a observar.',
             plain='El precio aguanta en $48,380 y el índice de miedo sigue en 13 (mucho miedo). Entró algo de dinero por los ETF. $49,500~50,000 es techo y $46,500~47,000 es suelo; ahora toca mirar.'),
        dict(cls="neu", tag="Neutral · On-chain", date="2026-12-24", handle="@gaah_im", role="Cita la señal de tendencia SOPR de Alphractal",
             summary='Las dos medias móviles del <a class="pulse-term" href="#pulseGlossary">SOPR</a> bajaron de 0.99 por primera vez desde comienzos de 2023, pero el cruce aún no ocurre. En los dos ciclos anteriores la señal llegó después del suelo — tras el suelo de $3,400 del 12/12/2018, comienzos de enero de 2019 ~$3,800; tras el suelo de $15,800 del 21/11/2022, comienzos de enero de 2023 ~$17,100.',
             plain='Ya hay más gente vendiendo con pérdida que con ganancia (SOPR bajo 0.99). Pero antes esa señal llegaba después de tocar suelo.'),
        dict(cls="def", tag="Defensivo · Cauteloso", date="2026-12-24", handle="@CryptoAvengerUK", role="",
             summary='BTC lleva 20 días por debajo del precio realizado (~$49.4K, <a class="pulse-term" href="#pulseGlossary">MVRV 0.95</a>). Tras romper MVRV 1.0, los dos mercados bajistas anteriores siguieron 134 días más (otros −34%) en 2018~19 y 179 días más (otros −29%) en 2022~23. La lectura: MVRV&lt;1 no es el botón del suelo, sino donde empieza el sufrimiento.',
             plain='El precio actual está por debajo del precio medio de compra (MVRV 0.95, día 20). Antes, tras bajar de 1, siguió cayendo 4~6 meses más.'),
        dict(cls="def", tag="Defensivo · Macro", date="2026-12-24", handle="@JoeBitcoin_", role="",
             summary='Cierre del 23/12 en $47,003 (−2.03%), y con el <a class="pulse-term" href="#pulseGlossary">PCE</a> de noviembre la probabilidad de subida de tasas en enero es del 85%. Con una visión neutral a cautelosa, la clave es si el cierre diario mantiene $46,600~$47,000. Si recupera $47,500: $48,100→$49,500; si cae $46,600: $46,073→$45,500. Las salidas netas del ETF spot de diciembre son de unos $2B.',
             plain='Por la preocupación por las tasas (PCE) el ambiente es cauteloso. Lo clave es si el cierre de hoy mantiene $46,600~47,000.'),
    ],
    cross_h="La mirada de corto plazo es ruido; juzgue con los indicadores de largo plazo",
    cross_lead="Las miradas de X de hoy se inclinan a defensivo — <strong>optimista 20% · neutral 40% · defensivo 40%</strong>. Compruebe dónde estamos con los tres indicadores de largo plazo de BT Cycle.",
    cross_cards=[("/es/bottom.html", "Suelo", "Puntuación de similitud con el suelo", "Cercanía al suelo según indicadores de largo plazo →"),
                 ("/es/peak.html", "Techo", "Puntuación de sobrecalentamiento", "Grado de sobrecalentamiento a largo plazo →"),
                 ("/es/halving.html", "Halving", "Posición del halving", "Dónde estamos en el ciclo de 4 años →")],
    operator_note="<strong>Nota del operador</strong> — El ruido de corto plazo es fuerte, pero cruce las decisiones reales con los indicadores de largo plazo (suelo · sobrecalentamiento).",
    faq_h="Preguntas frecuentes",
    faq=[
        ("¿Cómo se calculan los porcentajes optimista, neutral y defensivo del pulso del mercado?",
         "Tomamos como muestra 5 publicaciones públicas sobre la dirección del mercado en X (Twitter) del 24–25 de diciembre de 2026 y las clasificamos en optimista 1 (20%), neutral/en espera 2 (40%), cauteloso/defensivo 2 (40%). Con solo 5 publicaciones (n=5) no hay representatividad estadística; es un indicador de referencia para leer el ambiente del mercado."),
        ("¿Por qué subió o bajó Bitcoin hoy?",
         "Lo que lo subió: la prórroga de la tregua comercial EE. UU.–China llevó a Wall Street a un máximo histórico (S&P 500 7,430.93) y el ETF spot de EE. UU. volvió a +$19.82M de entrada neta el 23/12; tocó $49,950 intradía. En contra: el PCE subyacente de noviembre en 3.4% subió la probabilidad de una subida de tasas de la Fed en enero al 85% y siguieron las salidas netas del ETF spot de diciembre (~$2B), devolviendo hacia $48,340."),
        ("¿Puedo decidir compras o ventas mirando solo el pulso del mercado?",
         "No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — similitud con el suelo (bottom.html), puntuación de sobrecalentamiento (peak.html), posición del halving (halving.html) — y esta página no es asesoramiento de inversión."),
        ("¿Dónde puedo ver el original de las cifras y declaraciones citadas?",
         "En el botón \u2018Ver original en X\u2019 de cada tarjeta de mirada pasa directamente a esa publicación de X. Las cifras son las que muestran las publicaciones públicas con corte a 2026-12-25 07:00 KST; los precios y datos de flujo pueden variar después."),
    ],
    faq3_html='No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe su decisión real junto con los indicadores de largo plazo de BT Cycle — <a href="/es/bottom.html">similitud con el suelo</a>, <a href="/es/peak.html">puntuación de sobrecalentamiento</a>, <a href="/es/halving.html">posición del halving</a> — y esta página no es asesoramiento de inversión.',
    disc_title="Aviso al inversor · Fuentes",
    disc='Esta página es material informativo que resume 5 publicaciones públicas en X (Twitter) del 24–25 de diciembre de 2026 y no es asesoramiento de inversión ni recomendación de compra o venta. Una muestra n=5 no tiene representatividad estadística. En el enlace <strong>Ver original en X</strong> de cada tarjeta puede comprobar el texto y el contexto originales. Las cifras citadas se basan en los valores mostrados en las publicaciones originales y pueden cambiar después. Los criptoactivos son activos de alto riesgo en los que puede perder todo el capital. <a href="/es/about.html#disclaimer">Aviso legal completo</a>',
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
    foot_bottom_l="Fuentes del pulso del mercado: 5 publicaciones públicas en X del 24–25 de diciembre de 2026 (enlace original en cada tarjeta) · muestra n=5",
    foot_links=[("/es/privacy.html", "Privacidad"), ("/es/terms.html", "Términos"), ("/es/about.html", "Operador"),
                ("/es/about.html#verification", "Metodología"), ("/es/about.html#sources", "Fuentes de datos"),
                ("/es/about.html#disclaimer", "Aviso legal")],
)

T["zh"] = dict(
    title="比特币今天为什么涨跌？一眼看懂市场情绪 | BT Cycle",
    desc="用一张图和 3 句话轻松讲清今天比特币涨跌的原因与投资者情绪，每天早晨的观点简报。乐观 20% · 中性 40% · 防御 40%。",
    keywords="比特币市场脉搏, 比特币情绪, 比特币今天为什么, X 推特观点, 比特币市场温度, 现货 ETF 净流入, 核心 PCE, 1月加息, 圣诞节期权到期",
    author="Chiyong Kim | BT Cycle 运营者",
    tw_title="比特币市场脉搏：今天为什么动了？ | BT Cycle",
    tw_desc="比特币涨跌原因与投资者情绪，不用难词，用一张图和 3 句话轻松看懂的每日简报。",
    art_headline="今天的比特币为什么动了 — 从 X 的 5 条观点看市场脉搏（2026-12-25）",
    art_desc="把 2026-12-24~25 X（推特）公开的 5 条帖子分为乐观、中性、防御，整理今日市场温度、涨跌原因与资金流要点的市场情绪快照。",
    art_about="比特币市场情绪",
    bc2="市场脉搏",
    skip="跳至内容", menu_open="打开菜单", nav_aria="主菜单", lang_aria="语言",
    nav=[("/zh/", "仪表盘"), ("/zh/pulse.html", "市场脉搏"), ("/zh/bottom.html", "底部"),
         ("/zh/peak.html", "顶部"), ("/zh/halving.html", "减半"), ("/zh/wallets.html", "钱包"),
         ("/zh/altcoins.html", "山寨币"), ("/zh/cashflow.html", "现金流"),
         ("/zh/why-bitcoin.html", "为什么选择比特币"), ("/zh/guides/", "指南"),
         ("/zh/about.html", "关于"), ("/contact.html", "联系我们")],
    eyebrow="比特币市场脉搏 · 2026-12-25",
    h1='今天的比特币，<span class="hl">为什么</span>动了？',
    lead='我们收集了 2026-12-24~25 在 X（推特）上公开的 5 条市场观点，分为<strong>乐观、中性、防御</strong>。样本很小（n=5），请只作为了解市场氛围的参考。第一次见到的术语，下面<a class="pulse-term" href="#easy-picture">轻松图解</a>里都用一句话解释了。',
    stamp1="基准 2026-12-25 07:00 KST", stamp2="X 公开帖样本 n=5", stamp3="不是投资建议",
    gauge_k="今日市场温度",
    gauge_verdict='<span class="hl">防御占优</span>的平衡',
    gauge_n="样本 n=5 · 2026-12-24~25",
    gauge_aria="市场观点温度计：乐观 1 条 20%，中性 2 条 40%，防御 2 条 40%，防御占优的平衡",
    gauge_read='防御以 <strong>40% 最多</strong>（与中性持平），乐观只有 20%。盘中一度反弹到 $50,000 附近，但面对今天的期权到期和利率压力，现在下结论还太早。',
    l_opt="乐观", l_neu="中性", l_def="防御",
    l_opt_n="1 条", l_neu_n="2 条", l_def_n="2 条",
    why_h="今天为什么涨跌",
    why_p="上涨的理由 · 回落的理由 · 资金流向 — 用 3 张卡片说清。",
    up_badge="↑ 上涨的理由", up_k="盘中高点", up_num="$49,950",
    up_p='<strong>中美贸易休战延长</strong>让华尔街以历史新高收盘（S&amp;P 500 7,430.93，+0.71%），<strong>12/23 现货 ETF</strong>结束连续两日流出，转为 <strong class="nowrap">+$19.82M</strong> 净流入，盘中一度触及 <strong class="nowrap">$49,950</strong>。',
    down_badge="↓ 回落的理由", down_k="回吐后", down_num="$48,340",
    down_p='11 月<a class="pulse-term" href="#pulseGlossary" title="剔除食品和能源的美国物价指数"><strong>核心 PCE 3.4%</strong></a><span class="pulse-gloss-inline">（剔除食品和能源的美国物价指数）</span>让<strong>1 月加息概率升到 85%</strong>，12 月<a class="pulse-term" href="#pulseGlossary" title="用证券账户买的比特币产品"><strong>现货 ETF</strong></a>净流出（<strong class="nowrap">~$2B</strong>）持续，价格回吐到 <strong class="nowrap">$48,340</strong> 附近。',
    flow_badge="⇄ 资金流要点", flow_k="12/23 ETF 净流入 · 今天期权到期", flow_num="+$19.82M",
    flow_p='<strong>12/23</strong> 现货 ETF 结束连续两日流出（<strong class="nowrap">−$293.9M</strong>），转为 <strong class="nowrap">+$19.82M</strong> 净流入（IBIT +$58.65M，GBTC −$39.21M）。不过 5 日合计 <strong class="nowrap">−$350.9M</strong>，12 月累计 <strong class="nowrap">−$1.98B</strong>。今天 <strong>17:00 KST</strong> 还有约 <strong class="nowrap">$12B</strong> 的 BTC 期权到期（<a class="pulse-term" href="#pulseGlossary">看涨（Call）</a> 63%，<a class="pulse-term" href="#pulseGlossary">最大痛点（Max Pain）</a> $60K）。',
    easy_eyebrow="Easy Picture Guide",
    easy_h="今日轻松图解",
    easy_p='先把难懂的数字放一放，先用<strong>一张图 + 大白话</strong>来看。',
    easy_badge="图表基准 2026-12-25 07:25 KST",
    infog=dict(
        kicker="比特币轻松术语",
        title="今天 17:00 期权到期，一眼看懂",
        sub="约 $12B 的「价格下注单」集中结算的一天",
        b1_h="1. 大家都押在哪边？（看涨 63% vs 看跌 37%）",
        b1_note="十个人里有六个押「涨！」，四个押「跌！」。",
        b1_call="看涨（涨）63%", b1_put="看跌（跌）37%",
        b1_cap1="↑ 看涨预期明显更多", b1_cap2="↓ 押下跌的只有 37%",
        b2_h="2. 最大痛点 $60K 离现在有多远？",
        b2_note="期权卖方赚得最多的价格 = $60,000",
        now_lbl="现在这里！", pain_lbl="最大痛点（卖方有利）",
        gap="相差 +$11,700！",
        key="重点：现价还在低处，很多押「涨」的看涨期权快要变成废纸！",
        b3_h="3. 那今天下午 5 点会发生什么？",
        c1_t="17:00 前后短暂波动",
        c1_d="到期结算资金集中，瞬间上下波动可能变大。",
        c2_t="不会直接冲到 $60K",
        c2_d="到下午 5 点前一天内暴涨 +24% 现实中很难。",
        c3_t="到期结束后才是真方向",
        c3_d="沉重的下注单结清之后，新资金流会重新确定方向。",
        foot="轻松图解 · 不是投资建议 · 基准 2026-12-25 07:25 KST",
    ),
    figcap='图 1. 今天 <strong>17:00 KST</strong> 约 <strong>$12B</strong> 期权到期一眼看懂 — 看涨 63% vs 看跌 37%，最大痛点 $60,000，现价 $48,300。图中数字基准为 2026-12-25 07:25 KST。',
    sum_k="3 秒总结",
    sum1_b="63% 的人押了「涨」（看涨）。", sum1_s="反过来，也有 37% 押「跌」（看跌）。",
    sum2_b="期权卖方赚得最多的价格是 $60,000。", sum2_s='离现价 $48,300 足足差 <em>+$11,700</em>。价格越往上走，被拉过去的力量越强。',
    sum3_b="今天 17:00 前后可能短暂波动。", sum3_s="到期结算结束后，新资金流会重新确定方向。",
    gloss_title="难懂的术语，一句话讲清",
    gloss=[("看涨 / 看跌（Call / Put）", "看涨 = 押「涨」 · 看跌 = 押「跌」"),
           ("最大痛点（Max Pain）", "期权卖方赚得最多的价格。它会把价格往这边拉"),
           ("核心 PCE", "剔除食品和能源的美国物价指数。偏高时更容易加息"),
           ("现货 ETF", "用证券账户买的比特币产品。净流入 = 钱进来，净流出 = 钱出去"),
           ("MVRV（0.95）", "看现价高于还是低于大家平均买入成本。低于 1 说明平均在亏"),
           ("SOPR", "看卖的人是赚了还是亏了。低于 1 说明亏着卖的人更多"),
           ("主导地位", "比特币在整个币市里的占比（%）。下降意味着资金流向山寨币")],
    views_h="人物与机构的 5 个观点",
    views_p='2026-12-24~25 X 公开帖要点 — 点每张卡片的<strong>查看 X 原文</strong>直接确认。',
    views_badge="n=5 样本",
    plain="简单来说", src="查看 X 原文 ↗",
    views=[
        dict(cls="opt", tag="乐观", date="2026-12-24", handle="@the_defi_report", role="",
             summary='恐慌情绪是否过度？机构承认风险，但仍在扩大数字资产与招聘；挖矿算力仅比去年高点低 −15.8%；BTC <a class="pulse-term" href="#pulseGlossary">主导地位</a> 54% 为 2024 年 12 月以来最低，与过去熊市底部附近相似。',
             plain='大家很害怕，但大机构还没有离开比特币。比特币占比（主导地位 54%）也像过去底部时那样降下来了。'),
        dict(cls="neu", tag="中性 · 观望", date="2026-12-25", handle="@LimWiseman", role="",
             summary='比特币在 $48,380 一线企稳，比前日小幅上涨。恐惧贪婪指数 13（极度恐慌）维持，12/23 美国现货 ETF 约 $20M 小幅净流入，<a class="pulse-term" href="#pulseGlossary">主导地位</a> 54.2% 维持。短期阻力 $49,500~$50,000，支撑 $46,500~$47,000。圣诞低流动性中反弹后观望。',
             plain='价格在 $48,380 撑住，恐慌指数还是 13（非常害怕）。ETF 进了一点钱。$49,500~50,000 看作天花板，$46,500~47,000 看作地板，正在观察。'),
        dict(cls="neu", tag="中性 · 链上", date="2026-12-24", handle="@gaah_im", role="引用 Alphractal SOPR 趋势信号",
             summary='<a class="pulse-term" href="#pulseGlossary">SOPR</a> 两条移动平均线自 2023 年初以来首次跌到 0.99 以下，但还未交叉。过去两个周期信号都在见底之后出现 — 2018 年 12 月 12 日底部 $3,400 之后 2019 年 1 月初 ~$3,800，2022 年 11 月 21 日底部 $15,800 之后 2023 年 1 月初 ~$17,100。',
             plain='亏着卖的人已经比赚着卖的人多（SOPR 低于 0.99）。但过去这种信号都是在见底之后才出现的。'),
        dict(cls="def", tag="防御 · 谨慎", date="2026-12-24", handle="@CryptoAvengerUK", role="",
             summary='BTC 已在实现价格（~$49.4K，<a class="pulse-term" href="#pulseGlossary">MVRV 0.95</a>）下方第 20 天。MVRV 跌破 1.0 后，过去两轮熊市在 2018~19 年又持续了 134 天（再跌 −34%），2022~23 年又持续了 179 天（再跌 −29%）。观点是：MVRV&lt;1 不是见底按钮，而是痛苦开始的地方。',
             plain='现价低于大家的平均买入价（MVRV 0.95，第 20 天）。过去跌破 1 之后还会再跌 4~6 个月。'),
        dict(cls="def", tag="防御 · 宏观", date="2026-12-24", handle="@JoeBitcoin_", role="",
             summary='12/23 收盘 $47,003（−2.03%），11 月 <a class="pulse-term" href="#pulseGlossary">PCE</a> 让 1 月加息概率达到 85%。展望中性到谨慎，关键看日线收盘能否守住 $46,600~$47,000。收复 $47,500 则 $48,100→$49,500，跌破 $46,600 则 $46,073→$45,500。12 月现货 ETF 净流出约 $2B。',
             plain='因为担心加息（PCE），氛围比较谨慎。今天收盘能否守住 $46,600~47,000 是关注点。'),
    ],
    cross_h="短期观点是噪音，判断要和长期指标一起看",
    cross_lead="今天的 X 观点偏向防御 — <strong>乐观 20% · 中性 40% · 防御 40%</strong>。用 BT Cycle 的 3 个长期指标交叉确认现在的位置。",
    cross_cards=[("/zh/bottom.html", "底部预测", "底部相似度分数", "长期指标看的底部接近度 →"),
                 ("/zh/peak.html", "顶部预测", "过热分数", "长期指标看的过热程度 →"),
                 ("/zh/halving.html", "减半", "减半位置", "在 4 年周期中的位置 →")],
    operator_note="<strong>运营者笔记</strong> — 短期噪音很吵，但真实的买卖判断请和长期指标（底部·过热）一起交叉确认。",
    faq_h="常见问题",
    faq=[
        ("市场脉搏的乐观、中性、防御比例是怎么计算的？",
         "以 2026-12-24~25 在 X（推特）上公开的 5 条市场方向相关帖子为样本，分类为乐观 1 条（20%）、中性·观望 2 条（40%）、谨慎·防御 2 条（40%）。样本只有 5 条（n=5），没有统计代表性，只是解读市场氛围的参考指标。"),
        ("今天比特币为什么涨跌？",
         "上涨的利好是中美贸易休战延长让华尔街以历史新高收盘（S&P 500 7,430.93），12/23 美国现货 ETF 转为 +$19.82M 净流入，盘中触及 $49,950。相反，11 月核心 PCE 3.4% 让 1 月美联储加息概率升到 85%，12 月现货 ETF 净流出（~$2B）持续，回吐到 $48,340 附近。"),
        ("只看市场脉搏就能决定买卖吗？",
         "不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——底部相似度（bottom.html）、过热分数（peak.html）、减半位置（halving.html）——一起交叉确认，本页不是投资建议。"),
        ("引用的数字和言论原文在哪里查看？",
         "点每张观点卡片的「查看 X 原文」按钮可直接跳到对应的 X 帖子。数字是 2026-12-25 07:00 KST 公开帖上显示的值，之后价格与资金流指标可能变化。"),
    ],
    faq3_html='不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——<a href="/zh/bottom.html">底部相似度</a>、<a href="/zh/peak.html">过热分数</a>、<a href="/zh/halving.html">减半位置</a>——一起交叉确认，本页不是投资建议。',
    disc_title="投资提示 · 来源声明",
    disc='本页是汇总 2026-12-24~25 在 X（推特）上公开的 5 条帖子的信息资料，不是投资建议，也不是买卖推荐。样本 n=5 没有统计代表性。请通过各观点卡片的<strong>查看 X 原文</strong>链接直接确认原文和语境。引用的数字以原帖显示的值为主，之后可能变化。加密资产属于可能损失全部本金的高风险资产。<a href="/zh/about.html#disclaimer">完整免责声明</a>',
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
    foot_bottom_l="市场脉搏来源：2026-12-24~25 X 公开帖 5 条（各卡片原文链接）· 样本 n=5",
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
                "datePublished": "2026-12-25",
                "dateModified": "2026-12-25",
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
    """순수 HTML/CSS 옵션 만기 인포그래픽 (한국어 PNG와 같은 내용·수치)."""
    return f'''<div class="pulse-infog">
            <div class="pulse-infog-top">
              <span class="pulse-infog-kicker">{info["kicker"]}</span>
              <strong class="pulse-infog-title">{info["title"]}</strong>
              <p class="pulse-infog-sub">{info["sub"]}</p>
            </div>

            <div class="pulse-infog-box">
              <h3 class="pulse-infog-h">{info["b1_h"]}</h3>
              <p class="pulse-infog-note">{info["b1_note"]}</p>
              <div class="pulse-infog-bar" role="img" aria-label="{info["b1_call"]} · {info["b1_put"]}">
                <span class="is-call">{info["b1_call"]}</span>
                <span class="is-put">{info["b1_put"]}</span>
              </div>
              <div class="pulse-infog-bar-cap">
                <span class="is-call">{info["b1_cap1"]}</span>
                <span class="is-put">{info["b1_cap2"]}</span>
              </div>
            </div>

            <div class="pulse-infog-box">
              <h3 class="pulse-infog-h">{info["b2_h"]}</h3>
              <p class="pulse-infog-note">{info["b2_note"]}</p>
              <div class="pulse-infog-prices">
                <span class="is-now"><em>{info["now_lbl"]}</em><b>$48,300</b></span>
                <span class="is-pain"><em>{info["pain_lbl"]}</em><b>$60,000</b></span>
              </div>
              <div class="pulse-infog-axis">
                <div class="pulse-infog-track" role="img" aria-label="$48,300 → $60,000 · {info["gap"]}">
                  <i class="pulse-infog-dot is-now"></i>
                  <i class="pulse-infog-dot is-pain"></i>
                </div>
                <div class="pulse-infog-ticks" aria-hidden="true">
                  <span class="is-first" style="left:0">$45K</span>
                  <span style="left:33.33%">$50K</span>
                  <span style="left:66.67%">$55K</span>
                  <span class="is-last" style="left:100%">$60K</span>
                </div>
              </div>
              <div class="pulse-infog-gap" aria-hidden="true">
                <span class="pulse-infog-gap-line"></span><b>{info["gap"]}</b><span class="pulse-infog-gap-line"></span>
              </div>
              <p class="pulse-infog-key">{info["key"]}</p>
            </div>

            <div class="pulse-infog-box">
              <h3 class="pulse-infog-h">{info["b3_h"]}</h3>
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
<meta property="article:published_time" content="2026-12-25T07:00:00+09:00">
<meta property="article:modified_time" content="2026-12-25T07:00:00+09:00">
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
            <span class="pulse-seg is-opt" style="width:20%"><b>20%</b></span>
            <span class="pulse-seg is-neu" style="width:40%"><b>40%</b></span>
            <span class="pulse-seg is-def" style="width:40%"><b>40%</b></span>
          </div>
          <ul class="pulse-legend">
            <li class="is-opt">
              <span class="pulse-legend-k"><i aria-hidden="true"></i>{d["l_opt"]}</span>
              <strong>20%<em>{d["l_opt_n"]}</em></strong>
            </li>
            <li class="is-neu">
              <span class="pulse-legend-k"><i aria-hidden="true"></i>{d["l_neu"]}</span>
              <strong>40%<em>{d["l_neu_n"]}</em></strong>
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
