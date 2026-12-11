# -*- coding: utf-8 -*-
"""Börsenreserven und LTH /de/guides/exchange-reserve-lth.html — Deutsch."""

ATTRS = {
    "title": """Börsenreserven und Bestand langfristiger Halter | BT Cycle""",
    "meta:description": """Die Reserven fielen seit 2020 von 3,5 auf 2,4 Mio. BTC, viel davon in ETF-Verwahrung. Was der LTH-Bestand zeigt und wo der Angebotsschock bricht.""",
    "meta:og:title": """Börsenreserven und Bestand langfristiger Halter, richtig gelesen""",
    "meta:og:description": """Die Reserven fielen seit 2020 von 3,5 auf 2,4 Mio. BTC, viel davon in ETF-Verwahrung. Was der LTH-Bestand zeigt und wo der Angebotsschock bricht.""",
    "meta:twitter:title": """Börsenreserven und Bestand langfristiger Halter, richtig gelesen""",
    "meta:twitter:description": """Die Reserven fielen seit 2020 von 3,5 auf 2,4 Mio. BTC, viel davon in ETF-Verwahrung. Was der LTH-Bestand zeigt und wo der Angebotsschock bricht.""",
}

LD = {
    "Exchange reserves and long-term holder supply, read properly": """Börsenreserven und Bestand langfristiger Halter, richtig gelesen""",
    "Reserves fell from 3.5M to 2.4M BTC since 2020, much of it into ETF custody. What long-term holder supply shows, and where the supply shock breaks.":
        """Die Reserven fielen seit 2020 von 3,5 auf 2,4 Mio. BTC, viel davon in ETF-Verwahrung. Was der LTH-Bestand zeigt und wo der Angebotsschock bricht.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """On-Chain-Zuflüsse""",
    15: """Börsenreserven und Bestand langfristiger Halter, richtig gelesen""",
    19: """
            „Bitcoin auf Börsen auf Rekordtief; das Angebot trocknet aus“ erscheint in Bären- wie in Bullenmärkten. Die Börsenreserven sind
            seit 2020 tatsächlich gefallen, diesen Rückgang aber nur als <strong>langfristiges privates Halten</strong> zu lesen ist falsch:
            Ein großer Teil wanderte in ETF-Verwahrung. Dieser Guide legt dar, was jeder der beiden Indikatoren tatsächlich sagt.
          """,
    20: """
            <a class="btn btn-sm" href="/en/bottom.html#bottom-score">Die aktuellen On-Chain-Werte ansehen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/spot-etf-flows.html">Den ETF-Zufluss-Guide lesen →</a>
          """,
    21: """1. Definitionen""",
    22: """
            Die <strong>Börsenreserve</strong> ist der Bitcoin-Bestand in Wallets, die Börsen kontrollieren. Das ist sofort verkaufbares
            Angebot — der liquideste Teil. Eine fallende Reserve wird als sinkender unmittelbarer Verkaufsdruck gelesen.
          """,
    23: """
            Der <strong>Bestand langfristiger Halter</strong> ist die Zahl der Coins, die sich über einen festgelegten Zeitraum nicht
            bewegt haben, meist 155 Tage. Coins, die liegen blieben, gelten nicht als kurzfristiger Handel und als unwahrscheinlich
            verkauft. Jüngere Coins gehören zum Bestand kurzfristiger Halter (STH).
          """,
    24: """2. Die tatsächlichen Zahlen""",
    25: """Börsenreserven und LTH-Bestand an wichtigen Daten""",
    26: """Kennzahl""",
    27: """Datum""",
    28: """Wert""",
    30: """Börsenreserve""",
    31: """Etwa 3,5 Mio. BTC""",
    32: """Rund 16 % des Angebots""",
    33: """Börsenreserve""",
    34: """Juli 2024""",
    35: """Etwa 3,1 Mio. BTC""",
    36: """Rückgang setzt sich fort""",
    37: """Börsenreserve""",
    38: """Januar 2025""",
    39: """Etwa 2,7 Mio. BTC""",
    40: """Höhepunkt der ETF-Schöpfungen""",
    41: """Börsenreserve""",
    42: """Oktober 2025""",
    43: """Etwa 2,4 Mio. BTC""",
    44: """Rund 11 % des Angebots""",
    45: """LTH-Bestand""",
    46: """Dezember 2023""",
    47: """Etwa 14,3 Mio. BTC""",
    48: """Allzeithoch""",
    49: """Migration LTH → STH""",
    50: """Dez. 2023 – Jan. 2025""",
    51: """Etwa 1,2 Mio. BTC""",
    52: """Gewinnmitnahme im Bullenmarkt""",
    53: """Adress-Labels und Einheiten-Anpassung unterscheiden sich je Anbieter, was diese Werte um mehrere Hunderttausend BTC verschieben kann.""",
    54: """
            Oberflächlich fielen die Börsenreserven in fünf Jahren um mehr als 30 %, von 16 % des Angebots auf 11 %. Das ist eine echte
            strukturelle Veränderung. Die Frage ist <em>warum</em>.
          """,
    55: """3. Das Loch in der Angebotsschock-Erzählung""",
    56: """Die Coins wurden bewegt; sie verschwanden nicht""",
    57: """
              Nach dem Start der Spot-ETFs im Januar 2024 wählten die meisten US-gelisteten Fonds Coinbase als Verwahrer. Kauft ein ETF
              Bitcoin, geht die Coin in eine <strong>institutionelle Verwahr-Wallet</strong>, nicht in Kundenwallets einer Börse. Rechnet
              ein Datenanbieter diese Wallets aus seiner Börsenzahl heraus, fällt die Reserve, während das für den Markt verfügbare
              Angebot gleich bleibt.
            """,
    58: """
              Tatsächlich haben sich Börsenreserven plus ETF-Bestände seit 2024 kaum von etwa <strong>3 Mio. BTC</strong> bewegt — ungefähr
              das, was Börsen im Januar 2024 hielten. Nichts schrumpfte; der <em>Charakter</em> änderte sich.
            """,
    59: """
            Die Unterscheidung zählt, weil sie den Trade ändert. Ein echter Angebotsschock hieße weniger verkaufbares Angebot und einen
            springenden Kurs. Migration in Verwahrung heißt: Sieht ein ETF Rücknahmen, kommen diese Coins zurück in den Markt — die großen
            ETF-Abflüsse im November 2026 sind das Beispiel. Zurückgegebene Coins verlassen die Verwahrung und werden wieder liquide.
          """,
    60: """4. Wie man den LTH-Bestand liest""",
    61: """
            Der Bestand langfristiger Halter dient der Bestimmung der Zyklus-<strong>position</strong>.
          """,
    62: """<strong>Bestand steigt</strong> — alte Coins bleiben liegen, der Verkaufsdruck ist niedrig. Häufig in der Spätphase eines Abschwungs oder in einem Seitwärtsmarkt.""",
    63: """<strong>Bestand fällt</strong> — langfristige Halter nehmen Gewinn mit. Konzentriert in der Mitte und Spätphase eines Bullenmarkts.""",
    64: """<strong>Das Verhältnis (LTH ÷ STH)</strong> — die relative Größe beider Gruppen. Steigend heißt langfristiges Halten dominiert, fallend kurzfristiger Handel.""",
    65: """
            Nach dem Höchststand von 14,3 Mio. BTC im Dezember 2023 wanderten bis Januar 2025 etwa 1,2 Mio. BTC von langfristigen zu
            kurzfristigen Haltern — eine Verteilung ähnlich groß wie Ende 2017 und Anfang 2021. In beiden Fällen war die Nachfrage danach
            erschöpft und der Kurs lief seitwärts oder abwärts.
          """,
    66: """5. Wie man sie nutzt""",
    67: """① Anteil und Richtung beobachten, nicht die absolute Zahl""",
    68: """
            Das Gesamtangebot wächst, 2,4 Mio. BTC bedeuten 2020 und 2026 also etwas anderes. Schauen Sie auf den Anteil am Angebot und
            die Richtung der letzten drei Monate.
          """,
    69: """② Börsen- und ETF-Bestände zusammenrechnen""",
    70: """
            Wenn Sie lesen, die Börsenreserven seien gefallen, prüfen Sie, wie stark die ETF-Bestände im selben Zeitraum stiegen. Bewegen
            sich beide ähnlich, ist die Liquidität unverändert.
          """,
    71: """③ Auf die LTH-Wende achten""",
    72: """
            Dreht der LTH-Bestand im Abschwung wieder nach oben, liest sich das als ausverkauft. Diese Wende erschien oft Monate vor dem Tief.
          """,
    73: """6. In diesem Zyklus""",
    74: """
            Durch den Rückgang nach dem Hoch vom Oktober 2025 drehte der LTH-Bestand wieder nach oben. Die großen ETF-Abflüsse im November
            2026 kamen zusammen mit der Kapitulation kurzfristiger Halter. Diese Kombination ähnelt Ende 2018 und Ende 2022 — außer dass es
            diesmal einen neuen Kanal gibt, ETFs, der den Punkt, an dem die Abflüsse stoppen, verzögern kann.
          """,
    75: """7. Vorsicht und Grenzen""",
    76: """<strong>Adress-Labels sind Schätzungen.</strong> Börsen-Wallets werden abgeleitet, neue Wallets können übersehen werden.""",
    77: """<strong>Selbstverwahrung ist unsichtbar.</strong> Eine Privatperson, die auf eine Hardware-Wallet zieht, und eine Institution, die in Verwahrung geht, sehen gleich aus.""",
    78: """<strong>Derivate fehlen.</strong> Perpetual-Futures und Optionspositionen erscheinen nicht in On-Chain-Mengen.""",
    79: """<strong>155 Tage sind eine Konvention.</strong> Manche Anbieter nutzen 150 Tage oder sechs Monate.""",
    80: """<strong>Die Indikatoren nennen keine Ursachen.</strong> Ob ein Reserve-Rückgang Ansammeln oder Verlagerung ist, muss gegengeprüft werden.""",
    81: """8. Was jetzt zu prüfen ist""",
    82: """
            Die Reihenfolge: ① fällt die Summe aus Börsen- und ETF-Beständen, ② ist der LTH-Bestand in einen steigenden Trend gedreht,
            ③ stoppen die <a href="/en/guides/spot-etf-flows.html">ETF-Nettoabflüsse</a>, ④ liegt der
            <a href="/en/guides/mvrv-z-score.html">MVRV Z-Score</a> auf Bodenständen. Als aussagekräftiges Signal behandeln Sie es erst,
            wenn mindestens drei der vier in dieselbe Richtung zeigen.
          """,
    83: """
            <strong>Wichtig</strong> — Dieser Artikel ist eine Analyse nur zur Information und keine Empfehlung, einen Vermögenswert zu
            kaufen oder zu verkaufen. On-Chain-Werte hängen von Adress-Labels und Aggregation ab; die Zahlen hier sind Referenzwerte aus
            öffentlichen Quellen. Krypto-Werte können ihren gesamten Wert verlieren; jede Entscheidung liegt bei Ihnen.
          """,
    86: """
            <a class="related-item" href="/en/guides/spot-etf-flows.html"><span>GUIDE 09</span><strong>Wie man Bitcoin-Spot-ETF-Zuflüsse liest</strong></a>
            <a class="related-item" href="/en/guides/mvrv-z-score.html"><span>GUIDE 06</span><strong>MVRV Z-Score: wie er berechnet und wie er gelesen wird</strong></a>
            <a class="related-item" href="/en/guides/puell-multiple.html"><span>GUIDE 03</span><strong>Das Puell Multiple: Miner-Erlöse und die Kapitulationszone</strong></a>
          """,
    88: """<a href="#what">1. Definitionen</a>""",
    89: """<a href="#numbers">2. Die tatsächlichen Zahlen</a>""",
    90: """<a href="#supply-shock">3. Das Loch in der Angebotsschock-Erzählung</a>""",
    91: """<a href="#lth">4. Den LTH-Bestand lesen</a>""",
    92: """<a href="#how-to-use">5. Wie man sie nutzt</a>""",
    93: """<a href="#this-cycle">6. In diesem Zyklus</a>""",
    94: """<a href="#limits">7. Vorsicht und Grenzen</a>""",
    95: """<a href="#checklist">8. Was jetzt zu prüfen ist</a>""",
    96: """Mit der Nachfrage kombinieren: ETF-Zuflüsse, Stablecoin-Angebot und das Angstmaß.""",
    97: """<a href="/en/guides/spot-etf-flows.html">Den ETF-Zufluss-Guide lesen →</a>""",
}
