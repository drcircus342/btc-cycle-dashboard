# -*- coding: utf-8 -*-
"""Halving bis Hoch /de/guides/halving-cycle-timing.html — Deutsch."""

ATTRS = {
    "title": """Bitcoin Halving bis Hoch: wie viele Monate? | BT Cycle""",
    "meta:description": """Vier Halvings mit genauen Daten: 12–18 Monate bis zum Zyklus-Hoch, 363–406 Tage vom Hoch zum Tief, die Signale, die zuerst drehen, und der nächste Zyklus.""",
    "meta:og:title": """Wie viele Monate liegen zwischen Halving und Zyklus-Hoch?""",
    "meta:og:description": """Vier Halvings mit genauen Daten: 12–18 Monate bis zum Zyklus-Hoch, 363–406 Tage vom Hoch zum Tief, die Signale, die zuerst drehen, und der nächste Zyklus.""",
    "meta:twitter:title": """Wie viele Monate liegen zwischen Halving und Zyklus-Hoch?""",
    "meta:twitter:description": """Vier Halvings mit genauen Daten: 12–18 Monate bis zum Zyklus-Hoch, 363–406 Tage vom Hoch zum Tief, die Signale, die zuerst drehen, und der nächste Zyklus.""",
}

LD = {
    "How many months from a Bitcoin halving to the cycle peak?": """Wie viele Monate liegen zwischen Halving und Zyklus-Hoch?""",
    "Four halvings with exact dates: 12–18 months to the cycle peak, 363–406 days from peak to low, the signals that switch on first, and the next cycle.":
        """Vier Halvings mit genauen Daten: 12–18 Monate bis zum Zyklus-Hoch, 363–406 Tage vom Hoch zum Tief, die Signale, die zuerst drehen, und der nächste Zyklus.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """Zyklustheorie""",
    15: """Wie viele Monate liegen zwischen Halving und Zyklus-Hoch?""",
    19: """
            Das Hoch eines Bitcoin-Zyklus kam <strong>12 bis 18 Monate nach jedem Halving</strong>: 12,2 Monate nach dem Halving 2012,
            17,3 nach 2016, 18,0 nach 2020 und 17,6 nach 2024. Dieser Guide prüft diese Daten in Tagen, zeigt, wie die Angebotsmathematik
            auf einen Rundungsfehler geschrumpft ist, listet die Signale, die vor dem Hoch drehen, und rechnet den Kalender des nächsten
            Halvings durch. Am Ende steht, wofür der Kalender taugt und welche Ausnahmen ihn brechen.
          """,
    20: """
            <a class="btn btn-sm" href="/en/halving.html">Den Halving-Countdown öffnen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Überhitzungs-Score →</a>
            <a class="btn btn-sm btn-ghost" href="/en/bottom.html#mdd">MDD-Rechner →</a>
          """,
    21: """1. Vier Halvings, genaue Daten""",
    22: """Halving-Daten, Kurs beim Halving und Monate bis zum Zyklus-Hoch""",
    24: """Blockbelohnung""",
    25: """Kurs beim Halving""",
    26: """Zyklus-Hoch""",
    27: """Zeit bis dahin""",
    28: """Hoch-Multiple""",
    29: """28. Nov. 2012""",
    31: """Etwa 12 $""",
    32: """1.163 $ (4. Dez. 2013)""",
    33: """<strong>12,2 Monate</strong>""",
    34: """Etwa 94×""",
    35: """9. Juli 2016""",
    37: """Etwa 650 $""",
    38: """19.783 $ (17. Dez. 2017)""",
    39: """<strong>17,3 Monate</strong>""",
    40: """Etwa 30×""",
    41: """11. Mai 2020""",
    43: """Etwa 8.600 $""",
    44: """69.000 $ (10. Nov. 2021)""",
    45: """<strong>18,0 Monate</strong>""",
    46: """Etwa 8×""",
    47: """20. Apr. 2024""",
    49: """Etwa 63.800 $""",
    50: """126.080 $ (6. Okt. 2025)""",
    51: """<strong>17,6 Monate</strong>""",
    52: """Etwa 2×""",
    53: """Die Kurse sind ungefähre Schlusswerte am Halving-Tag. Das Hoch-Multiple wird vom Halving-Kurs gemessen, nicht vom vorigen Tief.""",
    54: """
            Der erste Zyklus war mit etwa 12 Monaten kurz; die nächsten drei lagen bei 17–18 Monaten, „12 bis 18 Monate“ ist also das Band,
            das alle vier enthält. In der anderen Richtung brauchte <strong>Hoch bis Tief</strong> 363–406 Tage: 406 Tage vom Hoch 2013 zum
            Tief 2015, 363 von 2017 zu 2018 und 376 von 2021 zu 2022.
          """,
    55: """2. Wie die Monatszahlen geprüft werden""",
    56: """„17,6 Monate“ ist der Abstand zwischen Halving und Hoch geteilt durch 30,4 Tage. Rechnen Sie selbst nach:""",
    57: """Benötigte Monate = (Hochdatum − Halving-Datum) ÷ 30,4""",
    58: """Tage und Monate von jedem Halving bis zu seinem Hoch prüfen""",
    60: """Tage""",
    62: """Angegeben""",
    63: """28. Nov. 2012 → 4. Dez. 2013""",
    64: """12,2 Monate""",
    65: """9. Juli 2016 → 17. Dez. 2017""",
    66: """17,3 Monate""",
    67: """11. Mai 2020 → 10. Nov. 2021""",
    68: """18,0 Monate""",
    69: """20. Apr. 2024 → 6. Okt. 2025""",
    70: """17,6 Monate""",
    71: """Kalendertage. Ein Schaltjahr verschiebt dieselben „18 Monate“ um zwei oder drei Tage.""",
    72: """
            Drei der vier liegen in einem Cluster von 17–18 Monaten. Der Mittelwert ist (371+526+548+534) ÷ 4 = 494,8 Tage, etwa
            16,3 Monate, nach unten gezogen vom kurzen ersten Zyklus; der Median ist (526+534) ÷ 2 = 530 Tage, 17,4 Monate.
            Die <strong>Spanne</strong> beschreibt die Daten besser als der Mittelwert.
          """,
    73: """
            Und die Spanne ist breit: 12 gegen 18 Monate ist ein halbes Jahr. Eine Regel „18 Monate nach dem Halving verkaufen“ hätte das
            Hoch 2012 komplett verpasst und 2013 in einen 30-prozentigen Rückgang hineingekauft. Darum ist der Kalender eine Reihe von
            Grenzen, kein Handelstermin.
          """,
    74: """3. Warum vier Jahre — Mechanik und Arithmetik""",
    75: """
            Bitcoin erzeugt etwa alle zehn Minuten einen Block, und die Belohnung halbiert sich alle 210.000 Blöcke.
            210.000 × 10 Minuten = 2,1 Mio. Minuten = 1.458 Tage, etwa vier Jahre. Weniger neues Angebot heißt weniger Verkaufsdruck,
            ein höherer Break-even-Preis für Miner und eine Erzählung, die Nachfrage anzieht.
          """,
    76: """
            Die Ausgaberechnung: 24 Stunden ÷ 10 Minuten = 144 Blöcke pro Tag; × 365 = 52.560 Blöcke pro Jahr. Bei der aktuellen Belohnung
            von 3,125 BTC sind das <strong>164.250 BTC pro Jahr</strong>; nach dem nächsten Halving bei 1,5625 BTC <strong>82.125 BTC</strong>.
            Bei einem Angebot nahe 19,8 Mio. Coins liegt die jährliche Inflation jetzt bei etwa 0,83 % und nach 2028 bei etwa 0,41 %.
          """,
    77: """Blockbelohnung, Jahresausgabe und Inflation je Ära""",
    78: """Ära""",
    79: """Blockbelohnung""",
    80: """Ausgabe pro Jahr""",
    81: """Jährliche Inflation""",
    84: """Etwa 1,7 %""",
    87: """Etwa 0,83 %""",
    90: """Etwa 0,41 %""",
    91: """Die Blockzeit ist nicht exakt zehn Minuten; schnellere Blöcke geben etwas mehr aus.""",
    92: """
            Die Tabelle zeigt den Einfluss des Halvings, der über vier Zyklen auf ein Achtel fällt: Die Jahresausgabe war 2012 über 20 % des
            Angebots und liegt heute unter 1 %. Seit 2024 argumentieren viele Analysten, dass Liquidität, Zinsen und ETF-Zuflüsse den Preis
            stärker bestimmen als das Halving. Das Hoch-Multiple von 2024–2025 bei etwa 2× gegenüber 8× bis 94× davor passt zu dieser Sicht.
          """,
    93: """Vier Beobachtungen, kein Gesetz""",
    94: """
              Ein Hoch nach jedem Halving ist ein Muster, keine Garantie. Nutzen Sie den Zyklus, um zu entscheiden, <strong>wann Vorsicht
              gilt</strong>, und entscheiden Sie Kaufen und Verkaufen mit Indikatoren und geschriebenen Regeln.
            """,
    95: """4. Die Signale, die vor dem Hoch drehen""",
    96: """
            Der Kalender sagt „ungefähr wann“, nicht „an welchem Tag“. In der Historie zeigte sich die Wende als diese Signale, in etwa
            dieser Reihenfolge.
          """,
    97: """Signale an Zykluswenden und wie man sie prüft""",
    98: """Signal""",
    99: """Überhitzt bei""",
    100: """Charakter""",
    101: """MVRV Z-Score""",
    102: """7 oder mehr (9er 2017, 7er 2021)""",
    103: """On-Chain; kühlt am Hoch zuerst ab""",
    104: """200-Wochen-Multiple""",
    105: """3× oder mehr (15× 2017, 3,8× 2021, 2,31× 2025)""",
    106: """Abstand zum langen Trend""",
    107: """Pi Cycle Top""",
    108: """111-Tage-MA &gt; 350-Tage-MA × 2""",
    109: """Nachlaufend; löst oft zuletzt aus""",
    110: """Fear &amp; Greed""",
    111: """80 oder mehr (extreme Gier)""",
    112: """Stimmung; bleibt wochenlang in einem Band""",
    113: """Perp-Funding""",
    114: """0,05 % oder mehr je 8 Stunden""",
    115: """Hebelhitze, Treibstoff für einen Crash""",
    116: """Trendbruch""",
    117: """Unter dem 50-Wochen-MA, -20 % vom Hoch""",
    118: """Preis; spät, aber sicher""",
    119: """Werte unterscheiden sich je Anbieter. Das <a href="/en/peak.html">Top-Dashboard</a> verbindet sieben Indikatoren zu einem Score.""",
    120: """
            Am Hoch 2021 lösten MVRV, das 200-Wochen-Multiple und das Pi Cycle Top alle aus. Das Hoch 2025 war anders: MVRV lag im
            3er-Bereich, das 200-Wochen-Multiple bei 2,31×, und das Pi Cycle Top löste nie aus. Der Überhitzungs-Score desselben Modells las
            100 % im Jahr 2017, 92 % 2021 und <strong>65 % im Jahr 2025</strong>.
          """,
    121: """
            Dieser Unterschied zählt: <strong>„Verkaufen, wenn die Indikatoren heiß sind“ allein erwischte das Hoch 2025 nicht.</strong>
            Preisregeln taten es — -20 % vom Hoch und ein Bruch der 50-Wochen-Linie. Halten Sie Signale auf beiden Seiten: Indikatoren für die
            Vorwarnung, den Preis für die Bestätigung.
          """,
    122: """5. Wo dieser Zyklus steht""",
    123: """
            Vom Halving am 20. April 2024 bis zum 10. Dezember 2026 sind es <strong>964 Tage (Monat 31,7)</strong>. Das Hoch (126.080 $) kam an
            Tag 534, am 6. Oktober 2025, und das Tief (40.832 $) 425 Tage später, am 5. Dezember 2026. Das liegt über dem Fenster von
            363–406 Tagen, in dem alle drei früheren Tiefs entstanden, und der Drawdown ist -67,6 %.
          """,
    124: """Dauer und Drawdown von Hoch zu Tief je Zyklus""",
    128: """Tage""",
    129: """Drawdown""",
    130: """2025–heute""",
    131: """425 (laufend)""",
    132: """Intraday-Hoch und -Tief; auf Tagesschlussbasis ist der Drawdown 1–2 Punkte kleiner.""",
    133: """
            Alle drei früheren Rückgänge dauerten etwa ein Jahr, mit dem Tief 12–14 Monate nach dem Hoch. Jeder enthielt mehrere Rallys von
            20–30 %, und sie als neuen Trend zu lesen ist der Weg, auf dem das Bargeld früh ausgeht. Eine Rally, die das alte Hoch nicht
            zurückerobert, liest sich am besten als Fortsetzung.
          """,
    134: """
            Dieser Zyklus ist der längste (425 Tage) und der flachste (-67,6 %). Die Veränderung ist nicht, dass beides schrumpfte, sondern
            dass <strong>die Zeit sich streckte, während die Tiefe komprimierte</strong>. Ein größerer Markt mit institutionellen Zuflüssen
            erzeugt plausibel lange Mahlphasen statt Crashes, doch diese Erklärung ist nicht gesichert.
          """,
    135: """6. Das nächste Halving und das nächste Hoch-Fenster""",
    136: """
            Das nächste Halving ist 210.000 Blöcke entfernt. Multiplizieren Sie die verbleibenden Blöcke mit der mittleren Blockzeit. Das
            Halving 2024 war Block 840.000, das nächste ist 1.050.000: 210.000 × 10 Minuten = 2,1 Mio. Minuten = 1.458 Tage ≈ 4,0 Jahre,
            also <strong>Mitte April 2028</strong>, mit einer Kürzung der Belohnung von 3,125 auf 1,5625 BTC.
          """,
    137: """Nächstes Halving und mögliche Hoch-Fenster""",
    139: """Schätzung""",
    140: """Grundlage""",
    141: """Nächstes Halving""",
    142: """Mitte April 2028""",
    143: """210.000 Blöcke × 10 Min. = 1.458 Tage""",
    144: """Hoch-Fenster (12 Monate)""",
    145: """Etwa April 2029""",
    146: """Zyklus 2012: 371 Tage""",
    147: """Hoch-Fenster (18 Monate)""",
    148: """Etwa Oktober 2029""",
    149: """Zyklus 2020: 548 Tage""",
    150: """Tief-Fenster (Hoch + 12–14 Monate)""",
    151: """Erste Hälfte 2030""",
    152: """Frühere Rückgänge: 363–406 Tage""",
    153: """Nur Schätzungen. Sie versprechen weder Preis noch Datum.""",
    154: """
            Mit dem Band von 12–18 Monaten ergibt sich ein Hoch-Fenster von <strong>April bis Oktober 2029</strong>. Das setzt
            Zehn-Minuten-Blöcke voraus: Ein Anstieg der Hashrate zieht das Halving vor, ein Miner-Exodus verzögert es.
          """,
    155: """7. Wie man den Kalender nutzt""",
    156: """<strong>Für Grenzen nutzen</strong> — prüfen Sie Überhitzungsindikatoren ab Monat 12 wöchentlich und reduzieren Sie neue Käufe nach Monat 18.""",
    157: """<strong>Nicht auf ein Hoch zielen</strong> — teilen Sie Verkäufe in drei oder mehr Stufen mit geschriebenen Preisen und Gewichten (<a href="/en/guides/profit-taking-playbook.html">das Handbuch zur gestaffelten Gewinnmitnahme</a>).""",
    158: """<strong>Eine Preisregel behalten</strong> — für Hochs mit schwachen Signalen wie 2025: -20 % vom Hoch und ein Bruch der 50-Wochen-Linie, vorab notiert.""",
    159: """<strong>Das Warten finanzieren</strong> — Hoch bis Tief hat über ein Jahr gedauert. Legen Sie die Bargeldquote vorab fest.""",
    160: """<strong>Steuern einbeziehen</strong> — gestaffelter Verkauf landet in verschiedenen Steuerjahren. Südkoreas Start der Krypto-Steuer wurde verschoben; siehe den <a href="/en/guides/crypto-tax-22-percent-guide.html">22-%-Guide</a>.""",
    161: """8. Wann Vorsicht gilt — Grenzen und Ausnahmen""",
    162: """<strong>Vier Beobachtungen.</strong> Das ist Musterbeobachtung, keine Statistik, und ein Zyklus außerhalb des Bands lässt sich im Nachhinein leicht als Ausnahme etikettieren.""",
    163: """<strong>Das Gewicht des Halvings ist gefallen.</strong> Bei einer Ausgabe unter 1 % des Angebots können ETF- und institutionelle Zuflüsse wichtiger sein.""",
    164: """<strong>Daten verschieben sich mit der Blockgeschwindigkeit.</strong> Änderungen der Hashrate verschieben das Halving um Wochen, und damit jedes mögliche Hoch-Datum.""",
    165: """<strong>Frühere Indikatorwerte sind Näherungen.</strong> MVRV und Puell unterscheiden sich je Anbieter, ebenso Überhitzungsmodelle.""",
    166: """<strong>Dieser Zyklus brach die Regel bereits.</strong> Mit 425 Tagen von Hoch zu Tief ist er der längste der Geschichte; „ein Jahr bis zum Boden“ wörtlich zu nehmen führte Anfang 2026 zu einer falschen Prognose.""",
    167: """9. Häufige Fragen""",
    168: """Genau wie viele Monate von einem Halving zum Hoch?""",
    169: """Eine exakte Zahl gibt es nicht, nur eine Spanne. Die vier Werte waren 12,2, 17,3, 18,0 und 17,6 Monate — Median etwa 17,4, Mittelwert etwa 16,3. Vier Monate Streuung machen ein bestimmtes Datum zu einem schlechten Auslöser.""",
    170: """Wann ist das nächste Bitcoin-Halving?""",
    171: """Etwa Mitte April 2028. Das Halving 2024 war Block 840.000, das nächste ist 1.050.000, also 210.000 Blöcke zu zehn Minuten = 1.458 Tage. Die Blockgeschwindigkeit verschiebt es um einige Wochen.""",
    172: """Bewegt das Halving den Preis noch?""",
    173: """Historisch senkte die geringere Ausgabe den Verkaufsdruck. Heute liegt die Jahresausgabe bei etwa 0,83 % des Angebots und fällt nach 2028 auf 0,41 %. Die meisten Analysten ordnen ETF-Zuflüsse und Zinsen heute höher ein.""",
    174: """Kann ich allein nach dem Zyklus handeln?""",
    175: """Nicht ratsam. Das Hoch 2025 erreichte 65 % im Überhitzungs-Score und das Tief 2026 brauchte rekordhafte 425 Tage. Nutzen Sie den Kalender, um zu entscheiden, wann Sie aufmerksam sind, und Indikatoren samt geschriebenen Regeln, um zu entscheiden, was Sie tun.""",
    176: """10. Was jetzt zu prüfen ist""",
    177: """
            Monat 31,7 des vierten Zyklus, in der zweiten Hälfte, in der Tiefs entstehen. Prüfen Sie ① die Blockhöhe und die Tage bis zum
            nächsten Halving, ② 425 Tage und -67,6 % vom Hoch, ③ wo die aktuelle Phase auf der
            <a href="/en/halving.html">Vier-Jahres-Uhr</a> liegt, und ④ ob der Überhitzungs-Score auf 25 oder darunter gefallen ist.
          """,
    178: """
            <a class="btn btn-sm" href="/en/halving.html">Halving-Countdown und Zyklusuhr →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Backtests der Zyklusstrategien →</a>
            <a class="btn btn-sm btn-ghost" href="/en/bottom.html#cycles">Tabelle früherer Zyklen →</a>
          """,
    179: """Betreibernotiz — was der Backtest zeigt""",
    180: """
              Eine Regel „Boden 12 Monate nach dem Hoch“ löst im Zyklus 2025 am 6. Oktober 2026 aus. Das tatsächliche Tief kam am
              5. Dezember, die Regel brauchte also 60 Tage mehr. Frühere Tiefs kamen 363–406 Tage nach dem Hoch; dieses brauchte 425, und in
              unserem Backtest änderte diese 60-Tage-Lücke die Endrendite um 1–2 Prozentpunkte.
            """,
    182: """
            <strong>Wichtig</strong> — Dieser Artikel ist eine Analyse nur zur Information und keine Anlageberatung. Die Zyklustheorie ist
            eine Hypothese aus vergangener Beobachtung und garantiert die Zukunft nicht. Krypto-Werte können ihren gesamten Wert verlieren;
            jede Entscheidung und ihre Folgen liegen bei Ihnen.
          """,
    184: """
            <a class="related-item" href="/en/guides/bitcoin-mdd-bear-market.html"><span>GUIDE 01</span><strong>Bitcoin-MDD: jeder Bärenmarkt auf einer Basis</strong></a>
            <a class="related-item" href="/en/guides/profit-taking-playbook.html"><span>GUIDE 19</span><strong>Gewinnmitnahme in drei Stufen</strong></a>
            <a class="related-item" href="/en/guides/halving-cycle-etf.html"><span>GUIDE 05</span><strong>Überlebt der Vier-Jahres-Zyklus die ETFs?</strong></a>
            <a class="related-item" href="/en/guides/cycle-return-multiple.html"><span>GUIDE 15</span><strong>Zyklus-Multiples: 567× bis 8×</strong></a>
            <a class="related-item" href="/en/halving.html"><span>TOOL</span><strong>Halving-Countdown und Vier-Jahres-Uhr</strong></a>
          """,
    186: """<a href="#history">1. Vier Halvings</a>""",
    187: """<a href="#verify">2. Die Monate prüfen</a>""",
    188: """<a href="#why">3. Warum vier Jahre</a>""",
    189: """<a href="#signals">4. Signale an der Wende</a>""",
    190: """<a href="#now">5. Dieser Zyklus</a>""",
    191: """<a href="#next">6. Nächstes Halving</a>""",
    192: """<a href="#use">7. Den Kalender nutzen</a>""",
    193: """<a href="#limits">8. Grenzen und Ausnahmen</a>""",
    195: """<a href="#checklist">10. Was jetzt zu prüfen ist</a>""",
    196: """Die Uhr zeigt Tage seit dem Halving, die aktuelle Phase und was jeder frühere Zyklus als Nächstes tat.""",
    197: """<a href="/en/halving.html">Die Zyklusuhr öffnen →</a>""",
}
