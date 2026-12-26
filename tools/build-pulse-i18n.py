#!/usr/bin/env python3
"""시장 펄스(pulse.html) 5개 외국어판 생성기 (en·de·ja·es·zh) — 2026-12-27 갱신.

한국어 pulse.html(기준 2026-12-27 07:30 KST)의 구조·수치·X 원문 URL 5건·
기준 시각·면책 고지를 그대로 옮기고, '오늘의 쉬운 그림 해설'(성탄 랠리 하루 만에 식었나)은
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
    "https://x.com/gaah_im/status/2136779105731231807",
    "https://x.com/glassnode/status/2136825142730998248",
    "https://x.com/JoeBitcoin_/status/2136799996523520075",
    "https://x.com/RatesAndCrypto/status/2136905392802103644",
    "https://x.com/RatesAndCrypto/status/2136917585518027197",
]

# ---------------------------------------------------------------------------
# 언어별 문구
# ---------------------------------------------------------------------------
T = {}

T["en"] = {'title': 'Why did Bitcoin move today? Market pulse at a glance | BT Cycle',
 'desc': "Today's reasons Bitcoin rose or fell, and investor sentiment — explained in one picture and 3 lines every morning. Optimistic "
         '40% · Neutral 40% · Defensive 20%.',
 'keywords': 'bitcoin market pulse, bitcoin sentiment, why did bitcoin move today, X twitter views, bitcoin market temperature, short-term '
             'holders, spot ETF net inflow, fear and greed index, halving price, put option premium',
 'author': 'Chiyong Kim | BT Cycle operator',
 'tw_title': 'Bitcoin Market Pulse: why Bitcoin moved today | BT Cycle',
 'tw_desc': "Bitcoin's rise and fall reasons and investor sentiment, explained without jargon in one picture and 3 lines every morning.",
 'art_headline': 'Why Bitcoin moved today — market pulse from 5 X views (2026-12-27)',
 'art_desc': 'A market-sentiment snapshot that splits 5 public X (Twitter) views from Dec 26–27, 2026 into optimistic, neutral and '
             "defensive, with today's market temperature, reasons for the move and flow points.",
 'art_about': 'Bitcoin market sentiment',
 'bc2': 'Market Pulse',
 'skip': 'Skip to content',
 'menu_open': 'Open menu',
 'nav_aria': 'Main menu',
 'lang_aria': 'Language',
 'nav': [('/en/', 'Dashboard'),
         ('/en/pulse.html', 'Pulse'),
         ('/en/bottom.html', 'Bottom'),
         ('/en/peak.html', 'Peak'),
         ('/en/halving.html', 'Halving'),
         ('/en/wallets.html', 'Wallets'),
         ('/en/altcoins.html', 'Altcoins'),
         ('/en/cashflow.html', 'Cashflow'),
         ('/en/why-bitcoin.html', 'Why Bitcoin'),
         ('/en/guides/', 'Guides'),
         ('/en/about.html', 'About'),
         ('/contact.html', 'Contact')],
 'eyebrow': 'Bitcoin Market Pulse · 2026-12-27',
 'h1': 'Today’s Bitcoin: <span class="hl">why</span> did it move?',
 'lead': 'We gathered 5 public market views posted on X (Twitter) on Dec 26–27, 2026 and split them into <strong>optimistic, neutral and '
         'defensive</strong>. The sample is small (n=5), so please read it only as a reference for the mood. Unfamiliar terms are '
         'explained in one line in the <a class="pulse-term" href="#easy-picture">easy picture guide</a> below.',
 'stamp1': 'As of 2026-12-27 07:30 KST',
 'stamp2': 'X public posts sample n=5',
 'stamp3': 'Not investment advice',
 'gauge_k': 'Today’s market temperature',
 'gauge_verdict': '<span class="hl">Optimistic and Neutral at 40% each</span> — still a range',
 'gauge_n': 'Sample n=5 · Dec 26–27, 2026',
 'gauge_aria': 'Market view thermometer: optimistic 2 posts 40%, neutral 2 posts 40%, defensive 1 post 20% — optimistic and neutral tie at '
               '40% each',
 'gauge_read': 'The Christmas push to $50,681 was rejected at $50,100 and slipped to $48,620 before buyers brought it back to about '
               '$49,150. Optimistic (40%) leans on short-term holders stopping loss-selling after 49 days and on Glassnode’s note that '
               'holding above $51,000 would put the market back on a bullish footing; Neutral (40%) points to the $48,600~$49,500 range '
               'and a 70% drop in crash-protection option premiums; Defensive (20%) points to a cycle warning — 980 days after the '
               'halving, price is below its halving-day level of $64,000.',
 'l_opt': 'Optimistic',
 'l_neu': 'Neutral',
 'l_def': 'Defensive',
 'l_opt_n': '2 posts',
 'l_neu_n': '2 posts',
 'l_def_n': '1 post',
 'why_h': 'Why it rose and fell today',
 'why_p': 'The reasons it rose, the reasons it gave back, and flows — in three cards.',
 'up_badge': '↑ Why it rose',
 'up_k': 'Low defended by buyers',
 'up_num': '$48,620',
 'up_p': 'After being rejected at <strong>$50,100</strong> on the night of Dec 26, Bitcoin dipped to <strong '
         'class="nowrap">$48,620</strong> before buyers stepped in and lifted it back into the low $49,000s. The higher-low recovery off '
         'the Dec 21 low of <strong class="nowrap">$44,425</strong> is intact, and short-term holders stopped selling at a loss after 49 '
         'straight days (1.001 on Dec 24, 1.004 on Dec 25). In options, the premium gap for short-term crash protection <strong>narrowed '
         '70%</strong> from early December.',
 'down_badge': '↓ Why it gave back',
 'down_k': 'Rejected at the supply wall',
 'down_num': '$50,100',
 'down_p': 'After the Christmas high of <strong class="nowrap">$50,681</strong>, Bitcoin ran into supply near <strong '
           'class="nowrap">$50,100</strong> on Dec 26, gave back the $49,500 pivot and slid to <strong class="nowrap">$48,620</strong> in '
           'thin holiday order books. At 07:30 KST on Dec 27 it trades near <strong class="nowrap">$49,150</strong> (<strong '
           'class="nowrap">−1.3%</strong> in 24h), still below $50,000. Fear &amp; Greed has stayed at <strong>15 (extreme fear)</strong> '
           'for 44 straight days, and at 980 days after the April 2024 halving price sits <strong class="nowrap">23%</strong> below its '
           'halving-day <strong class="nowrap">$64,000</strong>.',
 'flow_badge': '⇄ Flow point',
 'flow_k': 'Dec 24 ETF +$281.7M · next print Dec 28 (Mon)',
 'flow_num': '+$281.7M',
 'flow_p': 'The last US spot ETF print (<strong>Dec 24</strong>, US markets closed Dec 25–26) was <strong class="nowrap">+$281.7M</strong> '
           'net — the biggest since Dec 8 — led by FBTC +$140.8M and IBIT +$135.7M; the next flows come when markets reopen on '
           '<strong>Monday, Dec 28</strong>. Addresses holding 10–10,000 BTC have added more than <strong class="nowrap">80,000 '
           'BTC</strong> since Dec 17, while BlackRock’s IBIT short interest hit a record <strong class="nowrap">79.4M</strong> shares '
           '(<strong class="nowrap">$2.04B</strong>, +54.9% in two weeks) as of the Dec 15 settlement. Open interest stands near <strong '
           'class="nowrap">350,000 BTC</strong>. Next macro test: FOMC minutes at 04:00 KST on Dec 31 (10-year Treasury 5.04%, about 85% '
           'odds of a January hike priced).',
 'easy_eyebrow': 'Easy Picture Guide',
 'easy_h': 'Today’s easy picture guide',
 'easy_p': 'Put the hard numbers down for a moment and look first at <strong>one picture + plain words</strong>.',
 'easy_badge': 'Picture as of 2026-12-27 07:30 KST',
 'infog': {'kicker': 'Bitcoin in plain words',
           'title': 'Did the Santa rally fade in a day? — 3 numbers for today',
           'sub': 'Bitcoin slid to $48,620 on Dec 26 and is back near $49,150 — here is where it stands in three simple numbers.',
           'b1_h': '1. Price: $48,600 held, the ceiling is $49,500',
           'b1_note': 'At 07:30 KST it trades near $49,150 (−1.3% in 24h) after dipping to $48,620 overnight and bouncing.',
           'lad_high_e': '↑ Gate (Glassnode $51,000)',
           'lad_high_v': '$51,000',
           'lad_now_e': '● Now (07:30 KST)',
           'lad_now_v': 'about $49,150',
           'lad_low_e': "↓ Today's floor (Dec 26)",
           'lad_low_v': '$48,600',
           'b1_aria': "Gate $51,000 · now about $49,150 · today's floor $48,600",
           'b1_key': 'Key point: reclaim and hold $49,500 and $50,100 · $50,700 come back into view; lose $48,600 and $48,100 · $47,000 '
                     'open up.',
           'b2_h': '2. Option fear: down 70% from early December',
           'b2_note': 'Put options (crash insurance) cost $55M a day more than calls on average in early December. That gap is now 70% '
                      'smaller.',
           'm_have': 'Fear eased 70%',
           'm_gap': '30% left',
           'm_have_w': '70%',
           'm_gap_w': '30%',
           'm_aria': 'Options fear premium cut 70%, 30% remains',
           'cap_left': '↑ 1-week skew −50.6%',
           'cap_right': '↓ 3M·6M skew still above early Dec',
           'b3_h': '3. Cycle: day 980 after the halving — still below the halving-day price',
           'b3_note': 'Halving in April 2024: about $64,000 → now $49,369 (−23%). At the same point the last two cycles were 6.2x and '
                      '2.5x.',
           'd_plus_e': 'Dec 24 ETF, one day (FBTC +$140.8M · IBIT +$135.7M)',
           'd_plus_v': '+$281.7M',
           'd_minus_e': 'vs the halving-day price ($64,000 → $49,369)',
           'd_minus_v': '−23%',
           'd_aria': 'Dec 24 ETF one day +$281.7M · 23% below the halving-day price',
           'b4_h': "So here's how to read it now",
           'c1_t': 'Up: $49,500 → $50,100 → $50,700',
           'c1_d': "Reclaim and hold them and the upside opens. Glassnode's “bullish footing” needs a sustained move above $51,000.",
           'c2_t': 'Down: $48,600 → $48,100 → $47,000',
           'c2_d': 'The range floor. Holiday order books are thin, so a break can move fast.',
           'c3_t': 'Next: ETFs back Dec 28 (Mon) · FOMC minutes 04:00 KST Dec 31',
           'c3_d': 'Whether ETF money comes back after the holiday, and the tone of the minutes, are the first tests.',
           'foot': 'Plain-language infographic · Not investment advice · As of 2026-12-27 07:30 KST'},
 'figcap': "Figure 1. Santa-rally check — about <strong>$49,150</strong> now, gate <strong>$51,000</strong> · today's floor "
           '<strong>$48,600</strong> · option fear premium <strong>70%</strong> smaller · <strong>−23%</strong> below the halving-day '
           'price. Figures as of 2026-12-27 07:30 KST.',
 'sum_k': '3-second summary',
 'sum1_b': 'Christmas $50,681 → Dec 26 $48,620 → now about $49,150.',
 'sum1_s': 'Reclaim $49,500 and $50,100 · $50,700 open up; lose $48,600 and $48,100 · $47,000 open up.',
 'sum2_b': 'Crash-protection option premiums fell 70% from early December.',
 'sum2_s': 'The one-week skew is back down 50.6% from its level, but 3-month and 6-month skew are still above early December.',
 'sum3_b': 'ETFs: +$281.7M on Dec 24; next print Dec 28 (Mon).',
 'sum3_s': 'Day 980 after the halving is still 23% below the $64,000 halving-day price. Fear &amp; Greed is 15 (extreme fear).',
 'gloss_title': 'Hard terms, one line each',
 'gloss': [('Short-term holder', 'Someone who bought recently. They react fast and sell when they are in a loss'),
           ('Call / Put', 'Call = a bet that price goes up · Put = a bet that price goes down'),
           ('Option premium', 'The price of an option contract. Pricier puts than calls mean more fear of a crash'),
           ('Skew (25-delta)', 'How much more the market pays for downside protection than upside bets. Falling skew means fear is easing'),
           ('Halving', 'Roughly every 4 years the mining reward is cut in half. In April 2024 Bitcoin was about $64,000'),
           ('Spot ETF', 'A Bitcoin product bought through a brokerage account. Net inflow = money coming in, net outflow = money leaving'),
           ('Fear &amp; Greed (15)', 'A 0–100 mood gauge. 15 is “extreme fear” — a very scared market'),
           ('Open interest', 'The total of futures and options contracts still open. More of it means bigger price swings are possible')],
 'views_h': '5 views from people and institutions',
 'views_p': 'Key points from public X posts of Dec 26–27, 2026 — open <strong>View original on X</strong> on each card to check directly.',
 'views_badge': 'n=5 sample',
 'plain': 'In plain words',
 'src': 'View original on X ↗',
 'views': [{'cls': 'opt',
            'tag': 'Optimistic · On-chain',
            'date': '2026-12-26',
            'handle': '@gaah_im',
            'role': '',
            'summary': 'Short-term holders just stopped selling at a loss after 49 days in a row. The ratio sat below 1 every day from Nov '
                       '5 to Dec 23, then printed 1.001 on Dec 24 and 1.004 on Dec 25, with BTC at $49,865. Only one streak since 2012 was '
                       'longer: 55 days in May–June 2018. The lows of 2015, 2018 and 2022 all came during streaks of 20+ days — but so did '
                       'several lows that later broke.',
            'plain': 'Short-term holders stopped selling at a loss after 49 days. Past big bottoms looked the same — but not every such '
                     'streak was a bottom.'},
           {'cls': 'opt',
            'tag': 'Optimistic · Conditional',
            'date': '2026-12-26',
            'handle': '@glassnode',
            'role': '',
            'summary': 'After two weeks of tighter and tighter trading, bitcoin:native (Glassnode’s own Bitcoin price series) broke higher '
                       'and held up over Christmas, and is now trading at the top of its range. Glassnode says a sustained move above $51K '
                       'would put the market back on a bullish footing.',
            'plain': 'It broke out of a narrowing range and held through Christmas. Sustained above $51,000, Glassnode calls it a bullish '
                     'footing again.'},
           {'cls': 'neu',
            'tag': 'Neutral · Watching',
            'date': '2026-12-26',
            'handle': '@JoeBitcoin_',
            'role': '',
            'summary': 'At about 21:20 KST on Dec 26 Bitcoin was around $49,187 (−2.1% in 24h). It met supply at $50,100 overnight, lost '
                       'the $49,500 pivot and dipped to $48,620 before bouncing into the low $49,000s. The higher-low recovery off the Dec '
                       '21 low of $44,425 remains intact, but short-term momentum is trapped in a tight $48,600–$49,500 range. Technical '
                       'score 5/10, neutral (range-bound); Fear &amp; Greed 15. Reclaiming $49,500 puts $50,100 and $50,700 back in play; '
                       'losing $48,600 opens $48,100 and $47,000.',
            'plain': 'Right now it is between $48,600 (floor) and $49,500 (ceiling), looking for direction. Above $49,500 it looks up; '
                     'below $48,600 it looks down.'},
           {'cls': 'neu',
            'tag': 'Neutral · Options',
            'date': '2026-12-27',
            'handle': '@RatesAndCrypto',
            'role': '',
            'summary': 'Traders are finally easing off the panic bid for short-term crash protection. In early December put-option '
                       'premiums outpaced call premiums by a daily average of $55M, near a two-year high; that gap has narrowed 70%. '
                       'Between Dec 16 and Dec 24 the 25-delta skew fell 50.6% on one-week options and 34.1% on one-month contracts, back '
                       'below early-December levels with BTC near $49,400. Three-month and six-month skew are still above where they '
                       'started the month — traders are relaxing for the next few weeks, not the next few quarters.',
            'plain': 'Short-term “crash insurance” got 70% cheaper. But insurance for several months out is still expensive.'},
           {'cls': 'def',
            'tag': 'Defensive · Cycle history',
            'date': '2026-12-27',
            'handle': '@RatesAndCrypto',
            'role': '',
            'summary': '980 days after the April 2024 halving, Bitcoin is trading below its halving-day price: about $64,000 then, $49,369 '
                       'now — roughly 23% lower. At the same point in the last two cycles price was 6.2x the halving price (2016) and 2.5x '
                       '(2020), and both of those dates landed close to the bear-market bottom. Even the bottoms were multiples above the '
                       'halving.',
            'plain': 'In past cycles the same point was 2.5~6x the halving price. This time it is 23% below it.'}],
 'cross_h': 'Short-term views are noise — judge with the long-term indicators',
 'cross_lead': 'Today’s X views are <strong>optimistic 40% · neutral 40% · defensive 20%</strong> — optimistic and neutral are tied. '
               'Cross-check where we stand on BT Cycle’s three long-term indicators.',
 'cross_cards': [('/en/bottom.html', 'Bottom', 'Bottom similarity score', 'How close to a bottom on long-term indicators →'),
                 ('/en/peak.html', 'Peak', 'Overheat score', 'How overheated by long-term indicators →'),
                 ('/en/halving.html', 'Halving', 'Halving position', 'Where we are in the 4-year cycle →')],
 'operator_note': '<strong>Operator’s note</strong> — Short-term noise is loud, but check real trading decisions against the long-term '
                  'indicators (bottom · overheat) as well.',
 'faq_h': 'Frequently asked questions',
 'faq': [('How are the market pulse’s optimistic, neutral and defensive percentages calculated?',
          'We sampled the 5 public posts about market direction on X (Twitter) from Dec 26–27, 2026, and classified them as optimistic 2 '
          '(40%), neutral·watching 2 (40%), cautious·defensive 1 (20%). With only 5 posts (n=5), there is no statistical '
          'representativeness; it is a reference indicator for reading the market mood.'),
         ('Why did Bitcoin rise or fall today?',
          'The supports were buyers defending $48,620 on the night of Dec 26, short-term holders stopping loss-selling after 49 days '
          '(1.001 on Dec 24, 1.004 on Dec 25) and the crash-protection option premium narrowing 70% from early December. On the other '
          'side, after the Christmas high of $50,681, supply at $50,100 pushed price back through the $49,500 pivot and it trades near '
          '$49,150 at 07:30 KST, −1.3% in 24h, still below $50,000. Fear and Greed has stayed at 15 (extreme fear) for 44 days, and at day '
          '980 after the halving price is 23% below the halving-day $64,000.'),
         ('Can I decide to trade based on the market pulse alone?',
          'No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement together '
          'with BT Cycle’s long-term indicators — bottom similarity (bottom.html), overheat score (peak.html) and halving position '
          '(halving.html). This page is not investment advice.'),
         ('Where can I check the original source of the figures and quotes?',
          'Each view card’s ‘View original on X’ button takes you straight to that X post. The figures are the values shown in public '
          'posts as of 07:30 KST on 2026-12-27; prices and flow indicators may change afterwards.')],
 'faq3_html': 'No. The market pulse is reference material arranging short-term views and news catalysts. Check your actual judgement '
              'together with BT Cycle’s long-term indicators — <a href="/en/bottom.html">bottom similarity</a>, <a '
              'href="/en/peak.html">overheat score</a> and <a href="/en/halving.html">halving position</a>. This page is not investment '
              'advice.',
 'disc_title': 'Investor notice · Sources',
 'disc': 'This page is information summarising 5 posts publicly available on X (Twitter) on Dec 26–27, 2026 and is not investment advice '
         'nor a recommendation to buy or sell. A sample of n=5 has no statistical representativeness. Open the <strong>View original on '
         'X</strong> link on each view card to check the original text and context. Quoted figures are as shown in the original posts and '
         'may change afterwards. Crypto assets are high-risk and you can lose your entire principal. <a '
         'href="/en/about.html#disclaimer">Full disclaimer</a>',
 'foot_brand': 'Free tools and guides for reading the Bitcoin cycle in numbers. Not a buy signal — a calculator so you can decide for '
               'yourself.',
 'foot_tools_h': 'Tools',
 'foot_tools': [('/en/', 'Cycle dashboard'),
                ('/en/pulse.html', 'Today’s market pulse'),
                ('/en/bottom.html', 'Bottom dashboard'),
                ('/en/peak.html', 'Peak predictor'),
                ('/en/cashflow.html', 'Cashflow calculator (FIRE)'),
                ('/en/why-bitcoin.html', 'Why Bitcoin'),
                ('/en/strategies.html', 'Strategies &amp; backtest'),
                ('/en/wallets.html', 'Wallets comparison'),
                ('/en/halving.html', 'Halving &amp; cycle'),
                ('/en/altcoins.html', 'Altcoin top 30')],
 'foot_site_h': 'Site',
 'foot_site': [('/en/guides/', 'Guides'), ('/en/about.html', 'About &amp; data sources'), ('/contact.html', 'Contact')],
 'foot_privacy': ('/en/privacy.html', 'Privacy policy'),
 'foot_terms': ('/en/terms.html', 'Terms of use'),
 'foot_disc': 'For information only; not investment advice. Prices may be delayed or inaccurate. © <span data-year>2026</span> BT Cycle. '
              'All rights reserved.',
 'foot_bottom_l': 'Market pulse sources: 5 public X posts of Dec 26–27, 2026 (original link on each card) · sample n=5',
 'foot_links': [('/en/privacy.html', 'Privacy'),
                ('/en/terms.html', 'Terms'),
                ('/en/about.html', 'Operator'),
                ('/en/about.html#verification', 'Methodology'),
                ('/en/about.html#sources', 'Data sources'),
                ('/en/about.html#disclaimer', 'Disclaimer')]}

T["de"] = {'title': 'Warum bewegte sich Bitcoin heute? Marktpuls auf einen Blick | BT Cycle',
 'desc': 'Warum Bitcoin heute stieg oder fiel und wie die Anlegerstimmung ist — jeden Morgen in einem Bild und 3 Zeilen einfach erklärt. '
         'Optimistisch 40% · Neutral 40% · Defensiv 20%.',
 'keywords': 'Bitcoin Marktpuls, Bitcoin Stimmung, warum Bitcoin heute, X Twitter Stimmen, Bitcoin Markttemperatur, Kurzfrist-Halter, '
             'Spot-ETF Nettozufluss, Fear und Greed Index, Halving-Preis, Put-Optionsprämie',
 'author': 'Chiyong Kim | Betreiber von BT Cycle',
 'tw_title': 'Bitcoin-Marktpuls: Warum Bitcoin heute bewegte | BT Cycle',
 'tw_desc': 'Gründe für Bitcoins Anstieg und Rückfall und die Anlegerstimmung, ohne Fachjargon in einem Bild und 3 Zeilen erklärt.',
 'art_headline': 'Warum sich Bitcoin heute bewegte — Marktpuls aus 5 X-Stimmen (2026-12-27)',
 'art_desc': 'Ein Stimmungsbild des Marktes: 5 öffentliche X-Posts (Twitter) vom 26.–27.12.2026, geteilt in optimistisch, neutral und '
             'defensiv, mit heutiger Markttemperatur, Gründen für die Bewegung und Kapitalfluss-Punkten.',
 'art_about': 'Bitcoin-Marktstimmung',
 'bc2': 'Marktpuls',
 'skip': 'Zum Inhalt springen',
 'menu_open': 'Menü öffnen',
 'nav_aria': 'Hauptmenü',
 'lang_aria': 'Sprache',
 'nav': [('/de/', 'Dashboard'),
         ('/de/pulse.html', 'Puls'),
         ('/de/bottom.html', 'Boden'),
         ('/de/peak.html', 'Top'),
         ('/de/halving.html', 'Halving'),
         ('/de/wallets.html', 'Wallets'),
         ('/de/altcoins.html', 'Altcoins'),
         ('/de/cashflow.html', 'Cashflow'),
         ('/de/why-bitcoin.html', 'Warum Bitcoin'),
         ('/de/guides/', 'Guides'),
         ('/de/about.html', 'Über'),
         ('/contact.html', 'Kontakt')],
 'eyebrow': 'Bitcoin Market Pulse · 2026-12-27',
 'h1': 'Bitcoin heute: <span class="hl">Warum</span> bewegte er sich?',
 'lead': 'Wir haben 5 öffentliche Marktmeinungen auf X (Twitter) vom 26.–27.12.2026 gesammelt und in <strong>optimistisch, neutral und '
         'defensiv</strong> geteilt. Die Stichprobe ist klein (n=5) — bitte nur als Anhaltspunkt für die Stimmung lesen. Unbekannte '
         'Begriffe stehen unten im <a class="pulse-term" href="#easy-picture">einfachen Bild-Guide</a> in einer Zeile erklärt.',
 'stamp1': 'Stand 2026-12-27 07:30 KST',
 'stamp2': 'Öffentliche X-Posts, Stichprobe n=5',
 'stamp3': 'Keine Anlageberatung',
 'gauge_k': 'Heutige Markttemperatur',
 'gauge_verdict': '<span class="hl">Optimistisch und Neutral je 40%</span> — noch eine Range',
 'gauge_n': 'Stichprobe n=5 · 26.–27.12.2026',
 'gauge_aria': 'Thermometer der Marktmeinungen: optimistisch 2 Posts 40%, neutral 2 Posts 40%, defensiv 1 Post 20% — optimistisch und '
               'neutral gleichauf bei 40%',
 'gauge_read': 'Der Sprung über $50,000 an Weihnachten bis $50,681 wurde bei $50,100 abgewiesen und fiel bis $48,620, bevor Käufer den '
               'Kurs auf rund $49,150 zurückhoben. Optimistisch (40%) stützt sich darauf, dass Kurzfrist-Halter nach 49 Tagen aufhörten, '
               'mit Verlust zu verkaufen, und auf Glassnodes Aussage, dass ein anhaltender Stand über $51,000 den Markt wieder auf eine '
               'bullische Basis stellen würde; Neutral (40%) verweist auf die Range $48,600~$49,500 und eine 70% niedrigere '
               'Absturz-Versicherungsprämie bei Optionen; Defensiv (20%) auf eine Zyklus-Warnung — 980 Tage nach dem Halving liegt der '
               'Kurs unter dem Halving-Tag von $64,000.',
 'l_opt': 'Optimistisch',
 'l_neu': 'Neutral',
 'l_def': 'Defensiv',
 'l_opt_n': '2 Posts',
 'l_neu_n': '2 Posts',
 'l_def_n': '1 Post',
 'why_h': 'Warum stieg und fiel es heute',
 'why_p': 'Gründe für den Anstieg · Gründe für den Rückzug · Kapitalfluss — in drei Karten.',
 'up_badge': '↑ Grund für den Anstieg',
 'up_k': 'Von Käufern verteidigtes Tief',
 'up_num': '$48,620',
 'up_p': 'Nach der Abweisung bei <strong>$50,100</strong> in der Nacht zum 26.12. fiel Bitcoin bis <strong '
         'class="nowrap">$48,620</strong>, bevor Käufer eingriffen und ihn in die unteren $49,000 zurückhoben. Die Erholung mit höheren '
         'Tiefs vom 21.12. (<strong class="nowrap">$44,425</strong>) ist intakt, und Kurzfrist-Halter hörten nach 49 Tagen in Folge auf, '
         'mit Verlust zu verkaufen (1.001 am 24.12., 1.004 am 25.12.). Bei Optionen ist der Prämienabstand für kurzfristige '
         'Absturz-Absicherung seit Anfang Dezember um <strong>70%</strong> geschrumpft.',
 'down_badge': '↓ Grund für den Rückzug',
 'down_k': 'An der Angebotsmauer abgewiesen',
 'down_num': '$50,100',
 'down_p': 'Nach dem Weihnachtshoch von <strong class="nowrap">$50,681</strong> traf Bitcoin am 26.12. bei <strong '
           'class="nowrap">$50,100</strong> auf Angebot, gab den Pivot $49,500 ab und rutschte bei dünnem Feiertags-Orderbuch bis <strong '
           'class="nowrap">$48,620</strong>. Am 27.12. um 07:30 KST steht der Kurs bei rund <strong class="nowrap">$49,150</strong> '
           '(<strong class="nowrap">−1.3%</strong> in 24h), weiter unter $50,000. Fear &amp; Greed bleibt seit 44 Tagen bei <strong>15 '
           '(extreme Angst)</strong>, und 980 Tage nach dem Halving im April 2024 liegt der Kurs <strong class="nowrap">23%</strong> unter '
           'dem Halving-Tag von <strong class="nowrap">$64,000</strong>.',
 'flow_badge': '⇄ Kapitalfluss',
 'flow_k': 'ETF 24.12. +$281.7M · nächste Zahl 28.12. (Mo.)',
 'flow_num': '+$281.7M',
 'flow_p': 'Die letzte US-Spot-ETF-Zahl (<strong>24.12.</strong>, US-Börsen am 25.–26.12. geschlossen) war <strong '
           'class="nowrap">+$281.7M</strong> netto — der stärkste Tag seit dem 8.12. — angeführt von FBTC +$140.8M und IBIT +$135.7M; die '
           'nächsten Flüsse kommen zur Wiedereröffnung am <strong>Montag, 28.12.</strong>. Adressen mit 10–10.000 BTC haben seit dem '
           '17.12. mehr als <strong class="nowrap">80,000 BTC</strong> hinzugekauft, während der Leerverkaufsbestand in BlackRocks IBIT '
           'per 15.12.-Abrechnung auf einen Rekord von <strong class="nowrap">79.4M</strong> Aktien (<strong '
           'class="nowrap">$2.04B</strong>, +54.9% in zwei Wochen) stieg. Das offene Interesse liegt bei rund <strong '
           'class="nowrap">350,000 BTC</strong>. Nächster Makro-Test: FOMC-Minutes am 31.12. um 04:00 KST (US-10-Jährige 5.04%, rund 85% '
           'Wahrscheinlichkeit einer Fed-Erhöhung im Januar eingepreist).',
 'easy_eyebrow': 'Easy Picture Guide',
 'easy_h': 'Heutige Bild-Erklärung — ganz einfach',
 'easy_p': 'Die schwierigen Zahlen kurz beiseitelegen und zuerst <strong>ein Bild + einfache Worte</strong> ansehen.',
 'easy_badge': 'Bildstand 2026-12-27 07:30 KST',
 'infog': {'kicker': 'Bitcoin einfach erklärt',
           'title': 'Santarally in einem Tag verpufft? — 3 Zahlen für heute',
           'sub': 'Bitcoin fiel am 26.12. bis $48,620 und liegt wieder bei rund $49,150 — drei einfache Zahlen zeigen, wo wir stehen.',
           'b1_h': '1. Kurs: $48,600 hielt, die Decke liegt bei $49,500',
           'b1_note': 'Um 07:30 KST rund $49,150 (−1.3% in 24h), nachdem er in der Nacht bis $48,620 fiel und abprallte.',
           'lad_high_e': '↑ Hürde (Glassnode $51,000)',
           'lad_high_v': '$51,000',
           'lad_now_e': '● Jetzt (07:30 KST)',
           'lad_now_v': 'ca. $49,150',
           'lad_low_e': '↓ Tagesboden (26.12.)',
           'lad_low_v': '$48,600',
           'b1_aria': 'Hürde $51,000 · jetzt ca. $49,150 · Tagesboden $48,600',
           'b1_key': 'Kernpunkt: $49,500 zurückerobern und halten öffnet $50,100 · $50,700; fällt $48,600, öffnen sich $48,100 · $47,000.',
           'b2_h': '2. Options-Angst: 70% unter Anfang Dezember',
           'b2_note': 'Put-Optionen (Absturz-Versicherung) kosteten Anfang Dezember im Schnitt $55M pro Tag mehr als Calls. Dieser Abstand '
                      'ist jetzt 70% kleiner.',
           'm_have': 'Angst −70%',
           'm_gap': 'Rest 30%',
           'm_have_w': '70%',
           'm_gap_w': '30%',
           'm_aria': 'Options-Angstprämie um 70% gesenkt, 30% verbleiben',
           'cap_left': '↑ 1-Wochen-Skew −50.6%',
           'cap_right': '↓ 3M·6M-Skew noch über Anfang Dez.',
           'b3_h': '3. Zyklus: Tag 980 nach dem Halving — noch unter dem Halving-Preis',
           'b3_note': 'Halving April 2024: rund $64,000 → jetzt $49,369 (−23%). Zum selben Zeitpunkt lagen die letzten zwei Zyklen bei '
                      '6.2x und 2.5x.',
           'd_plus_e': 'ETF 24.12. ein Tag (FBTC +$140.8M · IBIT +$135.7M)',
           'd_plus_v': '+$281.7M',
           'd_minus_e': 'vs. Halving-Tag ($64,000 → $49,369)',
           'd_minus_v': '−23%',
           'd_aria': 'ETF 24.12. ein Tag +$281.7M · 23% unter dem Halving-Tag',
           'b4_h': 'So liest man es jetzt',
           'c1_t': 'Oben: $49,500 → $50,100 → $50,700',
           'c1_d': 'Zurückerobern und halten öffnet die Oberseite. Glassnodes „bullische Basis“ braucht dauerhaft über $51,000.',
           'c2_t': 'Unten: $48,600 → $48,100 → $47,000',
           'c2_d': 'Der Boden der Range. Feiertags-Orderbücher sind dünn — ein Bruch kann schnell laufen.',
           'c3_t': 'Nächstes: ETF-Zahlen 28.12. (Mo.) · FOMC-Minutes 31.12. 04:00 KST',
           'c3_d': 'Ob ETF-Geld nach dem Feiertag zurückkommt und der Ton der Minutes sind die ersten Tests.',
           'foot': 'Einfaches Erklär-Bild · Keine Anlageberatung · Stand 2026-12-27 07:30 KST'},
 'figcap': 'Abbildung 1. Santarally-Check — jetzt rund <strong>$49,150</strong>, Hürde <strong>$51,000</strong> · Tagesboden '
           '<strong>$48,600</strong> · Options-Angstprämie <strong>70%</strong> kleiner · <strong>−23%</strong> unter dem Halving-Tag. '
           'Zahlen mit Stand 2026-12-27 07:30 KST.',
 'sum_k': '3-Sekunden-Zusammenfassung',
 'sum1_b': 'Weihnachten $50,681 → 26.12. $48,620 → jetzt rund $49,150.',
 'sum1_s': '$49,500 zurückerobert öffnet $50,100 · $50,700; fällt $48,600, öffnen sich $48,100 · $47,000.',
 'sum2_b': 'Die Absturz-Versicherung bei Optionen wurde seit Anfang Dezember um 70% billiger.',
 'sum2_s': 'Die 1-Wochen-Skew ist um 50.6% gefallen, doch 3- und 6-Monats-Skew liegen noch über Anfang Dezember.',
 'sum3_b': 'ETF: +$281.7M am 24.12.; nächste Zahl 28.12. (Mo.).',
 'sum3_s': 'Tag 980 nach dem Halving liegt noch 23% unter dem Halving-Preis von $64,000. Fear &amp; Greed bei 15 (extreme Angst).',
 'gloss_title': 'Schwierige Begriffe, in einer Zeile einfach',
 'gloss': [('Kurzfrist-Halter (STH)', 'Wer erst kürzlich gekauft hat. Sie reagieren schnell und verkaufen, wenn sie im Minus sind'),
           ('Call / Put', 'Call = Wette auf „steigt“ · Put = Wette auf „fällt“'),
           ('Optionsprämie', 'Der Preis eines Optionskontrakts. Teurere Puts als Calls bedeuten mehr Angst vor einem Absturz'),
           ('Skew (25-Delta)',
            'Wie viel teurer Absicherung nach unten gehandelt wird als Wetten nach oben. Sinkt sie, lässt die Angst nach'),
           ('Halving', 'Etwa alle 4 Jahre halbiert sich die Mining-Belohnung. Im April 2024 stand Bitcoin bei rund $64,000'),
           ('Spot-ETF', 'Bitcoin-Produkt über ein Wertpapierdepot. Nettozufluss = Geld kommt rein, Nettoabfluss = Geld geht raus'),
           ('Fear &amp; Greed (15)', 'Stimmungsbarometer von 0 bis 100. 15 ist „extreme Angst“ — ein sehr verunsicherter Markt'),
           ('Offenes Interesse',
            'Summe aller noch offenen Futures- und Optionskontrakte. Mehr davon kann größere Kursschwankungen bedeuten')],
 'views_h': '5 Stimmen von Personen und Institutionen',
 'views_p': 'Kernpunkte öffentlicher X-Posts vom 26.–27.12.2026 — öffnen Sie <strong>Original auf X ansehen</strong> auf jeder Karte, um '
            'direkt nachzulesen.',
 'views_badge': 'n=5 Stichprobe',
 'plain': 'Einfach gesagt',
 'src': 'Original auf X ansehen ↗',
 'views': [{'cls': 'opt',
            'tag': 'Optimistisch · On-Chain',
            'date': '2026-12-26',
            'handle': '@gaah_im',
            'role': '',
            'summary': 'Kurzfrist-Halter haben nach 49 Tagen in Folge aufgehört, mit Verlust zu verkaufen. Vom 5.11. bis 23.12. lag die '
                       'Kennzahl jeden Tag unter 1, dann 1.001 am 24.12. und 1.004 am 25.12. (BTC $49,865). Nur eine Serie seit 2012 war '
                       'länger: 55 Tage im Mai–Juni 2018. Die Tiefs 2015, 2018 und 2022 kamen alle nach Serien von 20+ Tagen — aber auch '
                       'mehrere Tiefs, die später brachen.',
            'plain': 'Kurzfrist-Halter hörten nach 49 Tagen auf, mit Verlust zu verkaufen. Frühere große Böden sahen genauso aus — aber '
                     'nicht jede solche Serie war ein Boden.'},
           {'cls': 'opt',
            'tag': 'Optimistisch · Bedingt',
            'date': '2026-12-26',
            'handle': '@glassnode',
            'role': '',
            'summary': 'Nach zwei Wochen immer engeren Handels ist bitcoin:native (die eigene Bitcoin-Preisreihe von Glassnode) nach oben '
                       'ausgebrochen und hat sich über Weihnachten gehalten; jetzt notiert er am oberen Rand der Range. Glassnode sagt: '
                       'Ein anhaltender Stand über $51K würde den Markt wieder auf eine bullische Basis stellen.',
            'plain': 'Er ist aus einer enger werdenden Range ausgebrochen und hielt über Weihnachten. Dauerhaft über $51,000 nennt '
                     'Glassnode wieder eine bullische Basis.'},
           {'cls': 'neu',
            'tag': 'Neutral · Abwarten',
            'date': '2026-12-26',
            'handle': '@JoeBitcoin_',
            'role': '',
            'summary': 'Am 26.12. gegen 21:20 KST lag Bitcoin bei rund $49,187 (−2.1% in 24h). In der Nacht traf er bei $50,100 auf '
                       'Angebot, gab den Pivot $49,500 ab und fiel bis $48,620, bevor er in die unteren $49,000 zurückprallte. Die '
                       'Erholung mit höheren Tiefs vom 21.12. ($44,425) bleibt intakt, kurzfristig steckt der Kurs aber in einer engen '
                       'Range $48,600–$49,500. Technik-Score 5/10, neutral (Range); Fear &amp; Greed 15. Über $49,500 öffnen sich $50,100 '
                       'und $50,700; unter $48,600 $48,100 und $47,000.',
            'plain': 'Jetzt liegt er zwischen $48,600 (Boden) und $49,500 (Decke) und sucht die Richtung. Über $49,500 geht der Blick nach '
                     'oben, unter $48,600 nach unten.'},
           {'cls': 'neu',
            'tag': 'Neutral · Optionen',
            'date': '2026-12-27',
            'handle': '@RatesAndCrypto',
            'role': '',
            'summary': 'Trader lassen vom Panikkauf kurzfristiger Absturz-Absicherung ab. Anfang Dezember kosteten Put-Prämien im '
                       'Tagesmittel $55M mehr als Call-Prämien (nahe einem Zweijahreshoch); dieser Abstand ist um 70% geschrumpft. '
                       'Zwischen 16. und 24.12. fiel die 25-Delta-Skew bei 1-Wochen-Optionen um 50.6% und bei 1-Monats-Kontrakten um 34.1% '
                       '— zurück unter das Niveau Anfang Dezember, bei BTC um $49,400. Die 3- und 6-Monats-Skew liegen aber noch über dem '
                       'Monatsanfang: Entspannung für die nächsten Wochen, nicht für die nächsten Quartale.',
            'plain': 'Die „Absturz-Versicherung“ für kurze Frist wurde 70% billiger. Für mehrere Monate im Voraus ist sie weiter teuer.'},
           {'cls': 'def',
            'tag': 'Defensiv · Zyklushistorie',
            'date': '2026-12-27',
            'handle': '@RatesAndCrypto',
            'role': '',
            'summary': '980 Tage nach dem Halving im April 2024 handelt Bitcoin unter seinem Halving-Tag: damals rund $64,000, heute '
                       '$49,369 — rund 23% tiefer. Zum selben Zeitpunkt lagen die letzten zwei Zyklen bei 6.2x (2016) und 2.5x (2020) des '
                       'Halving-Preises, und beide Termine lagen nahe am Bärenmarkt-Boden. Selbst die Böden lagen ein Vielfaches über dem '
                       'Halving.',
            'plain': 'In früheren Zyklen war derselbe Punkt 2.5~6x des Halving-Preises. Diesmal liegt er 23% darunter.'}],
 'cross_h': 'Kurzfristige Stimmen sind Lärm — urteilen Sie mit den Langfrist-Indikatoren',
 'cross_lead': 'Die heutigen X-Stimmen sind <strong>optimistisch 40% · neutral 40% · defensiv 20%</strong> — optimistisch und neutral '
               'gleichauf. Prüfen Sie unsere Lage mit den drei Langfrist-Indikatoren von BT Cycle gegen.',
 'cross_cards': [('/de/bottom.html', 'Boden', 'Bodenähnlichkeits-Score', 'Nähe zum Boden aus Langfrist-Indikatoren →'),
                 ('/de/peak.html', 'Top', 'Überhitzungs-Score', 'Überhitzung aus Langfrist-Indikatoren →'),
                 ('/de/halving.html', 'Halving', 'Halving-Position', 'Wo wir im 4-Jahres-Zyklus stehen →')],
 'operator_note': '<strong>Notiz des Betreibers</strong> — Kurzfristiger Lärm ist laut, aber echte Handelsentscheidungen bitte auch gegen '
                  'die Langfrist-Indikatoren (Boden · Überhitzung) prüfen.',
 'faq_h': 'Häufige Fragen',
 'faq': [('Wie werden die Prozentwerte optimistisch, neutral und defensiv im Marktpuls berechnet?',
          'Als Stichprobe dienten 5 öffentliche Posts zur Marktrichtung auf X (Twitter) vom 26.–27.12.2026; eingeteilt in optimistisch 2 '
          '(40%), neutral/abwarten 2 (40%), vorsichtig/defensiv 1 (20%). Bei nur 5 Posts (n=5) gibt es keine statistische '
          'Repräsentativität — es ist ein Referenzwert für die Marktstimmung.'),
         ('Warum stieg oder fiel Bitcoin heute?',
          'Getragen wurde er davon, dass Käufer in der Nacht zum 26.12. $48,620 verteidigten, Kurzfrist-Halter nach 49 Tagen aufhörten, '
          'mit Verlust zu verkaufen (1.001 am 24.12., 1.004 am 25.12.), und die Absturz-Versicherungsprämie bei Optionen seit Anfang '
          'Dezember um 70% schrumpfte. Dagegen drückte Angebot bei $50,100 nach dem Weihnachtshoch von $50,681 den Kurs unter den Pivot '
          '$49,500; um 07:30 KST liegt er bei rund $49,150 (−1.3% in 24h), weiter unter $50,000. Fear and Greed bleibt seit 44 Tagen bei '
          '15 (extreme Angst), und an Tag 980 nach dem Halving liegt der Kurs 23% unter dem Halving-Tag von $64,000.'),
         ('Kann ich allein anhand des Marktpulses über Käufe und Verkäufe entscheiden?',
          'Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche '
          'Entscheidung mit den Langfrist-Indikatoren von BT Cycle — Bodenähnlichkeit (bottom.html), Überhitzungs-Score (peak.html), '
          'Halving-Position (halving.html) — gegenprüfen. Diese Seite ist keine Anlageberatung.'),
         ('Wo kann ich die zitierten Zahlen und Aussagen im Original prüfen?',
          'Über die Schaltfläche ‘Original auf X ansehen’ auf jeder Stimmenkarte gelangt man direkt zum jeweiligen X-Post. Die Zahlen sind '
          'die in öffentlichen Posts angezeigten Werte mit Stand 2026-12-27 07:30 KST; Preise und Kapitalflussdaten können sich danach '
          'ändern.')],
 'faq3_html': 'Nein. Der Marktpuls ordnet kurzfristige Stimmen und Nachrichtentreiber ein und ist eine Referenz. Bitte die tatsächliche '
              'Entscheidung mit den Langfrist-Indikatoren von BT Cycle — <a href="/de/bottom.html">Bodenähnlichkeit</a>, <a '
              'href="/de/peak.html">Überhitzungs-Score</a>, <a href="/de/halving.html">Halving-Position</a> — gegenprüfen. Diese Seite ist '
              'keine Anlageberatung.',
 'disc_title': 'Anlegerhinweis · Quellenangabe',
 'disc': 'Diese Seite ist eine Informationsauswertung von 5 öffentlich auf X (Twitter) am 26.–27.12.2026 geposteten Beiträgen und keine '
         'Anlageberatung oder Kauf-/Verkaufsempfehlung. Eine Stichprobe von n=5 ist nicht statistisch repräsentativ. Über den Link '
         '<strong>Original auf X ansehen</strong> auf jeder Karte können Sie Originaltext und Kontext direkt prüfen. Die zitierten Zahlen '
         'entsprechen den Angaben in den Originalposts und können sich danach ändern. Kryptoanlagen sind hochriskant; ein Totalverlust des '
         'Einsatzes ist möglich. <a href="/de/about.html#disclaimer">Vollständiger Haftungshinweis</a>',
 'foot_brand': 'Kostenlose Werkzeuge und Guides, um den Bitcoin-Zyklus in Zahlen zu lesen. Kein Kaufsignal — ein Rechner, damit Sie selbst '
               'entscheiden können.',
 'foot_tools_h': 'Werkzeuge',
 'foot_tools': [('/de/', 'Zyklus-Dashboard'),
                ('/de/pulse.html', 'Heutiger Marktpuls'),
                ('/de/bottom.html', 'Boden-Dashboard'),
                ('/de/peak.html', 'Top-Prognose'),
                ('/de/cashflow.html', 'Cashflow-Rechner (FIRE)'),
                ('/de/why-bitcoin.html', 'Warum Bitcoin'),
                ('/de/strategies.html', 'Strategien &amp; Backtest'),
                ('/de/wallets.html', 'Wallets-Vergleich'),
                ('/de/halving.html', 'Halving &amp; Zyklus'),
                ('/de/altcoins.html', 'Altcoins Top 30')],
 'foot_site_h': 'Seite',
 'foot_site': [('/de/guides/', 'Guides'), ('/de/about.html', 'Über die Seite &amp; Datenquellen'), ('/contact.html', 'Kontakt')],
 'foot_privacy': ('/de/privacy.html', 'Datenschutzerklärung'),
 'foot_terms': ('/de/terms.html', 'Nutzungsbedingungen'),
 'foot_disc': 'Nur zu Informationszwecken, keine Anlageberatung. Angezeigte Preise können verzögert oder ungenau sein. © <span '
              'data-year>2026</span> BT Cycle. Alle Rechte vorbehalten.',
 'foot_bottom_l': 'Marktpuls-Quellen: 5 öffentliche X-Posts vom 26.–27.12.2026 (Original-Link auf jeder Karte) · Stichprobe n=5',
 'foot_links': [('/de/privacy.html', 'Datenschutz'),
                ('/de/terms.html', 'Nutzungsbedingungen'),
                ('/de/about.html', 'Betreiber'),
                ('/de/about.html#verification', 'Methodik'),
                ('/de/about.html#sources', 'Datenquellen'),
                ('/de/about.html#disclaimer', 'Haftungshinweis')]}

T["ja"] = {'title': 'ビットコインは今日なぜ動いた？ 市場心理をひと目で | BT Cycle',
 'desc': '今日ビットコインが上がった・下がった理由と投資家心理を、図と3行でやさしく解説する毎朝のブリーフィング。楽観 40%・中立 40%・防御 20%。',
 'keywords': 'ビットコイン 市場パルス, ビットコイン 心理, 今日 ビットコイン 理由, X みんなの見方, ビットコイン 市場温度, 短期保有者, 現物ETF 純流入, 恐怖貪欲指数, 半減期 価格, プットオプション プレミアム',
 'author': 'Chiyong Kim | BT Cycle 運営者',
 'tw_title': 'ビットコイン市場パルス：今日なぜ動いた？ | BT Cycle',
 'tw_desc': 'ビットコイン上昇・下落の理由と投資家心理を、むずかしい言葉なしで図と3行でやさしく見る毎朝のブリーフィングです。',
 'art_headline': '今日のビットコインはなぜ動いたか — Xの見方5件から見る市場パルス（2026-12-27）',
 'art_desc': '2026-12-26~27のX（Twitter）公開投稿5件を楽観・中立・防御に分け、今日の市場温度と上がった・下がった理由、需給のポイントをまとめた市場心理スナップショット。',
 'art_about': 'ビットコインの市場心理',
 'bc2': '市場パルス',
 'skip': '本文へスキップ',
 'menu_open': 'メニューを開く',
 'nav_aria': 'メインメニュー',
 'lang_aria': '言語',
 'nav': [('/ja/', 'ダッシュボード'),
         ('/ja/pulse.html', 'パルス'),
         ('/ja/bottom.html', '底値'),
         ('/ja/peak.html', '天井'),
         ('/ja/halving.html', '半減期'),
         ('/ja/wallets.html', 'ウォレット比較'),
         ('/ja/altcoins.html', 'アルトコイン'),
         ('/ja/cashflow.html', 'キャッシュフロー'),
         ('/ja/why-bitcoin.html', 'ビットコイン入門'),
         ('/ja/guides/', 'ガイド'),
         ('/ja/about.html', 'このサイト'),
         ('/contact.html', 'お問い合わせ')],
 'eyebrow': 'Bitcoin Market Pulse · 2026-12-27',
 'h1': '今日のビットコイン、<span class="hl">なぜ</span>動いた？',
 'lead': 'X（Twitter）に2026-12-26~27に公開された市場の見方5件を集め、<strong>楽観・中立・防御</strong>に分けました。件数が少ない（n=5）ので、雰囲気を読む参考としてだけ見てください。初めての用語は下の<a '
         'class="pulse-term" href="#easy-picture">やさしい図解</a>で一行にまとめています。',
 'stamp1': '基準 2026-12-27 07:30 KST',
 'stamp2': 'X 公開投稿サンプル n=5',
 'stamp3': '投資助言ではありません',
 'gauge_k': '今日の市場温度',
 'gauge_verdict': '<span class="hl">楽観と中立が40%ずつ</span> — まだレンジ内',
 'gauge_n': 'サンプル n=5 · 2026-12-26~27',
 'gauge_aria': '市場の見方の温度計：楽観 2件 40%、中立 2件 40%、防御 1件 20% で楽観と中立が40%ずつ',
 'gauge_read': 'クリスマスの$50,681は$50,100で跳ね返され、$48,620まで下げたあと買いが入って約$49,150に戻りました。楽観(40%)は短期保有者の損失売りが49日で止まったことと「$51,000以上を保てば再び強気の土台」というグラスノードの見方に、中立(40%)は$48,600~$49,500のレンジと「暴落保険」のオプションプレミアムが12月初旬比70%縮小したことに、防御(20%)は「半減期から980日目、半減期価格$64,000を下回る」というサイクルの警告に立っています。',
 'l_opt': '楽観',
 'l_neu': '中立',
 'l_def': '防御',
 'l_opt_n': '2件',
 'l_neu_n': '2件',
 'l_def_n': '1件',
 'why_h': '今日なぜ上がった・下がった',
 'why_p': '上がった材料 · 戻された材料 · 需給 — 3枚でまとめました。',
 'up_badge': '↑ 上がった理由',
 'up_k': '買いが守った安値',
 'up_num': '$48,620',
 'up_p': '12/26の夜、<strong>$50,100</strong>で跳ね返されて下げたビットコインは<strong '
         'class="nowrap">$48,620</strong>まで下がったあと、買いが入って$49,000台前半に戻りました。12/21の安値<strong '
         'class="nowrap">$44,425</strong>からの「安値を切り上げる回復」は続いており、短期保有者の損切りは49日連続で止まりました（12/24 1.001、12/25 '
         '1.004）。オプション市場でも短期的な「暴落保険」のプットプレミアムが12月初旬比<strong>70%</strong>縮小しました。',
 'down_badge': '↓ 戻された理由',
 'down_k': '売り壁に跳ね返された',
 'down_num': '$50,100',
 'down_p': 'クリスマス高値<strong class="nowrap">$50,681</strong>のあと、12/26に<strong '
           'class="nowrap">$50,100</strong>付近の売りにぶつかって$49,500のピボットを手放し、休日の薄い板のなか<strong class="nowrap">$48,620</strong>まで下げました。12/27 07:30 '
           'KST時点では約<strong class="nowrap">$49,150</strong>（24時間<strong '
           'class="nowrap">−1.3%</strong>）で、$50,000をまだ回復していません。恐怖強欲指数は<strong>15（極端な恐怖）</strong>のまま44日連続、半減期（2024年4月）から980日目の価格は半減期当日の<strong '
           'class="nowrap">$64,000</strong>より<strong class="nowrap">23%</strong>低い水準です。',
 'flow_badge': '⇄ 需給ポイント',
 'flow_k': '12/24 ETF +$281.7M · 次回発表は12/28(月)',
 'flow_num': '+$281.7M',
 'flow_p': '最後の米現物ETFの発表（<strong>12/24</strong>、米国市場は12/25~26休場）は<strong class="nowrap">+$281.7M</strong>の純流入で12/8以来最大、FBTC +$140.8M・IBIT '
           '+$135.7Mが牽引しました。次のフローは<strong>12/28（月）</strong>の市場再開後に出ます。12/17以降、10~10,000 BTCを持つアドレスは<strong class="nowrap">80,000 '
           'BTC</strong>以上を買い増し、ブラックロックのIBITの売り残は12/15時点で過去最高の<strong class="nowrap">79.4M</strong>株（<strong '
           'class="nowrap">$2.04B</strong>、2週間で+54.9%）です。未決済建玉は約<strong class="nowrap">350,000 BTC</strong>。次のマクロ試練は12/31 04:00 '
           'KSTのFOMC議事録（米10年債5.04%、1月利上げ確率約85%が織り込み済み）。',
 'easy_eyebrow': 'Easy Picture Guide',
 'easy_h': '今日のやさしい図解',
 'easy_p': '難しい数字はいったん脇に置いて、<strong>図1枚＋やさしい言葉</strong>で先に見ます。',
 'easy_badge': '図の基準 2026-12-27 07:30 KST',
 'infog': {'kicker': 'やさしいビットコイン用語',
           'title': 'サンタラリー、1日で消えた？ — 今日の3つの数字',
           'sub': '12/26に$48,620まで下げ、再び約$49,150に戻ったビットコイン — 3つのやさしい数字で見ます。',
           'b1_h': '1. 価格：$48,600は守り、天井は$49,500',
           'b1_note': '07:30 KST時点で約$49,150（24時間 −1.3%）。夜に$48,620まで下げて反発しました。',
           'lad_high_e': '↑ 関門（グラスノード $51,000）',
           'lad_high_v': '$51,000',
           'lad_now_e': '● 今（07:30 KST）',
           'lad_now_v': '約$49,150',
           'lad_low_e': '↓ 今日の安値（12/26）',
           'lad_low_v': '$48,600',
           'b1_aria': '関門 $51,000 · 今 約$49,150 · 今日の安値 $48,600',
           'b1_key': 'ポイント：$49,500を奪い返して保てば$50,100・$50,700が見え、$48,600を割れば$48,100・$47,000が開きます。',
           'b2_h': '2. オプションの恐怖：12月初旬より70%減',
           'b2_note': '「暴落保険」のプットは12月初旬、コールより1日平均$55M高かった。その差が70%縮みました。',
           'm_have': '恐怖 70%減',
           'm_gap': '残り 30%',
           'm_have_w': '70%',
           'm_gap_w': '30%',
           'm_aria': 'オプションの恐怖プレミアム70%縮小、残り30%',
           'cap_left': '↑ 1週間オプションのスキュー −50.6%',
           'cap_right': '↓ 3か月・6か月はまだ12月初旬より高い',
           'b3_h': '3. サイクル：半減期から980日目、まだ半減期価格より下',
           'b3_note': '2024年4月の半減期は約$64,000 → 今は$49,369（−23%）。前の2サイクルの同時点は6.2倍・2.5倍でした。',
           'd_plus_e': '12/24 ETF 1日（FBTC +$140.8M · IBIT +$135.7M）',
           'd_plus_v': '+$281.7M',
           'd_minus_e': 'vs 半減期当日の価格（$64,000 → $49,369）',
           'd_minus_v': '−23%',
           'd_aria': '12/24 ETF 1日 +$281.7M · 半減期当日比 −23%',
           'b4_h': 'では今はどう見ればいい？',
           'c1_t': '上：$49,500 → $50,100 → $50,700',
           'c1_d': '奪い返して保てば上への視界が開けます。グラスノードの「強気の土台」は$51,000超を安定して保つこと。',
           'c2_t': '下：$48,600 → $48,100 → $47,000',
           'c2_d': 'レンジの底。休日は板が薄いので、割れると早く動くことがあります。',
           'c3_t': '次の予定：12/28(月) ETF再開 · 12/31 04:00 KST FOMC議事録',
           'c3_d': '休場明けにETFの資金が戻るか、議事録のトーンが最初の試練です。',
           'foot': 'やさしい解説インフォグラフィック · 投資助言ではありません · 2026-12-27 07:30 KST 基準'},
 'figcap': '図1. サンタラリー点検 — 今 約<strong>$49,150</strong>、関門<strong>$51,000</strong> · 今日の安値<strong>$48,600</strong> · '
           'オプションの恐怖プレミアム<strong>70%</strong>縮小 · 半減期当日比<strong>−23%</strong>。数字は2026-12-27 07:30 KST基準です。',
 'sum_k': '3秒まとめ',
 'sum1_b': 'クリスマス $50,681 → 12/26 $48,620 → 今 約$49,150。',
 'sum1_s': '$49,500を奪い返せば$50,100・$50,700、$48,600を割れば$48,100・$47,000が開きます。',
 'sum2_b': 'オプション市場の「暴落の恐怖」は70%減りました。',
 'sum2_s': '1週間のスキューは−50.6%に落ち着きましたが、3か月・6か月はまだ12月初旬より高いです。',
 'sum3_b': 'ETFは12/24 +$281.7M、次の発表は12/28(月)。',
 'sum3_s': '半減期980日目は半減期価格($64,000)より23%下。恐怖強欲指数は15（極端な恐怖）。',
 'gloss_title': '難しい用語を一行でやさしく',
 'gloss': [('短期保有者（STH）', '最近買った人。損が出ると早く売る傾向があります'),
           ('コール / プット', 'コール＝「上がる」に賭けるもの · プット＝「下がる」に賭けるもの'),
           ('オプションプレミアム', 'オプション契約を買う値段。プットがコールより高いほど暴落への恐怖が大きい意味'),
           ('スキュー（25デルタ）', '下がる場合の保険が、上がる賭けよりどれだけ高いか。下がると恐怖が薄れている意味'),
           ('半減期', '約4年ごとにマイニング報酬が半分になる日。2024年4月はビットコインが約$64,000でした'),
           ('現物ETF', '証券口座で買えるビットコイン商品。純流入＝お金が入る、純流出＝お金が出る'),
           ('恐怖強欲指数（15）', '0〜100の市場の感情温度計。15は「極端な恐怖」で、とても怖がっている状態'),
           ('未決済建玉', 'まだ終わっていない先物・オプション契約の合計。多いほど価格が大きく振れやすいです')],
 'views_h': '人物・機関の見方 5',
 'views_p': '2026-12-26~27 X公開投稿の要旨 — 各カードの<strong>Xの原文を見る</strong>から直接確認してください。',
 'views_badge': 'n=5 サンプル',
 'plain': 'やさしく言うと',
 'src': 'Xの原文を見る ↗',
 'views': [{'cls': 'opt',
            'tag': '楽観 · オンチェーン',
            'date': '2026-12-26',
            'handle': '@gaah_im',
            'role': '',
            'summary': '短期保有者の「損失売り」が49日連続で続いたあと止まりました。11/5〜12/23は毎日1未満だった指標が、12/24に1.001、12/25に1.004（ビットコイン$49,865）へ戻りました。2012年以降これより長い連続記録は2018年5〜6月の55日だけです。2015・2018・2022年の底もすべて20日超の連続損失売りのあとに出ました '
                       '— ただし、その後さらに下げた底もありました。',
            'plain': '損して売る短期の投資家が49日で手を止めました。過去の大きな底も同じ形でしたが、必ず底というわけではありません。'},
           {'cls': 'opt',
            'tag': '楽観 · 条件付き',
            'date': '2026-12-26',
            'handle': '@glassnode',
            'role': '',
            'summary': '2週間どんどん狭くなっていたレンジを上に抜け、クリスマスにその上を保ちました。今はレンジの上端で取引しています。グラスノードは「$51K以上を安定的に保てば、市場は再び強気の土台に戻る」と見ています。',
            'plain': '狭くなるレンジを上に抜けてクリスマスを耐えました。$51,000を安定して上回れば「強気の土台」だと言います。'},
           {'cls': 'neu',
            'tag': '中立 · 様子見',
            'date': '2026-12-26',
            'handle': '@JoeBitcoin_',
            'role': '',
            'summary': '12/26 21:20 '
                       'KST時点でビットコインは約$49,187（24時間−2.1%）。夜に$50,100で売りにぶつかり、$49,500のピボットを失って$48,620まで下げたあと、$49,000台前半に戻りました。12/21の安値$44,425からの安値切り上げ回復は続いていますが、短期は$48,600〜$49,500の狭いレンジに閉じ込められています。テクニカルスコア5/10・中立（レンジ）、恐怖強欲指数15。$49,500を奪い返せば$50,100・$50,700、$48,600を割れば$48,100・$47,000に注目です。',
            'plain': '今は$48,600（底）と$49,500（天井）の間で方向を探しているところ。$49,500を越えれば上、$48,600を割れば下を見ます。'},
           {'cls': 'neu',
            'tag': '中立 · オプション',
            'date': '2026-12-27',
            'handle': '@RatesAndCrypto',
            'role': '',
            'summary': '短期の「暴落保険」を慌てて買う動きが落ち着いてきました。12月初旬はプットのプレミアムがコールを1日平均$55M上回る（2年ぶりの高水準）状態でしたが、その差は70%縮みました。12/16〜24の間、25デルタのスキューは1週間物で50.6%、1か月物で34.1%下がり、ビットコイン約$49,400でも12月初旬を下回りました。ただ3か月・6か月物のスキューはまだ12月初旬より高いです '
                       '— 数週間は一息、数四半期はまだ警戒です。',
            'plain': '短期の「暴落保険」の値段は70%安くなりました。ただ数か月先の保険はまだ高いです。'},
           {'cls': 'def',
            'tag': '防御 · サイクル歴史',
            'date': '2026-12-27',
            'handle': '@RatesAndCrypto',
            'role': '',
            'summary': '2024年4月の半減期から980日目、ビットコインは半減期当日の価格を下回って取引されています。当時は約$64,000、今は$49,369で約23%低いです。過去2サイクルの同じ時点は半減期価格の6.2倍（2016年）、2.5倍（2020年）で、どちらも弱気相場の底の近くでした。「底でさえ半減期価格の何倍か」だったわけです。',
            'plain': '前のサイクルなら半減期価格の2.5〜6倍の位置が、今は逆に半減期価格より23%下です。'}],
 'cross_h': '短期の見方はノイズ、判断は長期指標と一緒に',
 'cross_lead': '今日のXの見方は<strong>楽観40% · 中立40% · 防御20%</strong>で、楽観と中立が並んでいます。BT Cycleの長期指標3種で今の位置をクロスチェックしてください。',
 'cross_cards': [('/ja/bottom.html', '底値予測', '底値類似度スコア', '長期指標で見る底値への近さ →'),
                 ('/ja/peak.html', '天井予測', '過熱スコア', '長期指標で見る過熱度合い →'),
                 ('/ja/halving.html', '半減期', '半減期ポジション', '4年サイクルでの今の位置 →')],
 'operator_note': '<strong>運営者メモ</strong> — 短期のノイズはうるさいものの、実際の売買判断は長期指標（底値・過熱）と一緒にクロスチェックしてください。',
 'faq_h': 'よくある質問',
 'faq': [('市場パルスの楽観・中立・防御の割合はどう計算していますか？',
          '2026-12-26~27にX（Twitter）で公開された市場の方向に関する投稿5件をサンプルとし、楽観2件（40%）、中立・様子見2件（40%）、慎重・防御1件（20%）に分類しました。サンプルが5件（n=5）しかなく統計的な代表性はありませんが、市場の雰囲気を読む参考指標です。'),
         ('今日ビットコインはなぜ上がった・下がったのですか？',
          '支えは、12/26の夜に買いが$48,620を守ったこと、短期保有者の損失売りが49日で止まったこと（12/24 1.001、12/25 '
          '1.004）、暴落保険のオプションプレミアムが12月初旬比70%縮小したことです。一方、クリスマス高値$50,681のあと$50,100の売りに跳ね返されて$49,500のピボットを失い、07:30 '
          'KST時点で約$49,150（24時間−1.3%）と$50,000を下回っています。恐怖強欲指数は15（極端な恐怖）のまま44日連続、半減期980日目の価格は半減期当日の$64,000より23%低いです。'),
         ('市場パルスだけを見て売買を判断してもいいですか？',
          'いいえ。市場パルスは短期の見方とニュース材料を整理した参考資料です。実際の判断はBT Cycleの長期指標 — 底値類似度（bottom.html）、過熱スコア（peak.html）、半減期の位置（halving.html）— '
          'と一緒にクロスチェックしてください。このページは投資助言ではありません。'),
         ('引用した数字や発言の原文はどこで確認できますか？',
          '各見方カードの「Xの原文を見る」ボタンから該当のX投稿に直接移動できます。数字は2026-12-27 07:30 KST時点で公開投稿に表示された値で、その後価格や需給指標は変わる場合があります。')],
 'faq3_html': 'いいえ。市場パルスは短期の見方とニュース材料をまとめた参考資料です。実際の判断はBT Cycleの長期指標である<a href="/ja/bottom.html">底値類似度</a>、<a '
              'href="/ja/peak.html">過熱スコア</a>、<a href="/ja/halving.html">半減期ポジション</a>と一緒にクロスチェックしてください。このページは投資助言ではありません。',
 'disc_title': '投資上の注意 · 出典表示',
 'disc': 'このページは2026-12-26~27にX（Twitter）で公開された5件の投稿を要約した情報提供資料であり、投資助言・売買の推奨ではありません。サンプルn=5には統計的な代表性がありません。各見方カードの<strong>Xの原文を見る</strong>リンクから原文と文脈を直接確認してください。引用した数値は元の投稿に表示された値に基づくもので、その後変わる場合があります。暗号資産は元本の全額を失う可能性がある高リスク資産です。<a '
         'href="/ja/about.html#disclaimer">免責事項全文</a>',
 'foot_brand': 'ビットコインのサイクルを数字で読むための無料ツールとガイド。買いシグナルではなく、ご自身で判断するための計算機です。',
 'foot_tools_h': 'ツール',
 'foot_tools': [('/ja/', 'サイクルダッシュボード'),
                ('/ja/pulse.html', '今日の市場パルス'),
                ('/ja/bottom.html', '底値ダッシュボード'),
                ('/ja/peak.html', '天井予測'),
                ('/ja/cashflow.html', 'キャッシュフロー計算機（FIRE）'),
                ('/ja/why-bitcoin.html', 'ビットコイン入門'),
                ('/ja/strategies.html', '戦略比較とバックテスト'),
                ('/ja/wallets.html', 'ウォレット比較'),
                ('/ja/halving.html', '半減期とサイクル'),
                ('/ja/altcoins.html', 'アルトコイン TOP30')],
 'foot_site_h': 'サイト',
 'foot_site': [('/ja/guides/', 'ガイド'), ('/ja/about.html', 'このサイトとデータ出典'), ('/contact.html', 'お問い合わせ')],
 'foot_privacy': ('/ja/privacy.html', 'プライバシーポリシー'),
 'foot_terms': ('/ja/terms.html', '利用規約'),
 'foot_disc': '情報提供のみを目的としており、投資勧誘ではありません。表示価格は遅延したり不正確な場合があります。© <span data-year>2026</span> BT Cycle. 無断転載を禁じます。',
 'foot_bottom_l': '市場パルスの出典：2026-12-26~27 の X 公開投稿 5 件（各カードの原文リンク）· サンプル n=5',
 'foot_links': [('/ja/privacy.html', 'プライバシー'),
                ('/ja/terms.html', '利用規約'),
                ('/ja/about.html', '運営者'),
                ('/ja/about.html#verification', '方法論'),
                ('/ja/about.html#sources', 'データ出典'),
                ('/ja/about.html#disclaimer', '免責事項')]}

T["es"] = {'title': '¿Por qué se movió Bitcoin hoy? Pulso del mercado de un vistazo | BT Cycle',
 'desc': 'Por qué subió o bajó Bitcoin hoy y el sentimiento de los inversores — explicado cada mañana en una imagen y 3 líneas. Optimista '
         '40% · Neutral 40% · Defensivo 20%.',
 'keywords': 'pulso del mercado de Bitcoin, sentimiento de Bitcoin, por qué se movió Bitcoin hoy, miradas en X twitter, temperatura del '
             'mercado, tenedores de corto plazo, entrada neta de ETF spot, índice de miedo y codicia, precio del halving, prima de '
             'opciones put',
 'author': 'Chiyong Kim | Operador de BT Cycle',
 'tw_title': 'Pulso del mercado de Bitcoin: ¿por qué se movió hoy? | BT Cycle',
 'tw_desc': 'Motivos de la subida y bajada de Bitcoin y el sentimiento de los inversores, explicados sin tecnicismos en una imagen y 3 '
            'líneas.',
 'art_headline': '¿Por qué se movió Bitcoin hoy? — pulso del mercado con 5 miradas de X (2026-12-27)',
 'art_desc': 'Una instantánea del sentimiento del mercado: 5 publicaciones públicas en X (Twitter) del 26–27 de diciembre de 2026 '
             'divididas en optimista, neutral y defensivo, con la temperatura del mercado, los motivos del movimiento y los puntos de '
             'flujo.',
 'art_about': 'sentimiento del mercado de Bitcoin',
 'bc2': 'Pulso del mercado',
 'skip': 'Saltar al contenido',
 'menu_open': 'Abrir menú',
 'nav_aria': 'Menú principal',
 'lang_aria': 'Idioma',
 'nav': [('/es/', 'Panel'),
         ('/es/pulse.html', 'Pulso'),
         ('/es/bottom.html', 'Suelo'),
         ('/es/peak.html', 'Techo'),
         ('/es/halving.html', 'Halving'),
         ('/es/wallets.html', 'Billeteras'),
         ('/es/altcoins.html', 'Altcoins'),
         ('/es/cashflow.html', 'Flujo de caja'),
         ('/es/why-bitcoin.html', 'Por qué Bitcoin'),
         ('/es/guides/', 'Guías'),
         ('/es/about.html', 'Acerca de'),
         ('/contact.html', 'Contacto')],
 'eyebrow': 'Pulso del mercado de Bitcoin · 2026-12-27',
 'h1': 'Bitcoin hoy: <span class="hl">¿por qué</span> se movió?',
 'lead': 'Reunimos 5 opiniones públicas de mercado publicadas en X (Twitter) entre el 26 y 27 de diciembre de 2026 y las dividimos en '
         '<strong>optimista, neutral y defensivo</strong>. La muestra es pequeña (n=5), así que tómelo solo como referencia del ambiente. '
         'Los términos que aparecen por primera vez están explicados en una línea en la <a class="pulse-term" href="#easy-picture">guía '
         'con imágenes fáciles</a> de abajo.',
 'stamp1': 'Corte 2026-12-27 07:30 KST',
 'stamp2': 'Publicaciones públicas en X, muestra n=5',
 'stamp3': 'No es asesoramiento de inversión',
 'gauge_k': 'Temperatura del mercado de hoy',
 'gauge_verdict': '<span class="hl">Optimista y neutral 40% cada uno</span> — aún en rango',
 'gauge_n': 'Muestra n=5 · 26–27 dic 2026',
 'gauge_aria': 'Termómetro de opiniones del mercado: optimista 2 publicaciones 40%, neutral 2 publicaciones 40%, defensivo 1 publicación '
               '20% — optimista y neutral empatados en 40%',
 'gauge_read': 'El impulso navideño hasta $50,681 fue rechazado en $50,100 y cayó hasta $48,620 antes de que compradores lo devolvieran a '
               'unos $49,150. Optimista (40%) se apoya en que los tenedores de corto plazo dejaron de vender con pérdida tras 49 días y en '
               'que Glassnode ve una «base alcista» si se sostiene sobre $51,000; Neutral (40%) apunta al rango $48,600~$49,500 y a una '
               'prima de opciones de protección contra caídas 70% menor; Defensivo (20%) señala una advertencia de ciclo: 980 días después '
               'del halving, el precio está por debajo de los $64,000 del día del halving.',
 'l_opt': 'Optimista',
 'l_neu': 'Neutral',
 'l_def': 'Defensivo',
 'l_opt_n': '2 publicaciones',
 'l_neu_n': '2 publicaciones',
 'l_def_n': '1 publicación',
 'why_h': 'Por qué subió y bajó hoy',
 'why_p': 'Lo que lo subió · lo que lo devolvió · el flujo — en tres tarjetas.',
 'up_badge': '↑ Por qué subió',
 'up_k': 'Mínimo defendido por compradores',
 'up_num': '$48,620',
 'up_p': 'Tras ser rechazado en <strong>$50,100</strong> la noche del 26/12, Bitcoin cayó hasta <strong class="nowrap">$48,620</strong>, '
         'donde entraron compradores y lo llevaron de vuelta a los $49,000 bajos. La recuperación de mínimos más altos desde el 21/12 '
         '(<strong class="nowrap">$44,425</strong>) sigue intacta, y los tenedores de corto plazo dejaron de vender con pérdida tras 49 '
         'días seguidos (1.001 el 24/12, 1.004 el 25/12). En opciones, la brecha de prima por protección de corto plazo contra caídas se '
         '<strong>estrechó 70%</strong> desde principios de diciembre.',
 'down_badge': '↓ Por qué se devolvió',
 'down_k': 'Rechazado en el muro de venta',
 'down_num': '$50,100',
 'down_p': 'Tras el máximo navideño de <strong class="nowrap">$50,681</strong>, el 26/12 Bitcoin encontró oferta cerca de <strong '
           'class="nowrap">$50,100</strong>, cedió el pivote de $49,500 y bajó hasta <strong class="nowrap">$48,620</strong> con poca '
           'liquidez festiva. A las 07:30 KST del 27/12 cotiza cerca de <strong class="nowrap">$49,150</strong> (<strong '
           'class="nowrap">−1.3%</strong> en 24h), todavía bajo $50,000. Miedo y Codicia lleva 44 días seguidos en <strong>15 (miedo '
           'extremo)</strong>, y en el día 980 tras el halving de abril de 2024 el precio está <strong class="nowrap">23%</strong> por '
           'debajo de los <strong class="nowrap">$64,000</strong> de ese día.',
 'flow_badge': '⇄ Punto de flujo',
 'flow_k': 'ETF 24/12 +$281.7M · próxima cifra 28/12 (lun.)',
 'flow_num': '+$281.7M',
 'flow_p': 'La última cifra de ETF spot de EE. UU. (<strong>24/12</strong>; mercados cerrados el 25–26/12) fue <strong '
           'class="nowrap">+$281.7M</strong> netos — la mayor desde el 8/12 — liderada por FBTC +$140.8M e IBIT +$135.7M; los próximos '
           'flujos llegan cuando los mercados reabran el <strong>lunes 28/12</strong>. Las direcciones con 10–10,000 BTC han acumulado más '
           'de <strong class="nowrap">80,000 BTC</strong> desde el 17/12, mientras las posiciones cortas en el IBIT de BlackRock marcaron '
           'un récord de <strong class="nowrap">79.4M</strong> acciones (<strong class="nowrap">$2.04B</strong>, +54.9% en dos semanas) al '
           'cierre del 15/12. El interés abierto ronda los <strong class="nowrap">350,000 BTC</strong>. Próxima prueba macro: actas del '
           'FOMC el 31/12 a las 04:00 KST (bono a 10 años 5.04%, ~85% de probabilidad de subida en enero descontada).',
 'easy_eyebrow': 'Easy Picture Guide',
 'easy_h': 'La guía fácil en imágenes de hoy',
 'easy_p': 'Deje los números difíciles por un momento y mire primero <strong>una imagen + palabras sencillas</strong>.',
 'easy_badge': 'Imagen con corte 2026-12-27 07:30 KST',
 'infog': {'kicker': 'Bitcoin en palabras simples',
           'title': '¿El rally de Santaclós duró un día? — 3 números para hoy',
           'sub': 'Bitcoin cayó a $48,620 el 26/12 y volvió a unos $49,150 — tres números simples muestran dónde está.',
           'b1_h': '1. Precio: $48,600 aguantó, el techo es $49,500',
           'b1_note': 'A las 07:30 KST ronda $49,150 (−1.3% en 24h) después de caer a $48,620 de noche y rebotar.',
           'lad_high_e': '↑ Puerta (Glassnode $51,000)',
           'lad_high_v': '$51,000',
           'lad_now_e': '● Ahora (07:30 KST)',
           'lad_now_v': 'unos $49,150',
           'lad_low_e': '↓ Suelo de hoy (26/12)',
           'lad_low_v': '$48,600',
           'b1_aria': 'Puerta $51,000 · ahora unos $49,150 · suelo de hoy $48,600',
           'b1_key': 'Clave: recupere y sostenga $49,500 y vuelven $50,100 · $50,700; pierda $48,600 y se abren $48,100 · $47,000.',
           'b2_h': '2. Miedo en opciones: 70% menos que a principios de diciembre',
           'b2_note': 'Las puts (seguro contra caídas) costaban en promedio $55M al día más que las calls a principios de diciembre. Esa '
                      'brecha ahora es 70% menor.',
           'm_have': 'Miedo −70%',
           'm_gap': 'Queda 30%',
           'm_have_w': '70%',
           'm_gap_w': '30%',
           'm_aria': 'Prima de miedo en opciones reducida 70%, queda 30%',
           'cap_left': '↑ Skew a 1 semana −50.6%',
           'cap_right': '↓ Skew a 3M·6M aún sobre dic. inicial',
           'b3_h': '3. Ciclo: día 980 tras el halving — aún bajo el precio del halving',
           'b3_note': 'Halving de abril de 2024: unos $64,000 → ahora $49,369 (−23%). En el mismo punto, los dos ciclos previos iban en '
                      '6.2x y 2.5x.',
           'd_plus_e': 'ETF 24/12 un día (FBTC +$140.8M · IBIT +$135.7M)',
           'd_plus_v': '+$281.7M',
           'd_minus_e': 'vs precio del día del halving ($64,000 → $49,369)',
           'd_minus_v': '−23%',
           'd_aria': 'ETF 24/12 un día +$281.7M · 23% bajo el precio del día del halving',
           'b4_h': 'Entonces, ¿cómo se lee ahora?',
           'c1_t': 'Arriba: $49,500 → $50,100 → $50,700',
           'c1_d': 'Recuperarlos y sostenerlos abre la parte alta. La «base alcista» de Glassnode exige sostener sobre $51,000.',
           'c2_t': 'Abajo: $48,600 → $48,100 → $47,000',
           'c2_d': 'El suelo del rango. Los libros de órdenes en fiestas son finos; una ruptura puede moverse rápido.',
           'c3_t': 'Próximo: ETF vuelven el 28/12 (lun.) · actas FOMC 31/12 04:00 KST',
           'c3_d': 'Si el dinero de ETF regresa tras las fiestas y el tono de las actas son las primeras pruebas.',
           'foot': 'Infografía en palabras simples · No es asesoramiento de inversión · Corte 2026-12-27 07:30 KST'},
 'figcap': 'Figura 1. Chequeo del rally de Santaclós — ahora unos <strong>$49,150</strong>, puerta <strong>$51,000</strong> · suelo de hoy '
           '<strong>$48,600</strong> · prima de miedo en opciones <strong>70%</strong> menor · <strong>−23%</strong> bajo el precio del '
           'día del halving. Cifras con corte a 2026-12-27 07:30 KST.',
 'sum_k': 'Resumen en 3 segundos',
 'sum1_b': 'Navidad $50,681 → 26/12 $48,620 → ahora unos $49,150.',
 'sum1_s': 'Si recupera $49,500 vuelven $50,100 · $50,700; si pierde $48,600 se abren $48,100 · $47,000.',
 'sum2_b': 'El «seguro contra caídas» en opciones se abarató 70% desde principios de diciembre.',
 'sum2_s': 'El skew a 1 semana bajó 50.6%, pero el de 3 y 6 meses sigue sobre principios de diciembre.',
 'sum3_b': 'ETF: +$281.7M el 24/12; próxima cifra el 28/12 (lun.).',
 'sum3_s': 'El día 980 tras el halving sigue 23% bajo el precio del halving ($64,000). Miedo y Codicia en 15 (miedo extremo).',
 'gloss_title': 'Términos difíciles, en una línea fácil',
 'gloss': [('Tenedor de corto plazo (STH)', 'Quien compró hace poco. Reacciona rápido y vende cuando está en pérdidas'),
           ('Call / Put', 'Call = apostar a que «sube» · Put = apostar a que «baja»'),
           ('Prima de opción', 'El precio de un contrato de opción. Puts más caras que calls significan más miedo a una caída'),
           ('Skew (25 delta)', 'Cuánto más caro se paga por protegerse de caídas que por apostar a subidas. Si baja, el miedo se calma'),
           ('Halving', 'Cada ~4 años la recompensa de minería se corta a la mitad. En abril de 2024 Bitcoin estaba en unos $64,000'),
           ('ETF spot',
            'Producto de Bitcoin que se compra en una cuenta de valores. Entrada neta = entra dinero, salida neta = sale dinero'),
           ('Miedo y Codicia (15)', 'Termómetro de ánimo de 0 a 100. 15 es «miedo extremo»: un mercado muy asustado'),
           ('Interés abierto',
            'Total de contratos de futuros y opciones aún abiertos. Más cantidad puede significar movimientos más fuertes')],
 'views_h': '5 miradas de personas e instituciones',
 'views_p': 'Resumen de publicaciones públicas en X del 26–27 de diciembre de 2026 — pulse <strong>Ver original en X</strong> en cada '
            'tarjeta para comprobarlo directamente.',
 'views_badge': 'Muestra n=5',
 'plain': 'En palabras simples',
 'src': 'Ver original en X ↗',
 'views': [{'cls': 'opt',
            'tag': 'Optimista · On-chain',
            'date': '2026-12-26',
            'handle': '@gaah_im',
            'role': '',
            'summary': 'Los tenedores de corto plazo acaban de dejar de vender con pérdida tras 49 días seguidos. Del 5/11 al 23/12 el '
                       'indicador estuvo cada día bajo 1; luego marcó 1.001 el 24/12 y 1.004 el 25/12, con BTC en $49,865. Solo una racha '
                       'desde 2012 fue más larga: 55 días en mayo–junio de 2018. Los mínimos de 2015, 2018 y 2022 llegaron todos tras '
                       'rachas de 20+ días — pero también varios mínimos que después se rompieron.',
            'plain': 'Los tenedores de corto plazo dejaron de vender con pérdida tras 49 días. Los grandes suelos del pasado se vieron '
                     'igual, pero no todas esas rachas fueron suelo.'},
           {'cls': 'opt',
            'tag': 'Optimista · Condicional',
            'date': '2026-12-26',
            'handle': '@glassnode',
            'role': '',
            'summary': 'Tras dos semanas de un rango cada vez más estrecho, bitcoin:native (la propia serie de precio de Bitcoin de '
                       'Glassnode) rompió al alza y se mantuvo durante Navidad; ahora cotiza en la parte alta del rango. Glassnode dice '
                       'que un movimiento sostenido sobre $51K devolvería al mercado a una base alcista.',
            'plain': 'Rompieron al alza un rango que se estrechaba y aguantaron la Navidad. Sobre $51,000 de forma sostenida, Glassnode lo '
                     'llama base alcista.'},
           {'cls': 'neu',
            'tag': 'Neutral · Esperando',
            'date': '2026-12-26',
            'handle': '@JoeBitcoin_',
            'role': '',
            'summary': 'Hacia las 21:20 KST del 26/12 Bitcoin rondaba $49,187 (−2.1% en 24h). De noche encontró oferta en $50,100, perdió '
                       'el pivote de $49,500 y bajó a $48,620 antes de rebotar a los $49,000 bajos. La recuperación de mínimos más altos '
                       'desde el mínimo del 21/12 ($44,425) sigue intacta, pero el impulso de corto plazo está atrapado en un rango '
                       'estrecho de $48,600–$49,500. Puntuación técnica 5/10, neutral (rango); Miedo y Codicia 15. Recuperar $49,500 '
                       'devuelve $50,100 y $50,700; perder $48,600 abre $48,100 y $47,000.',
            'plain': 'Ahora está entre $48,600 (suelo) y $49,500 (techo), buscando dirección. Sobre $49,500 mira arriba; bajo $48,600, '
                     'abajo.'},
           {'cls': 'neu',
            'tag': 'Neutral · Opciones',
            'date': '2026-12-27',
            'handle': '@RatesAndCrypto',
            'role': '',
            'summary': 'Los operadores por fin aflojan la compra de pánico de protección de corto plazo contra caídas. A principios de '
                       'diciembre las primas de las puts superaban a las de las calls en $55M diarios en promedio, cerca de un máximo de '
                       'dos años; esa brecha se ha estrechado 70%. Entre el 16 y el 24/12 el skew de 25 delta cayó 50.6% en opciones a una '
                       'semana y 34.1% en contratos a un mes, de vuelta por debajo de principios de diciembre con BTC cerca de $49,400. '
                       'Pero el skew a 3 y 6 meses sigue sobre el inicio del mes: tranquilidad para las próximas semanas, no para los '
                       'próximos trimestres.',
            'plain': 'El «seguro contra caídas» de corto plazo se abarató 70%. Pero el seguro a varios meses sigue caro.'},
           {'cls': 'def',
            'tag': 'Defensivo · Historia del ciclo',
            'date': '2026-12-27',
            'handle': '@RatesAndCrypto',
            'role': '',
            'summary': '980 días después del halving de abril de 2024, Bitcoin cotiza por debajo de su precio del día del halving: unos '
                       '$64,000 entonces, $49,369 hoy — alrededor de 23% más bajo. En el mismo punto de los dos ciclos anteriores el '
                       'precio era 6.2x el del halving (2016) y 2.5x (2020), y ambas fechas quedaron cerca del suelo del mercado bajista. '
                       'Incluso los suelos estaban muy por encima del halving.',
            'plain': 'En ciclos anteriores el mismo punto iba en 2.5~6x del precio del halving. Esta vez está 23% por debajo.'}],
 'cross_h': 'La mirada de corto plazo es ruido; juzgue con los indicadores de largo plazo',
 'cross_lead': 'Las miradas de X de hoy son <strong>optimista 40% · neutral 40% · defensivo 20%</strong> — optimista y neutral empatan. '
               'Compruebe dónde estamos con los tres indicadores de largo plazo de BT Cycle.',
 'cross_cards': [('/es/bottom.html',
                  'Suelo',
                  'Puntuación de similitud con el suelo',
                  'Cercanía al suelo según indicadores de largo plazo →'),
                 ('/es/peak.html', 'Techo', 'Puntuación de sobrecalentamiento', 'Grado de sobrecalentamiento a largo plazo →'),
                 ('/es/halving.html', 'Halving', 'Posición del halving', 'Dónde estamos en el ciclo de 4 años →')],
 'operator_note': '<strong>Nota del operador</strong> — El ruido de corto plazo es fuerte, pero cruce las decisiones reales con los '
                  'indicadores de largo plazo (suelo · sobrecalentamiento).',
 'faq_h': 'Preguntas frecuentes',
 'faq': [('¿Cómo se calculan los porcentajes optimista, neutral y defensivo del pulso del mercado?',
          'Tomamos como muestra 5 publicaciones públicas sobre la dirección del mercado en X (Twitter) del 26–27 de diciembre de 2026 y '
          'las clasificamos en optimista 2 (40%), neutral/en espera 2 (40%), cauteloso/defensivo 1 (20%). Con solo 5 publicaciones (n=5) '
          'no hay representatividad estadística; es un indicador de referencia para leer el ambiente del mercado.'),
         ('¿Por qué subió o bajó Bitcoin hoy?',
          'El apoyo fue que compradores defendieron $48,620 la noche del 26/12, que los tenedores de corto plazo dejaron de vender con '
          'pérdida tras 49 días (1.001 el 24/12, 1.004 el 25/12) y que la prima de opciones de protección contra caídas se estrechó 70% '
          'desde principios de diciembre. En contra, tras el máximo navideño de $50,681 la oferta en $50,100 lo devolvió bajo el pivote de '
          '$49,500 y a las 07:30 KST cotiza cerca de $49,150 (−1.3% en 24h), aún bajo $50,000. Miedo y Codicia lleva 44 días en 15 (miedo '
          'extremo), y en el día 980 tras el halving el precio está 23% bajo los $64,000 del día del halving.'),
         ('¿Puedo decidir comprar o vender solo con el pulso del mercado?',
          'No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y noticias. Compruebe su decisión real '
          'junto con los indicadores de largo plazo de BT Cycle — similitud de suelo (bottom.html), puntuación de sobrecalentamiento '
          '(peak.html) y posición del halving (halving.html). Esta página no es asesoramiento de inversión.'),
         ('¿Dónde puedo comprobar la fuente original de las cifras y declaraciones?',
          'En el botón «Ver original en X» de cada tarjeta llega directamente a esa publicación de X. Las cifras son los valores mostrados '
          'en publicaciones públicas con corte a 2026-12-27 07:30 KST; los precios y los indicadores de flujo pueden cambiar después.')],
 'faq3_html': 'No. El pulso del mercado es material de referencia que ordena miradas de corto plazo y catalizadores de noticias. Compruebe '
              'su decisión real junto con los indicadores de largo plazo de BT Cycle — <a href="/es/bottom.html">similitud con el '
              'suelo</a>, <a href="/es/peak.html">puntuación de sobrecalentamiento</a>, <a href="/es/halving.html">posición del '
              'halving</a> — y esta página no es asesoramiento de inversión.',
 'disc_title': 'Aviso al inversor · Fuentes',
 'disc': 'Esta página es material informativo que resume 5 publicaciones públicas en X (Twitter) del 26–27 de diciembre de 2026 y no es '
         'asesoramiento de inversión ni recomendación de compra o venta. Una muestra n=5 no tiene representatividad estadística. En el '
         'enlace <strong>Ver original en X</strong> de cada tarjeta puede comprobar el texto y el contexto originales. Las cifras citadas '
         'se basan en los valores mostrados en las publicaciones originales y pueden cambiar después. Los criptoactivos son activos de '
         'alto riesgo en los que puede perder todo el capital. <a href="/es/about.html#disclaimer">Aviso legal completo</a>',
 'foot_brand': 'Herramientas y guías gratuitas para leer el ciclo de Bitcoin en cifras. No es una señal de compra: es una calculadora para '
               'que decidas tú.',
 'foot_tools_h': 'Herramientas',
 'foot_tools': [('/es/', 'Panel del ciclo'),
                ('/es/pulse.html', 'Pulso del mercado de hoy'),
                ('/es/bottom.html', 'Panel de suelo'),
                ('/es/peak.html', 'Predictor de techo'),
                ('/es/cashflow.html', 'Calculadora de flujo de caja (FIRE)'),
                ('/es/why-bitcoin.html', 'Por qué Bitcoin'),
                ('/es/strategies.html', 'Estrategias y backtest'),
                ('/es/wallets.html', 'Comparación de billeteras'),
                ('/es/halving.html', 'Halving y ciclo'),
                ('/es/altcoins.html', 'Top 30 altcoins')],
 'foot_site_h': 'Sitio',
 'foot_site': [('/es/guides/', 'Guías'), ('/es/about.html', 'Acerca de y fuentes de datos'), ('/contact.html', 'Contacto')],
 'foot_privacy': ('/es/privacy.html', 'Política de privacidad'),
 'foot_terms': ('/es/terms.html', 'Términos de uso'),
 'foot_disc': 'Solo información; no es asesoramiento de inversión. Los precios pueden ir con retraso o ser inexactos. © <span '
              'data-year>2026</span> BT Cycle. Todos los derechos reservados.',
 'foot_bottom_l': 'Fuentes del pulso del mercado: 5 publicaciones públicas en X del 26–27 de diciembre de 2026 (enlace original en cada '
                  'tarjeta) · muestra n=5',
 'foot_links': [('/es/privacy.html', 'Privacidad'),
                ('/es/terms.html', 'Términos'),
                ('/es/about.html', 'Operador'),
                ('/es/about.html#verification', 'Metodología'),
                ('/es/about.html#sources', 'Fuentes de datos'),
                ('/es/about.html#disclaimer', 'Aviso legal')]}

T["zh"] = {'title': '比特币今天为什么涨跌？一眼看懂市场情绪 | BT Cycle',
 'desc': '用一张图和 3 句话轻松讲清今天比特币涨跌的原因与投资者情绪，每天早晨的观点简报。乐观 40% · 中性 40% · 防御 20%。',
 'keywords': '比特币市场脉搏, 比特币情绪, 比特币今天为什么, X 推特观点, 比特币市场温度, 短期持有者, 现货 ETF 净流入, 恐惧贪婪指数, 减半价格, 看跌期权溢价',
 'author': 'Chiyong Kim | BT Cycle 运营者',
 'tw_title': '比特币市场脉搏：今天为什么动了？ | BT Cycle',
 'tw_desc': '比特币涨跌原因与投资者情绪，不用难词，用一张图和 3 句话轻松看懂的每日简报。',
 'art_headline': '今天的比特币为什么动了 — 从 X 的 5 条观点看市场脉搏（2026-12-27）',
 'art_desc': '把 2026-12-26~27 X（推特）公开的 5 条帖子分为乐观、中性、防御，整理今日市场温度、涨跌原因与资金流要点的市场情绪快照。',
 'art_about': '比特币市场情绪',
 'bc2': '市场脉搏',
 'skip': '跳至内容',
 'menu_open': '打开菜单',
 'nav_aria': '主菜单',
 'lang_aria': '语言',
 'nav': [('/zh/', '仪表盘'),
         ('/zh/pulse.html', '市场脉搏'),
         ('/zh/bottom.html', '底部'),
         ('/zh/peak.html', '顶部'),
         ('/zh/halving.html', '减半'),
         ('/zh/wallets.html', '钱包'),
         ('/zh/altcoins.html', '山寨币'),
         ('/zh/cashflow.html', '现金流'),
         ('/zh/why-bitcoin.html', '为什么选择比特币'),
         ('/zh/guides/', '指南'),
         ('/zh/about.html', '关于'),
         ('/contact.html', '联系我们')],
 'eyebrow': '比特币市场脉搏 · 2026-12-27',
 'h1': '今天的比特币，<span class="hl">为什么</span>动了？',
 'lead': '我们收集了 2026-12-26~27 在 X（推特）上公开的 5 条市场观点，分为<strong>乐观、中性、防御</strong>。样本很小（n=5），请只作为了解市场氛围的参考。第一次见到的术语，下面<a class="pulse-term" '
         'href="#easy-picture">轻松图解</a>里都用一句话解释了。',
 'stamp1': '基准 2026-12-27 07:30 KST',
 'stamp2': 'X 公开帖样本 n=5',
 'stamp3': '不是投资建议',
 'gauge_k': '今日市场温度',
 'gauge_verdict': '<span class="hl">乐观与中性各占 40%</span> — 仍在区间内',
 'gauge_n': '样本 n=5 · 2026-12-26~27',
 'gauge_aria': '市场观点温度计：乐观 2 条 40%，中性 2 条 40%，防御 1 条 20%，乐观与中性各占 40%',
 'gauge_read': '圣诞冲到 $50,681 后在 $50,100 被挡回，一度跌到 $48,620，随后买盘把它拉回约 $49,150。乐观（40%）依据短期持有者 49 天后停止亏损卖出，以及 Glassnode「持续站稳 $51,000 '
               '上方就能重回看涨基础」的判断；中性（40%）看 $48,600~$49,500 区间和「暴跌保险」期权溢价缩小 70%；防御（20%）指出周期警告——减半后第 980 天，价格仍低于减半当天的 $64,000。',
 'l_opt': '乐观',
 'l_neu': '中性',
 'l_def': '防御',
 'l_opt_n': '2 条',
 'l_neu_n': '2 条',
 'l_def_n': '1 条',
 'why_h': '今天为什么涨跌',
 'why_p': '上涨的理由 · 回落的理由 · 资金流向 — 用 3 张卡片说清。',
 'up_badge': '↑ 上涨的理由',
 'up_k': '买盘守住的低点',
 'up_num': '$48,620',
 'up_p': '12/26 夜里在 <strong>$50,100</strong> 被挡回后，比特币跌到 <strong class="nowrap">$48,620</strong>，买盘入场把它拉回 $49,000 出头。12/21 低点 <strong '
         'class="nowrap">$44,425</strong> 以来「低点抬高」的恢复仍在继续，短期持有者的亏损卖出在连续 49 天后停了下来（12/24 1.001，12/25 1.004）。期权市场里，短期「暴跌保险」的看跌溢价较 12 '
         '月初<strong>缩小 70%</strong>。',
 'down_badge': '↓ 回落的理由',
 'down_k': '被卖墙挡回',
 'down_num': '$50,100',
 'down_p': '圣诞高点 <strong class="nowrap">$50,681</strong> 之后，12/26 在 <strong class="nowrap">$50,100</strong> 附近遇到卖盘，丢掉 $49,500 '
           '枢轴，在稀薄的假期挂单中跌到 <strong class="nowrap">$48,620</strong>。12/27 07:30 KST 现约 <strong class="nowrap">$49,150</strong>（24 小时 '
           '<strong class="nowrap">−1.3%</strong>），仍在 $50,000 下方。恐惧贪婪指数连续 44 天停在 <strong>15（极度恐慌）</strong>，减半（2024 年 4 月）后第 980 天的价格比减半当天的 '
           '<strong class="nowrap">$64,000</strong> 低 <strong class="nowrap">23%</strong>。',
 'flow_badge': '⇄ 资金流要点',
 'flow_k': '12/24 ETF +$281.7M · 下次公布 12/28（周一）',
 'flow_num': '+$281.7M',
 'flow_p': '最新一次美国现货 ETF 数据（<strong>12/24</strong>，美股 12/25~26 休市）净流入 <strong class="nowrap">+$281.7M</strong>，为 12/8 以来最高，FBTC '
           '+$140.8M、IBIT +$135.7M 领涨；下一笔数据要等 <strong>12/28（周一）</strong>市场重开。12/17 以来持有 10~10,000 BTC 的地址累计增持超过 <strong '
           'class="nowrap">80,000 BTC</strong>，而贝莱德 IBIT 的做空头寸在 12/15 结算日达到创纪录的 <strong class="nowrap">79.4M</strong> 股（<strong '
           'class="nowrap">$2.04B</strong>，两周 +54.9%）。未平仓合约约 <strong class="nowrap">350,000 BTC</strong>。下一个宏观考验：12/31 04:00 KST 的 FOMC '
           '会议纪要（美国 10 年期 5.04%，1 月加息概率约 85%）。',
 'easy_eyebrow': 'Easy Picture Guide',
 'easy_h': '今日轻松图解',
 'easy_p': '先把难懂的数字放一放，先用<strong>一张图 + 大白话</strong>来看。',
 'easy_badge': '图表基准 2026-12-27 07:30 KST',
 'infog': {'kicker': '比特币轻松术语',
           'title': '圣诞行情一天就凉了？——今天看的 3 个数字',
           'sub': '12/26 跌到 $48,620 后回到约 $49,150 的比特币——用三个简单的数字看现在的位置。',
           'b1_h': '1. 价格：守住了 $48,600，天花板是 $49,500',
           'b1_note': '07:30 KST 现约 $49,150（24 小时 −1.3%），夜里跌到 $48,620 后反弹。',
           'lad_high_e': '↑ 关口（Glassnode $51,000）',
           'lad_high_v': '$51,000',
           'lad_now_e': '● 现在（07:30 KST）',
           'lad_now_v': '约 $49,150',
           'lad_low_e': '↓ 今日低点（12/26）',
           'lad_low_v': '$48,600',
           'b1_aria': '关口 $51,000 · 现在约 $49,150 · 今日低点 $48,600',
           'b1_key': '重点：夺回并守住 $49,500，$50,100 · $50,700 重新进入视野；跌破 $48,600，则打开 $48,100 · $47,000。',
           'b2_h': '2. 期权恐慌：比 12 月初缩小 70%',
           'b2_note': '12 月初看跌期权（暴跌保险）比看涨期权平均每天贵 $55M。现在这个差距缩小了 70%。',
           'm_have': '恐慌 −70%',
           'm_gap': '还剩 30%',
           'm_have_w': '70%',
           'm_gap_w': '30%',
           'm_aria': '期权恐慌溢价缩小 70%，还剩 30%',
           'cap_left': '↑ 1 周期权偏斜 −50.6%',
           'cap_right': '↓ 3 个月·6 个月仍高于 12 月初',
           'b3_h': '3. 周期：减半后第 980 天，仍在减半价下方',
           'b3_note': '2024 年 4 月减半时约 $64,000 → 现在 $49,369（−23%）。前两个周期的同一时点是 6.2 倍和 2.5 倍。',
           'd_plus_e': '12/24 ETF 一天（FBTC +$140.8M · IBIT +$135.7M）',
           'd_plus_v': '+$281.7M',
           'd_minus_e': 'vs 减半当天价格（$64,000 → $49,369）',
           'd_minus_v': '−23%',
           'd_aria': '12/24 ETF 一天 +$281.7M · 比减半当天低 23%',
           'b4_h': '那现在该怎么看？',
           'c1_t': '上方：$49,500 → $50,100 → $50,700',
           'c1_d': '夺回并守住，上方空间就打开。Glassnode 说的「看涨基础」需要持续站稳 $51,000 上方。',
           'c2_t': '下方：$48,600 → $48,100 → $47,000',
           'c2_d': '区间底部。假期挂单很薄，跌破可能走得很快。',
           'c3_t': '接下来：12/28（周一）ETF 恢复 · 12/31 04:00 KST FOMC 纪要',
           'c3_d': '休假后 ETF 资金能否回流，以及纪要的基调，是第一道考验。',
           'foot': '轻松图解 · 不是投资建议 · 基准 2026-12-27 07:30 KST'},
 'figcap': '图 1. 圣诞行情检查 — 现约 <strong>$49,150</strong>，关口 <strong>$51,000</strong> · 今日低点 <strong>$48,600</strong> · 期权恐慌溢价缩小 '
           '<strong>70%</strong> · 比减半当天低 <strong>−23%</strong>。数字基准为 2026-12-27 07:30 KST。',
 'sum_k': '3 秒总结',
 'sum1_b': '圣诞 $50,681 → 12/26 $48,620 → 现约 $49,150。',
 'sum1_s': '夺回 $49,500 就看到 $50,100 · $50,700；跌破 $48,600 就打开 $48,100 · $47,000。',
 'sum2_b': '期权市场的「暴跌恐慌」缩小了 70%。',
 'sum2_s': '1 周偏斜回落到 −50.6%，但 3 个月和 6 个月仍高于 12 月初。',
 'sum3_b': 'ETF 12/24 +$281.7M，下次公布 12/28（周一）。',
 'sum3_s': '减半后第 980 天仍比减半价（$64,000）低 23%。恐惧贪婪指数 15（极度恐慌）。',
 'gloss_title': '难懂的术语，一句话讲清',
 'gloss': [('短期持有者（STH）', '最近才买的人。一亏钱就会很快卖出'),
           ('看涨 / 看跌（Call / Put）', '看涨 = 押「涨」 · 看跌 = 押「跌」'),
           ('期权溢价（Premium）', '买期权合约的价格。看跌比看涨更贵，说明更怕暴跌'),
           ('偏斜（25-delta Skew）', '市场为「下跌保险」比「上涨押注」多付多少。下降说明恐慌在缓解'),
           ('减半（Halving）', '大约每 4 年挖矿奖励减半。2024 年 4 月比特币约 $64,000'),
           ('现货 ETF', '用证券账户买的比特币产品。净流入 = 钱进来，净流出 = 钱出去'),
           ('恐惧贪婪指数（15）', '0~100 的市场情绪温度计。15 是「极度恐慌」，非常害怕的状态'),
           ('未平仓合约', '还没结束的期货·期权合约总量。越多，价格越容易大幅波动')],
 'views_h': '人物与机构的 5 个观点',
 'views_p': '2026-12-26~27 X 公开帖要点 — 点每张卡片的<strong>查看 X 原文</strong>直接确认。',
 'views_badge': 'n=5 样本',
 'plain': '简单来说',
 'src': '查看 X 原文 ↗',
 'views': [{'cls': 'opt',
            'tag': '乐观 · 链上',
            'date': '2026-12-26',
            'handle': '@gaah_im',
            'role': '',
            'summary': '短期持有者的「亏损卖出」连续 49 天后停了下来。11/5~12/23 每天低于 1 的指标，12/24 回到 1.001，12/25 为 1.004（比特币 $49,865）。2012 年以来只有 2018 年 5~6 月的 '
                       '55 天比它更长。2015、2018、2022 年的低点也都在连续 20 天以上的亏损卖出之后出现 — 不过后来跌破的低点也有不少。',
            'plain': '亏着卖的短期投资者在 49 天后停手了。过去几次大底也是这个形状，但并不是每次都真的见底。'},
           {'cls': 'opt',
            'tag': '乐观 · 有条件',
            'date': '2026-12-26',
            'handle': '@glassnode',
            'role': '',
            'summary': '经过两周越来越窄的交易区间，bitcoin:native（Glassnode 的比特币价格序列）向上突破，并在圣诞节期间守住；目前交易在区间的上沿。Glassnode 表示，若持续站稳 $51K 上方，市场将回到看涨基础。',
            'plain': '突破了越来越窄的区间，还扛过了圣诞节。稳定站上 $51,000 上方，Glassnode 才说是「看涨基础」。'},
           {'cls': 'neu',
            'tag': '中性 · 观望',
            'date': '2026-12-26',
            'handle': '@JoeBitcoin_',
            'role': '',
            'summary': '12/26 21:20 KST 左右，比特币约 $49,187（24 小时 −2.1%）。夜里在 $50,100 遇到卖压，失守 $49,500 枢轴，跌到 $48,620 后反弹回 $49,000 出头。12/21 低点 '
                       '$44,425 以来低点抬高的恢复仍在，但短期被夹在 $48,600~$49,500 的窄区间。技术评分 5/10 中性（区间），恐惧贪婪指数 15。夺回 $49,500 看 $50,100、$50,700；跌破 $48,600 '
                       '看 $48,100、$47,000。',
            'plain': '现在夹在 $48,600（底）和 $49,500（顶）之间找方向。站上 $49,500 往上看，跌破 $48,600 往下看。'},
           {'cls': 'neu',
            'tag': '中性 · 期权',
            'date': '2026-12-27',
            'handle': '@RatesAndCrypto',
            'role': '',
            'summary': '交易者终于不再抢着买短期的「暴跌保护」。12 月初看跌期权溢价日均比看涨期权高 $55M，接近两年高位；这一差距已缩小 70%。12/16~24，25-delta 偏斜在 1 周期权下跌 50.6%，1 个月合约下跌 '
                       '34.1%，在比特币约 $49,400 时已回到 12 月初下方。但 3 个月和 6 个月的偏斜仍高于 12 月初 — 对接下来几周放松，对接下来几个季度还没有。',
            'plain': '短期「暴跌保险」便宜了 70%。但几个月后的保险还贵着。'},
           {'cls': 'def',
            'tag': '防御 · 周期历史',
            'date': '2026-12-27',
            'handle': '@RatesAndCrypto',
            'role': '',
            'summary': '2024 年 4 月减半后第 980 天，比特币仍在减半当天价格下方交易：当时约 $64,000，现在 $49,369，低约 23%。前两个周期的同一时点是减半价的 6.2 倍（2016）和 2.5 '
                       '倍（2020），而那两个时点都接近熊市底部。连当时的底部都在减半价的数倍之上。',
            'plain': '前两个周期同一时点是减半价的 2.5~6 倍，这次反而低了 23%。'}],
 'cross_h': '短期观点是噪音，判断要和长期指标一起看',
 'cross_lead': '今天的 X 观点是<strong>乐观 40% · 中性 40% · 防御 20%</strong>，乐观与中性并排。用 BT Cycle 的 3 个长期指标交叉确认现在的位置。',
 'cross_cards': [('/zh/bottom.html', '底部预测', '底部相似度分数', '长期指标看的底部接近度 →'),
                 ('/zh/peak.html', '顶部预测', '过热分数', '长期指标看的过热程度 →'),
                 ('/zh/halving.html', '减半', '减半位置', '在 4 年周期中的位置 →')],
 'operator_note': '<strong>运营者笔记</strong> — 短期噪音很吵，但真实的买卖判断请和长期指标（底部·过热）一起交叉确认。',
 'faq_h': '常见问题',
 'faq': [('市场脉搏的乐观、中性、防御比例是怎么计算的？',
          '以 2026-12-26~27 在 X（推特）上公开的 5 条市场方向相关帖子为样本，分类为乐观 2 条（40%）、中性·观望 2 条（40%）、谨慎·防御 1 条（20%）。样本只有 5 条（n=5），没有统计代表性，只是解读市场氛围的参考指标。'),
         ('今天比特币为什么涨跌？',
          '支撑来自 12/26 夜买盘守住 $48,620、短期持有者连续 49 天亏损卖出后停手（12/24 1.001，12/25 1.004），以及暴跌保险期权溢价较 12 月初缩小 70%。相反，圣诞高点 $50,681 之后，$50,100 '
          '的卖压把价格打回 $49,500 枢轴下方；07:30 KST 现约 $49,150（24 小时 −1.3%），仍在 $50,000 下方。恐惧贪婪指数连续 44 天为 15（极度恐慌），减半后第 980 天的价格比减半当天的 $64,000 低 '
          '23%。'),
         ('只看市场脉搏就能决定买卖吗？',
          '不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——底部相似度（bottom.html）、过热分数（peak.html）、减半位置（halving.html）——一起交叉确认，本页不是投资建议。'),
         ('引用的数字和言论原文在哪里查看？', '点每张观点卡片的「查看 X 原文」按钮可直接跳到对应的 X 帖子。数字是 2026-12-27 07:30 KST 公开帖上显示的值，之后价格与资金流指标可能变化。')],
 'faq3_html': '不能。市场脉搏是整理短期观点和新闻素材的参考资料。实际判断请和 BT Cycle 的长期指标——<a href="/zh/bottom.html">底部相似度</a>、<a href="/zh/peak.html">过热分数</a>、<a '
              'href="/zh/halving.html">减半位置</a>——一起交叉确认，本页不是投资建议。',
 'disc_title': '投资提示 · 来源声明',
 'disc': '本页是汇总 2026-12-26~27 在 X（推特）上公开的 5 条帖子的信息资料，不是投资建议，也不是买卖推荐。样本 n=5 没有统计代表性。请通过各观点卡片的<strong>查看 X '
         '原文</strong>链接直接确认原文和语境。引用的数字以原帖显示的值为主，之后可能变化。加密资产属于可能损失全部本金的高风险资产。<a href="/zh/about.html#disclaimer">完整免责声明</a>',
 'foot_brand': '用于阅读比特币周期数字的免费工具和指南。不是购买信号 - 一个计算器，以便您可以自己决定。',
 'foot_tools_h': '工具',
 'foot_tools': [('/zh/', '周期仪表盘'),
                ('/zh/pulse.html', '今日市场脉搏'),
                ('/zh/bottom.html', '底部仪表盘'),
                ('/zh/peak.html', '峰值预测器'),
                ('/zh/cashflow.html', '现金流计算器（FIRE）'),
                ('/zh/why-bitcoin.html', '为什么选择比特币'),
                ('/zh/strategies.html', '策略与回测'),
                ('/zh/wallets.html', '钱包对比'),
                ('/zh/halving.html', '减半&amp;周期'),
                ('/zh/altcoins.html', '山寨币前 30 名')],
 'foot_site_h': '站点',
 'foot_site': [('/zh/guides/', '指南'), ('/zh/about.html', '关于和数据来源'), ('/contact.html', '联系我们')],
 'foot_privacy': ('/zh/privacy.html', '隐私政策'),
 'foot_terms': ('/zh/terms.html', '使用条款'),
 'foot_disc': '仅供参考；不是投资建议。价格可能会延迟或不准确。 © <span data-year>2026</span> BT Cycle。版权所有。',
 'foot_bottom_l': '市场脉搏来源：2026-12-26~27 X 公开帖 5 条（各卡片原文链接）· 样本 n=5',
 'foot_links': [('/zh/privacy.html', '隐私'),
                ('/zh/terms.html', '使用条款'),
                ('/zh/about.html', '运营者'),
                ('/zh/about.html#verification', '方法论'),
                ('/zh/about.html#sources', '数据来源'),
                ('/zh/about.html#disclaimer', '免责声明')]}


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
                "datePublished": "2026-12-27",
                "dateModified": "2026-12-27",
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
    """순수 HTML/CSS '성탄 랠리 하루 만에 식었나' 인포그래픽 (6개국어 공통 구조, 2026-12-27)."""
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
<meta property="article:published_time" content="2026-12-27T07:30:00+09:00">
<meta property="article:modified_time" content="2026-12-27T07:30:00+09:00">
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
