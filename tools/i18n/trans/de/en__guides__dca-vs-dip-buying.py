# -*- coding: utf-8 -*-
"""DCA oder im Crash kaufen /de/guides/dca-vs-dip-buying.html — Deutsch."""

ATTRS = {
    "title": """Bitcoin-DCA oder im Crash kaufen: 624 Wochen Daten | BT Cycle""",
    "meta:description": """Jede Woche von 2015 bis 2026, 100 $ pro Woche: einfaches DCA brachte seit 2015 +2.574 %, doch Crash-Käufe gewannen ab jedem Zyklus-Hoch. Warum, und eine Hybridregel.""",
    "meta:og:title": """DCA oder im Crash kaufen: 624 Wochen Bitcoin-Daten""",
    "meta:og:description": """Jede Woche von 2015 bis 2026, 100 $ pro Woche: einfaches DCA brachte seit 2015 +2.574 %, doch Crash-Käufe gewannen ab jedem Zyklus-Hoch. Warum, und eine Hybridregel.""",
    "meta:twitter:title": """DCA oder im Crash kaufen: 624 Wochen Bitcoin-Daten""",
    "meta:twitter:description": """Jede Woche von 2015 bis 2026, 100 $ pro Woche: einfaches DCA brachte seit 2015 +2.574 %, doch Crash-Käufe gewannen ab jedem Zyklus-Hoch. Warum, und eine Hybridregel.""",
}

