# -*- coding: utf-8 -*-
"""200-Wochen-Durchschnitt /de/guides/200-week-moving-average.html — Deutsch."""

ATTRS = {
    "title": """Bitcoin 200-Wochen-Durchschnitt: Heatmap und Mayer Multiple | BT Cycle""",
    "meta:description": """Was der 200-Wochen-Durchschnitt mittelt, eine Heatmap jedes Bruchs nach unten, wie sich das Mayer Multiple unterscheidet und warum die Linie eine Zone markiert, kein Signal.""",
    "meta:og:title": """Der 200-Wochen-Durchschnitt von Bitcoin, richtig gelesen""",
    "meta:og:description": """Was der 200-Wochen-Durchschnitt mittelt, eine Heatmap jedes Bruchs nach unten, wie sich das Mayer Multiple unterscheidet und warum die Linie eine Zone markiert, kein Signal.""",
    "meta:twitter:title": """Der 200-Wochen-Durchschnitt von Bitcoin, richtig gelesen""",
    "meta:twitter:description": """Was der 200-Wochen-Durchschnitt mittelt, eine Heatmap jedes Bruchs nach unten, wie sich das Mayer Multiple unterscheidet und warum die Linie eine Zone markiert, kein Signal.""",
}

LD = {
    "The Bitcoin 200-week moving average, read properly": """Der 200-Wochen-Durchschnitt von Bitcoin, richtig gelesen""",
    "What the 200-week moving average averages, a heatmap of every break below it, how the Mayer Multiple differs, and why it is a zone marker not a signal.":
        """Was der 200-Wochen-Durchschnitt mittelt, eine Heatmap jedes Bruchs nach unten, wie sich das Mayer Multiple unterscheidet und warum die Linie eine Zone markiert, kein Signal.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """Technische Analyse""",
    15: """Der 200-Wochen-Durchschnitt von Bitcoin, richtig gelesen""",
    19: """
            Der 200-Wochen-Durchschnitt von Bitcoin ist <strong>der Mittelwert von 200 Wochenschlusskursen</strong> — gut drei Jahre
            und zehn Monate Kurs, die langsamste Linie im Chart. Chart auf Woche und Durchschnitt auf 200 stellen, und man sieht sie.
            Die Deutung ist der schwierige Teil. Eine Berührung der Linie wird als Kauf einmal pro Zyklus verkauft, doch im
            tatsächlichen Verlauf hat der Kurs sie oft unterschritten, manchmal monatelang, manchmal um 30 %. Dieser Guide behandelt
            die Arithmetik, die Multiples zum Ablesen des Abstands, jeden bisherigen Bruch und die Deutung, die man nicht ziehen kann.
          """,
    20: """
            <a class="btn btn-sm" href="/en/bottom.html#bottom-score">Das heutige Multiple ansehen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/bottom.html#mdd">MDD-Rechner öffnen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Überhitzungs-Score →</a>
          """,
    21: """1. Was die Linie mittelt""",
    22: """
            Der 200-Wochen-Durchschnitt ist der einfache Mittelwert der letzten 200 Wochenschlusskurse. 200 Wochen sind 1.400 Tage,
            etwa drei Jahre und zehn Monate — fast genau ein Halving-Zyklus. Deshalb filtert er kurzfristiges Rauschen und zeigt den
            mittleren Kurs des ganzen Zyklus. Im Dezember 2026 liegt die Linie nahe <strong>68.500 $</strong> und steigt noch langsam.
          """,
    23: """200W-MA = Summe der letzten 200 Wochenschlusskurse ÷ 200""",
    24: """
            Eine Eigenschaft ist wichtiger als alle anderen: <strong>Jede Woche fällt der Schlusskurs von vor 200 Wochen heraus, und
            der dieser Woche kommt hinzu.</strong> Die wöchentliche Veränderung ist also:
          """,
    25: """Wöchentliche Veränderung = (Schluss dieser Woche − Schluss vor 200 Wochen) ÷ 200""",
    26: """
            Im Dezember 2026 stammt der herausfallende Schlusskurs aus Anfang 2023 und liegt bei rund 25.000 $. Ist der Schluss dieser
            Woche 46.000 $, steigt die Linie um (46.000 − 25.000) ÷ 200 = <strong>105 $</strong> pro Woche und bei gleichem Tempo um etwa
            <strong>5.460 $</strong> im Jahr. Prüfen Sie es umgekehrt: Der Kurs kann bei 46.000 $ stehen bleiben, während die Linie von
            68.500 $ auf 70.000 $ klettert. Seit 2020 ist die Linie praktisch nie gefallen.
          """,
    27: """Die Falle, die daraus entsteht""",
    28: """
              Weil die Linie steigt, <strong>kann der Kurs unter sie fallen, ohne zu fallen.</strong> „Kaufen, wenn der Kurs die Linie
              berührt“ kann auslösen, während der Kurs seitwärts läuft. Die Hälfte des Grundes, warum die Linie wie Unterstützung
              aussieht, ist dieser mechanische Anstieg — und derselbe Mechanismus kann einen „Bruch“ ohne jede Rally beenden.
            """,
    29: """2. Als Multiple gelesen: 0,69× und 2,31×""",
    30: """
            In einem linearen Chart plättet ein hundertfacher Anstieg über fünfzehn Jahre die jüngste Spanne und verzerrt den Abstand.
            Deshalb nutzt man <strong>Kurs ÷ 200-Wochen-MA</strong>, das 200-Wochen-Multiple.
          """,
    31: """200-Wochen-Multiple = Kurs ÷ 200-Wochen-Durchschnitt""",
    32: """
            Durchgerechnet: Am 10. Dezember 2026 liegt die Linie bei <strong>68.544 $</strong> und der Kurs bei 47.010 $ → 47.010 ÷ 68.544 =
            <strong>0,69×</strong>. Der Abstand unter die Linie ist 1 − 0,69 = <strong>-31 %</strong>. Bei einem Kurs von 150.000 $ wäre das
            Multiple 2,31×, und genau 2,31× waren es am Hoch vom Oktober 2025 bei 126.080 $.
          """,
    33: """Das 200-Wochen-Multiple an jedem Zyklus-Hoch""",
    34: """Punkt""",
    35: """Kurs""",
    36: """200W-Multiple""",
    37: """Was folgte""",
    38: """Hoch im Dezember 2017""",
    39: """Etwa 15×""",
    40: """-84 % bis Dezember 2018""",
    41: """Hoch im November 2021""",
    42: """Etwa 3,8×""",
    43: """-78 % bis November 2022""",
    44: """Hoch im Oktober 2025""",
    46: """bisher -67,6 %""",
    47: """10. Dezember 2026""",
    49: """31 % unter der Linie""",
    50: """Die Multiples bewegen sich mit dem Wert der Linie selbst und mit der genutzten Börse und dem Wochenende; rechnen Sie mit einigen Prozent Unterschied zwischen Quellen.""",
    51: """
            Das obere Ende dieser Tabelle fiel drei Zyklen in Folge: 15× → 3,8× → 2,31×. Das untere Ende ist genauso wichtig.
            Im Dezember 2018 berührte der Kurs die Linie (etwa 1×) und drehte; 2022 ging er mehr als 30 % darunter. Der Boden ist nicht
            fest, also war „unter 1× ist der Boden“ 2022 eine Regel, die verlangte, weitere 30 % Rückgang auszusitzen.
          """,
    52: """3. Jeder Bruch unter die Linie""",
    53: """
            Auf Wochenschlussbasis haben etwa 9 % aller Wochen unter dem 200-Wochen-Durchschnitt geschlossen, und diese Wochen ballen sich
            in wenigen Episoden.
          """,
    54: """Episoden, in denen Bitcoin unter seinem 200-Wochen-Durchschnitt schloss""",
    56: """Dauer""",
    57: """Tiefster Bruch""",
    58: """Ergebnis""",
    59: """Zwei Phasen von 2–3 Wochen""",
    60: """Innerhalb von -2 %""",
    61: """Ende des Bärenmarkts, dann eine Rally""",
    62: """Dezember 2018""",
    63: """Praktisch eine Berührung""",
    64: """Auf Höhe der Linie""",
    65: """Das Tief kam ohne echten Bruch""",
    66: """März 2020""",
    67: """1 Woche""",
    68: """Etwa -3 %""",
    69: """COVID-Crash, in Wochen erholt""",
    70: """Juni–Juli 2022""",
    71: """Etwa 6 Wochen""",
    72: """Bereich -20 %""",
    73: """Vorbote weiteren Rückgangs""",
    74: """Aug. 2022 – März 2023""",
    75: """Etwa 30 Wochen""",
    76: """Mehr als -30 %""",
    77: """Längster und tiefster Bruch der Geschichte""",
    79: """Drei Phasen von 2–6 Wochen""",
    80: """Innerhalb von -7 %""",
    81: """Wiederholte kurze Brüche""",
    82: """Mehrere""",
    83: """Zweistellig unter der Linie im November-Tief""",
    84: """Läuft noch""",
    85: """Wochenschlusskurse. Die Lage der Linie und die Größe eines Bruchs verschieben sich mit der genutzten Börse leicht.""",
    86: """Daraus folgt dreierlei.""",
    87: """<strong>Die Linie garantiert keinen Boden.</strong> Von August 2022 bis März 2023 blieb der Kurs etwa 30 Wochen darunter und lag am schlechtesten Punkt mehr als 30 % tiefer. Wer „weil es die Linie ist“ kaufte, wartete Monate.""",
    88: """<strong>Kurze Brüche sind häufig.</strong> Die Brüche 2015, 2020 und 2023 endeten in Wochen. Das Problem: Man kann die beiden Arten vorher nicht unterscheiden.""",
    89: """<strong>Das Tief 2018 ist der eine Stützungsfall, den alle zitieren</strong> — eine knappe Berührung und Wende. Ein Beispiel wurde zur Regel, und die Regel wurde zu „der 200-Wochen-Durchschnitt bricht nie“.""",
    90: """4. Warum es berühmt wurde — und die Statistikfalle""",
    91: """
            Weil es im Nachhinein funktionierte. Unter der Linie zu kaufen und ein Jahr zu warten ergab meist einen höheren Kurs, und
            manche Analysen nennen als Median fast eine Verdopplung. Diese Statistik zählt aber Wochenschlusskurse, die sich um Tage
            überschneiden, nicht unabhängige Ereignisse. Tatsächlich getestet sind eine Handvoll Episoden in drei verschiedenen
            Perioden — eine Stichprobe von weniger als fünf.
          """,
    92: """
            Eine zweite Falle ist der <strong>Überlebensbias</strong>. Die Statistik gilt nur, weil Bitcoin überlebt hat. Dutzende
            strukturell ähnliche Vermögenswerte existierten 2014, und die meisten verschwanden. Ihre „Kauf unter dem 200-Wochen-Durchschnitt“-
            Ergebnisse fehlen in der Stichprobe.
          """,
    93: """5. Nicht dasselbe wie das Mayer Multiple""",
    94: """
            Das <strong>Mayer Multiple</strong> teilt den Kurs durch den 200-<em>Tage</em>-Durchschnitt. Die 200-Wochen-Linie deckt drei
            Jahre und zehn Monate ab, der 200-Tage-Durchschnitt sechs bis sieben Monate. Das Mayer Multiple bewegt sich daher viel
            schneller und nutzt andere Schwellen.
          """,
    95: """200-Wochen-Multiple gegen das Mayer Multiple""",
    96: """Maß""",
    97: """200-Wochen-Multiple""",
    98: """Mayer Multiple (200 Tage)""",
    99: """Mittelungsfenster""",
    100: """1.400 Tage""",
    101: """200 Tage""",
    102: """Überhitzt""",
    103: """3× und mehr (15× im Jahr 2017)""",
    104: """2,4× und mehr""",
    105: """Billig""",
    106: """Unter 1×""",
    107: """0,8× und darunter""",
    108: """10. Dezember 2026""",
    111: """Verwendung""",
    112: """Position im gesamten Zyklus""",
    113: """Kurzfristige Hitze oder Kälte""",
    114: """Das Mayer Multiple stammt von Trace Mayer, mit 2,4× als langjähriger Überhitzungsschwelle.""",
    115: """
            Sind beide Werte gleichzeitig niedrig — wie jetzt —, sagen lange und kurze Durchschnitte übereinstimmend, dass der Kurs unter
            dem Trend liegt. Das ist ungewöhnlich, timingt aber keine Wende: Dieselbe Kombination hielt 2022 monatelang.
          """,
    116: """6. Der praktische Einsatz""",
    117: """① Eine Zonenmarkierung, kein Kaufsignal""",
    118: """
            Unter der Linie zu sein heißt nicht „billig“, sondern „historisch ungewöhnlich“. Planen Sie die Zone für 30 Wochen.
            <strong>Wochen unter der Linie</strong> zu zählen ist nützlicher als die Berührung selbst: Woche zwei und Woche dreißig
            sind verschiedene Situationen.
          """,
    119: """② Tiefe und Dauer zusammen notieren""",
    120: """
            Notieren Sie, ob der Bruch -5 % oder -30 % beträgt und ob Woche zwei oder dreißig ist. Die
            <a href="/en/guides/bitcoin-mdd-bear-market.html">MDD</a> misst die Tiefe vom Hoch; der 200-Wochen-Bruch misst, wie
            ungewöhnlich dieser Rückgang gegenüber dem Durchschnitt ist. Zusammen trennen sie „flach, aber lang“ von „kurz und heftig“.
          """,
    121: """③ Spot und Hebel getrennt halten""",
    122: """
            Diese Linie als Grund für Hebel zu nehmen ist gefährlich. Bei einem Bruch vom Typ 2022 kommt die Liquidation zuerst und die
            Erholung danach. Ein 3×-Produkt ist bei -33 % ausgelöscht, ein Bruch von -30 % liegt also schon außerhalb seiner
            Überlebensspanne. Gestaffelter Spot-Kauf und gehebelte Einstiege können dasselbe Signal nutzen und an entgegengesetzten
            Stellen enden.
          """,
    123: """④ Die Steigung beobachten""",
    124: """
            Steigt die Linie, ergibt derselbe Kurs nächsten Monat ein niedrigeres Multiple. Flacht sie ab, hängt die Erholung des
            Multiples ganz am Kurs. 2026 steigt die Linie noch, aber weniger steil als 2021.
          """,
    125: """⑤ Ein Log mit fünf Spalten führen""",
    126: """
            Datum / Kurs / 200W-MA / Multiple / Wochen darunter. Zwei Zeilen zeigen es: 21. November 2026 (Kurs 55.149 $, 0,81×, Woche 3)
            und 5. Dezember 2026 (Kurs 40.832 $, 0,60×, Woche 7). Das Multiple wurde schlechter, während die Linie selbst um etwa 280 $
            stieg; ein Log macht das sichtbar, was eine einzelne Zahl nicht kann.
          """,
    127: """7. Grenzen und Ausnahmen""",
    128: """<strong>Die Stichprobe ist etwa fünf.</strong> Bitcoin ist kaum fünfzehn Jahre alt, also haben nur drei Bärenmärkte diese Linie getestet.""",
    129: """<strong>Definitionen unterscheiden sich.</strong> Börsenschlusskurse und Wochenende verschieben die Linie um einige Prozent.""",
    130: """<strong>Er hinkt hinterher.</strong> Ein Vier-Jahres-Durchschnitt beschreibt, was schon geschah; er kündigt keine Wende an.""",
    131: """<strong>Sein eigener Anstieg erzeugt Signale.</strong> Ein flacher Markt kann einen „Bruch“ erzeugen, „der Kurs fiel durch die Linie“ kann also die falsche Beschreibung sein.""",
    132: """<strong>ETFs können den Vergleich verändern.</strong> Institutionelle Zuflüsse können den Kurs länger über dem Durchschnitt halten, als die alte Stichprobe nahelegt.""",
    133: """<strong>Er überträgt sich nicht.</strong> Die Statistik stammt aus der frühen Kursstruktur eines Wachstumsassets.""",
    134: """8. Häufige Fragen""",
    135: """Ist der 200-Wochen-Durchschnitt eine Unterstützung?""",
    136: """Er ist eine Referenzzone, keine Unterstützung. 2015 und 2020 hielt er kurz, aber von August 2022 bis März 2023 blieb der Kurs etwa 30 Wochen darunter und lag am schlechtesten Punkt mehr als 30 % tiefer. „Kaufen bei Berührung“ verlor 2022 deutlich.""",
    137: """Welches Multiple markiert ein Hoch?""",
    138: """Es gibt keine feste Zahl. Die Hochs lagen bei etwa 15× (2017), 3,8× (2021) und 2,31× (2025). Höher heißt gestreckter, doch die Decke ist in jedem Zyklus gefallen, eine feste Regel „bei 3× verkaufen“ funktionierte in den letzten beiden nicht.""",
    139: """Worin unterscheidet es sich vom Mayer Multiple?""",
    140: """Im Fenster: 1.400 Tage gegen 200 Tage. Das 200-Wochen-Multiple verortet den Kurs im ganzen Zyklus, das Mayer Multiple misst sechs bis sieben Monate Hitze. Auch die Schwellen unterscheiden sich — 3× gegen 2,4× für überhitzt.""",
    141: """Ist der Kauf unter der 200-Wochen-Linie immer profitabel?""",
    142: """Nein. Meist funktionierte es in der Vergangenheit, aber die Stichprobe sind etwa drei Episoden, und die Statistik zählt überlappende Wochen. 2022 fiel der Kurs weitere 30 % unter die Linie und brauchte über ein Jahr zur Erholung. Kaufen Sie in Stufen, mit Geld, das Sie liegen lassen können.""",
    143: """9. Was in diesem Zyklus zu prüfen ist""",
    144: """
            Nach dem Hoch vom Oktober 2025 (126.080 $) schloss der Kurs mehrfach unter der Linie, und das Tief vom Dezember 2026
            (40.832 $) liegt 40 % darunter (~68.544 $ am 10. Dezember 2026). Wieder wirkte die Linie nicht als Unterstützung.
            Vier Dinge sind jetzt zu prüfen: ① die Lücke zwischen Kurs und Linie (%), ② die Wochen darunter, ③ ob die Linie noch steigt,
            ④ ob <a href="/en/guides/mvrv-z-score.html">MVRV Z-Score</a> und das
            <a href="/en/guides/puell-multiple.html">Puell Multiple</a> in dieselbe Richtung zeigen.
          """,
    145: """
            <a class="btn btn-sm" href="/en/bottom.html#bottom-score">Das laufende Multiple ansehen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/halving.html">Halving und Vier-Jahres-Uhr →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Strategie-Backtests →</a>
          """,
    146: """
            Die Schlussfolgerung ist einfach. Die 200-Wochen-Linie sagt, <strong>wie weit sich der Markt von seinem Durchschnitt entfernt
            hat</strong>; sie sagt nicht, wo der Boden ist. Diese Unterscheidung zu halten genügt, um sie sicher zu nutzen.
          """,
    147: """Betreibernotiz — was wir selbst gerechnet haben""",
    148: """
              Rechnet man den einfachen 1.400-Tage-Durchschnitt aus den täglichen CoinMetrics-Kursen, ergibt sich am 10. Dezember 2026
              <strong>68.544 $</strong>, etwa 5 % über den oft zitierten ~65.000 $ anderer Charts — ein Unterschied aus Fenster
              (200 Wochen gegen 1.400 Tage) und dem Timing des Wochenschlusses. Mit dem Tageskurs von 47.010 $ ist das Multiple 0,69×;
              beim Tief vom 5. Dezember von 40.832 $ waren es 0,60×.
            """,
    150: """
            <strong>Wichtig</strong> — Dieser Artikel ist eine Analyse nur zur Information, keine Empfehlung, einen Vermögenswert zu kaufen
            oder zu verkaufen. Gleitende Durchschnitte und Bruchtiefen unterscheiden sich je Börse und Datenanbieter; die Zahlen hier sind
            Referenzwerte aus öffentlichen Quellen. Krypto-Werte können ihren gesamten Wert verlieren; jede Entscheidung und ihre Folgen
            liegen bei Ihnen.
          """,
    152: """
            <a class="related-item" href="/en/guides/bitcoin-mdd-bear-market.html"><span>GUIDE 01</span><strong>Bitcoin-MDD: Drawdown und die Erholung, die es braucht</strong></a>
            <a class="related-item" href="/en/guides/mvrv-z-score.html"><span>GUIDE 06</span><strong>MVRV Z-Score: Formel, Werte und dieser Zyklus</strong></a>
            <a class="related-item" href="/en/guides/puell-multiple.html"><span>GUIDE 03</span><strong>Puell Multiple und Miner-Kapitulation</strong></a>
            <a class="related-item" href="/en/guides/dca-vs-dip-buying.html"><span>GUIDE 20</span><strong>DCA oder im Crash kaufen: 624 Wochen Daten</strong></a>
            <a class="related-item" href="/en/bottom.html#bottom-score"><span>TOOL</span><strong>Das Multiple im Boden-Score ansehen</strong></a>
          """,
    154: """<a href="#what">1. Was er mittelt</a>""",
    155: """<a href="#multiple">2. Das Multiple lesen</a>""",
    156: """<a href="#history">3. Jeder Bruch nach unten</a>""",
    157: """<a href="#why">4. Die Statistikfalle</a>""",
    158: """<a href="#mayer">5. Gegen das Mayer Multiple</a>""",
    159: """<a href="#how-to-use">6. In der Praxis</a>""",
    160: """<a href="#limits">7. Grenzen und Ausnahmen</a>""",
    162: """<a href="#checklist">9. Was jetzt zu prüfen ist</a>""",
    163: """Der Boden-Score zeigt Kurs ÷ 200-Wochen-Durchschnitt neben Drawdown, MVRV und Stimmung.""",
    164: """<a href="/en/bottom.html#bottom-score">Den Boden-Score öffnen →</a>""",
}
