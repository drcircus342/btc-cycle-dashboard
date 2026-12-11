# -*- coding: utf-8 -*-
"""Spot-ETF-Zuflüsse /de/guides/spot-etf-flows.html — Deutsch."""

ATTRS = {
    "title": """Bitcoin-Spot-ETF-Zuflüsse: Schöpfungen und Rücknahmen | BT Cycle""",
    "meta:description": """Schöpfungen und Rücknahmen erklärt, die Rekorde seit 2024, warum der Preis den ETF-Zuflüssen meist vorausläuft und vier Wege, sie zu lesen.""",
    "meta:og:title": """Bitcoin-Spot-ETF-Zuflüsse richtig lesen""",
    "meta:og:description": """Schöpfungen und Rücknahmen erklärt, die Rekorde seit 2024, warum der Preis den ETF-Zuflüssen meist vorausläuft und vier Wege, sie zu lesen.""",
    "meta:twitter:title": """Bitcoin-Spot-ETF-Zuflüsse richtig lesen""",
    "meta:twitter:description": """Schöpfungen und Rücknahmen erklärt, die Rekorde seit 2024, warum der Preis den ETF-Zuflüssen meist vorausläuft und vier Wege, sie zu lesen.""",
}

LD = {
    "How to read Bitcoin spot ETF flows": """Bitcoin-Spot-ETF-Zuflüsse richtig lesen""",
    "Creations and redemptions explained, the records since 2024, why price often leads ETF flows rather than the reverse, and four ways to read them.":
        """Schöpfungen und Rücknahmen erklärt, die Rekorde seit 2024, warum der Preis den ETF-Zuflüssen meist vorausläuft und vier Wege, sie zu lesen.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """Zuflüsse""",
    15: """Bitcoin-Spot-ETF-Zuflüsse richtig lesen""",
    19: """
            Seit dem Start der US-Spot-Bitcoin-ETFs im Januar 2024 lässt sich die Nachfrage nach Bitcoin an <strong>einer täglich
            veröffentlichten Zahl</strong> prüfen: Das Geld, das in die Fonds geschaffen und aus ihnen zurückgenommen wird, wird jeden
            Handelstag zusammengezählt. Das ist viel direkter als ein On-Chain- oder Stimmungsindikator — aber direkt ist nicht dasselbe wie
            vorhersagend. Dieser Guide behandelt, wie Zuflüsse zum Preis kommen, die tatsächliche Historie und was von beidem zuerst kommt.
          """,
    20: """
            <a class="btn btn-sm" href="/en/altcoins.html">Den Altcoin-Marktüberblick ansehen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/exchange-reserve-lth.html">Den Börsenreserven-Guide lesen →</a>
          """,
    21: """1. Wie die ETF-Zahlen entstehen""",
    22: """
            Ein Spot-ETF ist ein Fonds, der Bitcoin direkt hält. Kauft ein Anleger den ETF, schafft der Emittent über einen autorisierten
            Teilnehmer (AP) neue Anteile und kauft die entsprechenden Bitcoin in die Verwahrung. Das ist eine <strong>Schöpfung</strong>.
            Verkauft ein Anleger, werden Anteile zurückgenommen und die gehaltenen Bitcoin an den Markt gegeben. Das ist eine
            <strong>Rücknahme</strong>.
          """,
    23: """
            Der <strong>Nettozufluss</strong> eines Tages ist Schöpfungen minus Rücknahmen — ungefähr der Wert der Bitcoin, den der ETF-Komplex
            an diesem Tag am Markt <em>gekauft</em> hat. Verwaltungsgebühren und etwas Barausgleich mischen sich hinein, für das große Bild ist
            der Unterschied aber vernachlässigbar.
          """,
    24: """Die Zahl kommt einen Tag später""",
    25: """
              Emittenten berichten nach Handelsschluss, die Zuflüsse werden also meist <strong>am nächsten Handelstag zusammengestellt</strong>,
              und Summen werden manchmal revidiert. Was als „heutiger ETF-Zufluss“ bezeichnet wird, ist im Allgemeinen der Handel von
              gestern. In der Praxis ist dieser eine Tag Verzug entscheidend.
            """,
    26: """2. Die Historie seit 2024""",
    27: """Wichtige Rekorde der US-Spot-Bitcoin-ETFs""",
    29: """Wert""",
    30: """Wann""",
    31: """Kumulierter Nettozufluss""",
    32: """Etwa +49,5 Mrd. $""",
    33: """11. Jan. 2024 – 4. Dez. 2026""",
    34: """Gesamtnettovolumen""",
    35: """Etwa 56 Mrd. $""",
    36: """4. Dezember 2026""",
    37: """Größter Tageszufluss""",
    38: """Etwa +1,4 Mrd. $""",
    39: """7. November 2024""",
    40: """Größter Tagesabfluss""",
    41: """Etwa −1,1 Mrd. $""",
    42: """25. Februar 2025""",
    43: """Größter Monatszufluss""",
    44: """Etwa +6,5 Mrd. $""",
    45: """November 2024""",
    46: """Größter Monatsabfluss""",
    47: """Etwa −6,2 Mrd. $""",
    48: """November 2026""",
    49: """Größter Wochenabfluss""",
    50: """Etwa −1,8 Mrd. $""",
    51: """Woche bis 4. Dezember 2026""",
    52: """Alle zwölf US-gelisteten Spot-ETFs zusammen. Die Summen unterscheiden sich je Anbieter um einige Hundert Millionen Dollar.""",
    53: """Drei strukturelle Merkmale fallen auf.""",
    54: """<strong>Zuflüsse sind nicht einseitig.</strong> Seit dem Start waren etwa 60 % der Handelstage Nettozuflusstage — also waren 40 % Abflusstage. „ETF-Geld kommt immer herein“ ist halb falsch.""",
    55: """<strong>Es ist stark konzentriert.</strong> BlackRocks IBIT hat netto etwa 59,9 Mrd. $ aufgenommen, mehr als alle anderen Fonds zusammen, während aus Grayscales GBTC netto über 28 Mrd. $ abflossen. Die Summe ist die Verrechnung dieser beiden Kräfte.""",
    56: """<strong>Abflüsse kommen kurz und heftig.</strong> Der größte Abflusstag erreicht etwa 80 % des größten Zuflusstags, aber ein Monat wie November 2026 kann 6,2 Mrd. $ verlieren.""",
    57: """3. Führen Zuflüsse den Preis, oder führt der Preis die Zuflüsse?""",
    58: """
            ETF-Zuflüsse sind echtes Kaufen. Die Kausalität ist aber weniger einfach, als sie aussieht. Im November 2026 fiel Bitcoin in
            einem Monat um mehr als 20 %, während 6,2 Mrd. $ aus den ETFs gingen. Beides sind wahrscheinlich <strong>Reaktionen auf
            dieselbe Ursache</strong>: Ändern sich Zinsen oder Risikoneigung, bewegt sich der Preis zuerst, und wer diese Bewegung sieht,
            nimmt zurück. Abflüsse sind oft das Ergebnis eines Rückgangs, nicht seine Ursache.
          """,
    59: """
            Auch die andere Richtung existiert. Rücknahmen zwingen den Emittenten, echte Bitcoin zu verkaufen, was Verkaufsdruck erzeugt;
            ein Tag mit 500 Mio. $ Rücknahmen bei einem Fonds in der Größe von IBIT bewegt das Orderbuch allein. Kurz: <strong>Es läuft in
            beide Richtungen, in einem tiefen Rückgang ist aber Preis → Zuflüsse die stärkere Richtung.</strong>
          """,
    60: """Was Zuflüsse zu einer Bestätigung macht, nicht zu einer Prognose""",
    61: """
              Manche behaupten, ETF-Zuflüsse liefen dem Preis um einige Tage voraus. Es gibt Strecken, wo das stimmt, doch zwei Variablen,
              die auf eine Ursache reagieren, erzeugen Verzögerungen, die zufällig entstehen und verschwinden. Sicherer ist, Zuflüsse zu
              nutzen, um zu <strong>prüfen, ob echtes Geld eine Kursbewegung begleitet hat</strong>, statt als Vorhersage.
            """,
    62: """4. Vier Wege, sie zu nutzen""",
    63: """① Wochensummen lesen, nicht Tageswerte""",
    64: """Tageswerte schwanken mit Revisionen und Abrechnungstagen. Summen von Montag bis Freitag liegen näher am Trend.""",
    65: """② Serien von Wendepunkten trennen""",
    66: """Drei Abflusstage können Rauschen sein, doch der erste Zuflusstag nach zwei Wochen Abflüssen ist ein Hinweis auf eine Wende. Aus einem Zuflusstag keinen Trend machen.""",
    67: """③ Nach Divergenz zum Preis suchen""",
    68: """Steigt der Preis, während ETF-Geld abfließt, kommt das Kaufen nicht von ETFs. Läuft der Preis seitwärts, während große Zuflüsse weiterlaufen, bauen sich Gebote auf.""",
    69: """④ Zuerst IBIT beobachten""",
    70: """Ein Fonds stellt etwa 80 % der Nettozuflüsse, die Richtung der Summe ist also meist die von IBIT. Diese Konzentration ist selbst ein Risiko: Rücknahmen eines Fonds können das Aggregat verzerren.""",
    71: """5. Was diese Zahlen nicht erfassen""",
    72: """<strong>Nur US-gelistete Spot-ETFs.</strong> Futures-ETFs, Fonds aus Kanada, Europa oder Hongkong, Unternehmensbilanzen und direkter Privatkauf fehlen alle.""",
    73: """<strong>OTC-Geschäfte sind unsichtbar.</strong> Ein großer Käufer über den außerbörslichen Handel erscheint nie in den ETF-Zuflüssen.""",
    74: """<strong>Preis- und Zuflusseffekte mischen sich.</strong> Ein Rückgang des Nettovolumens kann aus Rücknahmen oder aus dem Preis kommen; das muss man trennen.""",
    75: """<strong>Die Berichterstattung ist spät und wird revidiert.</strong> Endgültige Zahlen kommen Tage später und können sich ändern.""",
    76: """<strong>Die Historie ist kurz.</strong> Jede Regel aus rund drei Jahren Daten seit 2024 hat keine zwei Zyklen gesehen.""",
    77: """6. Was jetzt zu prüfen ist""",
    78: """
            In der ersten Dezemberwoche 2026 gingen etwa 1,8 Mrd. $ aus den ETFs, nach dem Rekordabfluss von 6,2 Mrd. $ im November.
            Bitcoin liegt derweil mehr als 60 % unter seinem Hoch. In dieser Phase zu prüfen: ① ob die Wochenabflüsse schrumpfen,
            ② ob Zuflüsse einem Kursrückprall folgen und ③ ob der Bestand langfristiger Halter steigt (behandelt in
            <a href="/en/guides/exchange-reserve-lth.html">Börsenreserven und Bestand langfristiger Halter</a>).
          """,
    79: """
            Zuflüsse sind keine Ursache, sondern <strong>Beleg, dass Teilnahme tatsächlich stattfand</strong>. Legen Sie diesen Beleg neben
            Kurs, <a href="/en/bottom.html#mdd">Drawdown</a> und On-Chain-Indikatoren, und die Qualität Ihres Urteils steigt.
          """,
    80: """
            <strong>Wichtig</strong> — Dieser Artikel ist eine Analyse nur zur Information und keine Empfehlung, einen Vermögenswert oder ein
            Finanzprodukt zu kaufen oder zu verkaufen. ETF-Zuflusszahlen unterscheiden sich je Anbieter und Revisionsdatum; die Werte hier sind
            Referenzzahlen aus öffentlichen Quellen. Krypto-Werte können ihren gesamten Wert verlieren; jede Entscheidung liegt bei Ihnen.
          """,
    83: """
            <a class="related-item" href="/en/guides/halving-cycle-etf.html"><span>GUIDE 05</span><strong>Gilt der Vier-Jahres-Halving-Zyklus im ETF-Zeitalter noch?</strong></a>
            <a class="related-item" href="/en/guides/exchange-reserve-lth.html"><span>GUIDE 13</span><strong>Börsenreserven und Bestand langfristiger Halter</strong></a>
            <a class="related-item" href="/en/guides/fomc-cpi-bitcoin.html"><span>GUIDE 11</span><strong>FOMC- und CPI-Tage: was sie mit Kryptomärkten machen</strong></a>
          """,
    85: """<a href="#mechanism">1. Wie die ETF-Zahlen entstehen</a>""",
    86: """<a href="#records">2. Die Historie seit 2024</a>""",
    87: """<a href="#causality">3. Führen Zuflüsse den Preis oder umgekehrt?</a>""",
    88: """<a href="#how-to-use">4. Vier Wege der Nutzung</a>""",
    89: """<a href="#limits">5. Was diese Zahlen nicht erfassen</a>""",
    90: """<a href="#checklist">6. Was jetzt zu prüfen ist</a>""",
    91: """Das Dashboard hält Drawdown und Zyklusuhr neben den Zuflussdaten.""",
    92: """<a href="/en/bottom.html#cycles">Frühere Bärenmärkte vergleichen →</a>""",
}