LD = {
    "DCA vs buying the crash: 624 weeks of Bitcoin data": """DCA oder im Crash kaufen: 624 Wochen Bitcoin-Daten""",
    "Every week from 2015 to 2026, $100 a week: plain DCA returned +2,574% from 2015, yet crash buying won from every cycle top. Why, and a hybrid rule.":
        """Jede Woche von 2015 bis 2026, 100 $ pro Woche: einfaches DCA brachte seit 2015 +2.574 %, doch Crash-Käufe gewannen ab jedem Zyklus-Hoch. Warum, und eine Hybridregel.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    15: """DCA oder im Crash kaufen: 624 Wochen Bitcoin-Daten""",
    19: """
            Ob „jeden Monat ein bisschen“ „auf den Crash warten und alles auf einmal kaufen“ schlägt, klärt keine Diskussion. Also hat diese
            Seite es gerechnet: <strong>Bitstamp BTC/USD Wochenschlusskurse, Januar 2015 bis Dezember 2026, 624 Wochen</strong>. Das Ergebnis
            kippte je nach Startpunkt vollständig. Dieser Guide erklärt warum und legt eine Regel vor, die man tatsächlich befolgen kann.
          """,
    20: """
            <a class="btn btn-sm" href="/en/strategies.html#backtest">Den Strategie-Backtester selbst laufen lassen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/bottom.html#bottom-score">Den Bodenähnlichkeits-Score öffnen →</a>
          """,
    21: """1. Wie gerechnet wurde""",
    22: """<strong>DCA</strong> — jede Woche 100 $ zum Wochenschluss kaufen. Über 624 Wochen 62.400 $ investiert.""",
    23: """<strong>Auf einen Crash warten</strong> — dieselben 100 $ als Bargeld ansammeln und in jeder Woche, in der der Drawdown vom vorigen Hoch -50 % oder tiefer ist, das gesamte angesammelte Bargeld einsetzen. Danach wieder ansammeln.""",
    24: """<strong>Einmalanlage am Anfang</strong> — den gesamten geplanten Betrag in der ersten Woche kaufen.""",
    25: """Gebühren, Steuern, Slippage und FX sind null gesetzt. Bewertet zum Schluss vom 8. Dezember 2026 (47.537 $).""",
    26: """
            Daten: <span class="mono">assets/data/btc-history.json</span> (Bitstamp Public API, Tageskerzen → Wochenschlusskurse).
            Die Zahlen unten stammen aus diesen Daten und weichen bei anderen Anbietern leicht ab.
          """,
    27: """2. Start 2015: DCA gewinnt deutlich""",
    28: """100 $ pro Woche von Januar 2015 bis Dezember 2026""",
    29: """Methode""",
    30: """Investiert""",
    31: """Endwert""",
    32: """Rendite""",
    33: """Gekaufte Wochen""",
    34: """Wöchentliches DCA""",
    36: """Alle 624""",
    37: """Auf -50 % warten""",
    38: """Alles beim ersten -50 %""",
    39: """Einmal (Feb. 2018)""",
    40: """Start 4. Januar 2015. Der Warteplan kaufte nur in Wochen mit Drawdown über -50 %, etwa Februar 2018 und Juni 2022.""",
    41: """
            Der Abstand ist mehr als siebenfach. Der Grund ist einfach: Bitcoin notierte 2015–2016 bei 200–700 $, und die damals gekauften
            Coins erzeugten den größten Teil des Endwerts. Der Warteplan <strong>verbrachte die billigste Phase in Bargeld</strong>. Das ist
            das klassische Ergebnis: „Ich habe gewartet, um billig zu kaufen, und die billigere Phase verpasst.“
          """,
    42: """3. Start an einem Hoch: Warten liegt leicht vorn""",
    43: """Verschiebt man den Start auf ein Zyklus-Hoch, ändert sich das Ergebnis. Unten: 100 $ pro Woche ab kurz nach jedem Hoch.""",
    44: """DCA und Crash-Kauf, gestartet nach jedem Zyklus-Hoch""",
    45: """Start""",
    46: """Wochen""",
    47: """Investiert""",
    49: """Auf -50 % warten""",
    50: """Alles am Start""",
    51: """Hoch 17. Dez. 2017""",
    53: """Hoch 14. Nov. 2021""",
    55: """Hoch 5. Okt. 2025""",
    57: """Klammern zeigen die Rendite auf das investierte Geld. Der Warteplan hält umso mehr Bargeld, je länger das Warten dauert.""",
    58: """
            Warten gewann alle drei Fälle, aber knapp. Acht Jahre nach dem Hoch 2017 sind es +189 % gegen +200 % — elf Punkte. Ein Start
            2015 ergab einen siebenfachen Abstand.
          """,
    59: """
            Anders gesagt: <strong>Das Ergebnis des Warteplans hängt fast ganz davon ab, wie teuer der Startpunkt war</strong>. Startet man an
            einem Hoch, gewinnt Warten; startet man nahe einem Tief, zermalmt DCA es. Das Problem: Den Startpunkt wählen wir nicht.
          """,
    60: """4. Warum der Unterschied entsteht""",
    61: """<strong>Die Kosten des Bargelds</strong> — Warten heißt keine Exposition, die Rally wird also verpasst. Bitcoins Gewinne kommen kurz und schnell, was diese Kosten groß macht.""",
    62: """<strong>Die Drawdown-Falle</strong> — -50 % wird vom vorigen Hoch gemessen. Steigt der Kurs, ist dasselbe -50 % ein viel höherer absoluter Preis: Das -50 % von 2022 waren 34.000 $, das von 2018 9.800 $.""",
    63: """<strong>Wie oft die Chance kommt</strong> — 185 der 624 Wochen, 30 %, waren tiefer als -50 %. Die anderen 70 % verbrachte man in Bargeld.""",
    64: """<strong>Ob Sie durchhalten</strong> — ein Warteplan steht im Bullenmarkt unter Dauerdruck („warum habe ich nicht gekauft?“). Spät aufzugeben und am Hoch zu kaufen ergibt das schlechteste aller Ergebnisse.""",
    65: """5. Eine Regel, die tatsächlich funktioniert""",
    66: """
            Die praktische Antwort ist, beides zu verbinden: <strong>das meiste automatisch investieren und einen Teil für Crashes behalten</strong>.
          """,
    67: """<strong>70 % Kern</strong> — ein fester Betrag an einem festen Tag pro Woche oder Monat, unabhängig vom Kurs ausgeführt.""",
    68: """<strong>30 % Pulver</strong> — als Bargeld gehalten und bei -30 % vom Hoch (10 %), -50 % (10 %) und -70 % (10 %) eingesetzt.""",
    69: """<strong>Nachladeregel</strong> — nach dem Einsatz erst wieder auffüllen, wenn der Kurs das alte Hoch zurückerobert hat. Vorher kein weiterer Kauf.""",
    70: """<strong>Zeitlimit</strong> — nicht eingesetztes Pulver geht nach 24 Monaten in den Kern. Bargeld, das ewig wartet, ist keine Strategie, sondern Vermeidung.""",
    71: """Ein Beispiel für die 70/30-Regel aus Kern und Pulver""",
    72: """Tranche""",
    73: """Gewicht""",
    74: """Bedingung""",
    75: """Kern""",
    76: """Kauf an einem festen Tag pro Monat""",
    77: """Erste Zulage""",
    78: """-30 % vom Allzeithoch""",
    79: """Zweite Zulage""",
    80: """-50 % vom Allzeithoch""",
    81: """Dritte Zulage""",
    82: """-70 % vom Allzeithoch""",
    83: """Im Dezember 2026 liegt der Drawdown dieses Zyklus im mittleren -60er-Bereich, also hinter den ersten beiden Tranchen und nahe der dritten.""",
    84: """
            Der Vorteil ist <strong>weniger Reue im Bullenmarkt und Bargeld im Bärenmarkt</strong>. Der Nachteil: In keinem der beiden Fälle
            ist es das beste Ergebnis. Was es tut, ist die Chance zu senken, aufzugeben — und beim Investieren zählt Durchhalten oft mehr als
            die Rendite.
          """,
    85: """6. Wie viel, wie oft""",
    86: """
            Über das Ergebnis von DCA entscheiden <strong>die Gesamtsumme</strong> und <strong>der Zeitraum</strong>; das Intervall zählt
            weniger, als man denkt. In der Rechnung oben bleibt das Ergebnis beim Wechsel von 100 $ pro Woche auf 433 $ pro Monat innerhalb
            weniger Prozent, solange Summe und Durchschnittskosten ähnlich sind. Entscheidend ist, ob Sie den Betrag durchhalten.
          """,
    87: """Wie Betrag und Zeitraum das Ergebnis verändern""",
    88: """Einstellung""",
    89: """Wirkung auf die Durchschnittskosten""",
    90: """Worauf achten""",
    91: """Gleicher Betrag wöchentlich""",
    92: """Maximale Streuung""",
    93: """Mehr Trades, mehr Gebühren und Aufzeichnungen""",
    94: """Gleicher Betrag monatlich""",
    95: """Fast wie wöchentlich""",
    96: """Leichter zu automatisieren""",
    97: """Bei niedrigem Kurs mehr kaufen""",
    98: """Senkt die Durchschnittskosten""",
    99: """Das Bargeld geht früher aus""",
    100: """Bei hohem Kurs weniger kaufen""",
    101: """Riskiert höhere Durchschnittskosten""",
    102: """Fühlt sich in einer Rally wie Verpassen an""",
    103: """Bei gleicher Gesamtsumme zählt der Zeitraum mehr als das Intervall.""",
    104: """
            Vermeiden Sie bei der Betragsfestlegung „ich lege nach, wenn ich übrig habe“. Übrig bleibt selten etwas, und wenn, ist der Markt
            meist gut. <strong>Legen Sie den Termin fest</strong> — etwa den Tag nach dem Gehalt — und lassen Sie ihn automatisch abbuchen.
          """,
    105: """7. Vier Dinge, die vor dem Start zu klären sind""",
    106: """<strong>Gesamtsumme</strong> — der Betrag, den Sie über 12–24 Monate einsetzen können, nicht der, den Sie auf einmal könnten.""",
    107: """<strong>Zeitraum</strong> — bei einem Warteplan die maximale Wartezeit festlegen. Unbegrenztes Warten ist keine Strategie.""",
    108: """<strong>Drawdown-Referenz</strong> — vom Allzeithoch oder gegen die 200-Wochen-Linie? Beide signalisieren zu verschiedenen Zeiten.""",
    109: """<strong>Gebühren und Steuern</strong> — häufiges Kaufen kostet Gebühren und beeinflusst die Steuer beim Verkauf. Südkoreas Krypto-Steuer ist für 2029 geplant (noch nicht verkündet).""",
    110: """8. Grenzen dieses Vergleichs""",
    111: """<strong>Abhängigkeit vom Startpunkt</strong> — 2015 und 2021 ergeben entgegengesetzte Antworten. Keines davon als „die Antwort“ zitieren.""",
    112: """<strong>Die Stichprobe ist kurz.</strong> Elf Jahre, rund drei Zyklen.""",
    113: """<strong>Kosten sind null gesetzt.</strong> In der Praxis ändern Gebühren, Steuern und FX das Ergebnis.""",
    114: """<strong>Nur Wochenschlusskurse.</strong> Intraday-Crashes sind nicht erfasst.""",
    115: """<strong>Keine Garantie für die Zukunft.</strong> Eine Regel, die funktionierte, muss es im nächsten Zyklus nicht.""",
    116: """
            <strong>Wichtig</strong> — Dieser Artikel ist eine Analyse nur zur Information, keine Empfehlung, einen Vermögenswert zu kaufen
            oder zu verkaufen, und keine Anlageberatung. Die Zahlen wenden einfache Regeln auf vergangene Kurse an; sie sind keine
            tatsächlichen Renditen und schließen Gebühren und Steuern aus. Krypto-Werte können ihren gesamten Wert verlieren; jede
            Entscheidung liegt bei Ihnen.
          """,
    119: """
            <a class="related-item" href="/en/guides/dca-vs-lump-sum.html"><span>GUIDE 14</span><strong>DCA oder Einmalanlage: Was gewinnt im Bärenmarkt?</strong></a>
            <a class="related-item" href="/en/guides/profit-taking-playbook.html"><span>GUIDE 19</span><strong>Gewinnmitnahme in drei Stufen: ein Handbuch für Bitcoin</strong></a>
            <a class="related-item" href="/en/strategies.html"><span>TOOL</span><strong>Backtester — selbst auf der 624-Wochen-Reihe laufen lassen</strong></a>
          """,
    121: """<a href="#method">1. Wie gerechnet wurde</a>""",
    122: """<a href="#case2015">2. Start 2015: DCA gewinnt deutlich</a>""",
    123: """<a href="#casepeak">3. Start am Hoch: Warten liegt vorn</a>""",
    124: """<a href="#why">4. Warum der Unterschied entsteht</a>""",
    125: """<a href="#hybrid">5. Eine Regel, die funktioniert</a>""",
    126: """<a href="#amount">6. Wie viel, wie oft</a>""",
    127: """<a href="#check">7. Vier Dinge vor dem Start</a>""",
    128: """<a href="#limits">8. Grenzen dieses Vergleichs</a>""",
    129: """Der Backtester führt DCA, Risikobänder und Crash-Käufe in jedem Zyklusfenster aus.""",
    130: """<a href="/en/strategies.html#backtest">Den Backtester öffnen →</a>""",
}
