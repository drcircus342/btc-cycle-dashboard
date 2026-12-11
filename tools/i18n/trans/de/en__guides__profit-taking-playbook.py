# -*- coding: utf-8 -*-
"""Gewinnmitnahme in 3 Stufen /de/guides/profit-taking-playbook.html — Deutsch."""

ATTRS = {
    "title": """Bitcoin: Gewinnmitnahme in drei Stufen | BT Cycle""",
    "meta:description": """Ein Drei-Stufen-Plan für den Bitcoin-Verkauf: Indikator- und Preistests je Stufe, wie viel man verkauft, Steuer-Timing, Wiedereinstiegsregeln und die teuersten Fehler.""",
    "meta:og:title": """Gewinnmitnahme in drei Stufen: ein Handbuch für Bitcoin""",
    "meta:og:description": """Ein Drei-Stufen-Plan für den Bitcoin-Verkauf: Indikator- und Preistests je Stufe, wie viel man verkauft, Steuer-Timing, Wiedereinstiegsregeln und die teuersten Fehler.""",
    "meta:twitter:title": """Gewinnmitnahme in drei Stufen: ein Handbuch für Bitcoin""",
    "meta:twitter:description": """Ein Drei-Stufen-Plan für den Bitcoin-Verkauf: Indikator- und Preistests je Stufe, wie viel man verkauft, Steuer-Timing, Wiedereinstiegsregeln und die teuersten Fehler.""",
}

LD = {
    "Taking profit in three stages: a manual for Bitcoin": """Gewinnmitnahme in drei Stufen: ein Handbuch für Bitcoin""",
    "A three-stage plan for selling Bitcoin: indicator and price tests per stage, how much to sell, tax timing, re-entry rules and the costliest mistakes.":
        """Ein Drei-Stufen-Plan für den Bitcoin-Verkauf: Indikator- und Preistests je Stufe, wie viel man verkauft, Steuer-Timing, Wiedereinstiegsregeln und die teuersten Fehler.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """Verkaufsstrategie""",
    15: """Gewinnmitnahme in drei Stufen: ein Handbuch für Bitcoin""",
    19: """
            Der häufigste Weg, mit Bitcoin Geld zu verlieren, ist nicht der verpasste Kauf — es ist <strong>der verpasste Verkauf</strong>.
            Einen Preis als „das Hoch“ setzen, und es kommt ein Zyklus, der ihn nie erreicht, wie 2025; oder er wird erreicht, und die Angst,
            mehr zu verpassen, lässt die Position stehen. Dieser Guide macht aus dem Verkaufen ein <strong>Drei-Stufen-Verfahren</strong> mit
            geschriebenen Bedingungen und rechnet dann drei Varianten nebeneinander durch, damit Sie sehen, was die Regeln ergeben hätten.
            Das Ziel ist nicht, am Hoch zu verkaufen; es ist, verkaufen zu können, wenn man sollte.
          """,
    20: """
            <a class="btn btn-sm" href="/en/peak.html">Den Simulator für gestaffelten Verkauf öffnen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Strategien vergleichen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/bottom.html#mdd">MDD-Rechner →</a>
          """,
    21: """1. Stufe 1 · Planen: fünf Dinge vor dem Verkauf""",
    22: """Schreiben Sie den Plan <strong>vor dem Kauf</strong>, nicht während der Kurs steigt — dann neigt das Urteil zum Optimismus.""",
    23: """① Ein Ziel als Betrag festlegen, nicht als Prozent""",
    24: """
            „Bei 2× das Kapital zurück“ in Geld ausgedrückt. Prozente fühlen sich anders an, wenn das Konto wächst; Beträge hängen an
            Lebensplänen. Beispiel: 10 Mio. Won hinein, bei 20 Mio. Won die 10 Mio. Won herausnehmen. Schreiben Sie den
            <strong>Betrag nach Steuern und Gebühren</strong> daneben, damit eine enttäuschende Nettozahl Sie im Moment des Verkaufs nicht
            verleitet, die Regel zu brechen.
          """,
    25: """② Die Position in drei Blöcke teilen""",
    26: """
            <strong>30 % · 30 % · 40 %</strong> ist die übliche Aufteilung: Die ersten beiden sichern Gewinn, die letzten 40 % gehen, wenn
            der Trend bricht. Würde Sie das Durchhalten nach dem ersten Verkauf wach halten, nehmen Sie 40·30·30. Es gibt kein richtiges
            Gewicht — nur eines, dem Sie tatsächlich folgen.
          """,
    27: """③ Die Bedingungen jeder Stufe auf beiden Seiten notieren — Indikator und Preis""",
    28: """
            Indikatoren allein verkauften an einem schwachen Hoch wie 2025 nichts; Preise allein hinterlassen Ziele, die nie berührt werden.
            Nehmen Sie beides in jede Stufe.
          """,
    29: """Bedingungen und Gewichte für einen Ausstieg in drei Stufen""",
    30: """Stufe""",
    31: """Indikatortest (einer genügt)""",
    32: """Preistest (einer genügt)""",
    33: """Verkauf""",
    35: """Überhitzungs-Score 65+, Fear &amp; Greed 80+""",
    36: """+30 % über dem vorigen Hoch, 3× die 200-Wochen-Linie""",
    38: """Überhitzung 80+, MVRV Z 7+, Pi Cycle Top löst aus""",
    39: """+60 % über dem vorigen Hoch, 3,5× die 200-Wochen-Linie""",
    41: """Überhitzung 80+ und drei Wochen in Folge fallend""",
    42: """-20 % vom Hoch, Bruch des 50-Wochen-MA""",
    43: """Beispielhafte Werte. Ersetzen Sie sie durch Ihre eigenen im <a href="/en/peak.html">Top-Dashboard</a>.""",
    44: """④ Steuern und Gebühren vorher ausrechnen""",
    45: """
            Für eine in Südkorea ansässige Person ist die Krypto-Einkommensteuer aufgeschoben, und das Gesetz beginnt derzeit am
            1. Januar 2027. Danach sind 2,5 Mio. Won Freibetrag vorgesehen und der Rest mit <strong>22 %</strong> inklusive lokaler Steuer
            besteuert. Ein US-gelisteter Spot-ETF fällt bereits unter Kapitalerträge mit 22 %, wobei Auslandsgewinne und -verluste im selben
            Jahr verrechnet werden.
          """,
    46: """
            Das praktische Detail: <strong>Der Freibetrag von 2,5 Mio. Won wird jedes Jahr neu gewährt.</strong> Einen Verkauf zwischen
            Dezember und Januar aufzuteilen nutzt ihn zweimal — prüfen Sie das, bevor Sie am Jahresende alles abstoßen. Strukturen
            unterscheiden sich je Jahr und Erklärungspflicht, bei großen Beträgen sollten Sie mit einer Steuerfachperson sprechen.
          """,
    47: """⑤ Das Aufzeichnungsblatt anlegen""",
    48: """Ein Aufzeichnungsblatt für gestaffelte Verkäufe""",
    49: """Datum""",
    50: """Stufe""",
    51: """Bedingung""",
    52: """Größe""",
    53: """Preis""",
    54: """Erlös""",
    55: """Verbleibend""",
    56: """20. Okt. 2025""",
    58: """Überhitzung 65""",
    59: """24. Nov. 2025""",
    61: """-20 % vom Hoch""",
    62: """Übersprungen""",
    63: """2. Stufe nie ausgelöst""",
    64: """Beispielhafte Zahlen, keine tatsächliche Handelshistorie.""",
    65: """2. Drei Varianten, durchgerechnet""",
    66: """
            Nehmen wir einen BTC, gehalten vom Hoch im Oktober 2025 bis Dezember 2026. Verwendete Preise: erster Verkauf bei 118.000 $,
            Verkauf beim Trendbruch bei 100.864 $ (20 % unter dem Hoch) und 40.832 $ am Tief.
          """,
    67: """Halten, einzelnes Ziel und gestaffelter Ausstieg im Vergleich""",
    68: """Ansatz""",
    69: """Ausführungen""",
    70: """Erlös""",
    71: """Restwert""",
    72: """Summe""",
    73: """Alles halten""",
    77: """Einzelnes Ziel 150.000 $""",
    80: """Drei Stufen (1. und 3. ausgeführt)""",
    83: """Vor Gebühren und Steuern. Durchschnittlicher Verkaufspreis = 75.746 $ ÷ 0,70 = 108.208 $.""",
    84: """
            Prüfen Sie es: Ein Durchschnitt von 108.208 $ sind 85,8 % des Hochs von 126.080 $. Nicht das Hoch, aber „70 % der Position
            draußen bei 86 % des Hochs“. Im selben Zeitraum zu halten ergab 40.832 $, ein Unterschied von 47.164 $ — und der Unterschied kam
            aus dem <strong>Verfahren, nicht aus der Prognose</strong>. Der erste Verkauf wurde durch einen geschriebenen Score von 65
            ausgelöst, der dritte durch eine geschriebene -20-%-Regel. Beides ließ sich vorher aufschreiben.
          """,
    85: """
            Rechnen Sie auch den Gegenfall. Wäre der Kurs nach dem ersten Verkauf auf 180.000 $ gelaufen, hätte der Verkauf von 0,30 BTC zu
            118.000 $ <strong>18.600 $</strong> entgangenen Gewinn gekostet. Gestaffelter Verkauf lässt bewusst Geld liegen; diese Zahl vorab
            zu akzeptieren ist es, was Ihnen im nächsten Zyklus erlaubt, der Regel zu folgen.
          """,
    86: """3. Stufe 2 · Ausführen: mechanisch, wenn das Signal auslöst""",
    87: """
            Wenn der Plan existiert, ist die Ausführung <strong>Prüfen</strong>, nicht Entscheiden. Suchen Sie sich einen Tag pro Woche,
            schauen Sie auf <a href="/en/peak.html">Überhitzungs-Score</a> und Preis und verkaufen Sie das geschriebene Gewicht, wenn eine
            Bedingung erfüllt ist.
          """,
    88: """Erstens — 30 %, wenn die Hitze beginnt""",
    89: """
            Auslösen bei einem Überhitzungs-Score von 65 oder mehr oder Fear &amp; Greed bei 80 oder mehr. Der Zweck ist,
            <strong>das Kapital zurückzuholen oder einen Teil des Gewinns zu sichern</strong>. Das Gefühl, es könne höher gehen, ist genau
            das Signal dieser Stufe.
          """,
    90: """Zweitens — 30 %, wenn die Hitze extrem ist""",
    91: """
            Überhitzung 80+, MVRV Z 7+ oder Pi Cycle Top löst aus. Die Hochs 2017 und 2021 kamen dem nahe; 2025 nicht. Nehmen Sie an, dass
            manche Zyklen sie nie auslösen, und legen Sie die Gewichte so, dass der Plan auch mit Stufe eins und drei funktioniert.
          """,
    92: """Drittens — 40 %, wenn der Trend bricht""",
    93: """
            Das ist die Stufe, auf die es ankommt. <strong>-20 % vom Hoch</strong> oder ein <strong>Bruch des 50-Wochen-Durchschnitts</strong>
            ist ein Preissignal, kein Indikator. Es kommt spät, aber es kommt auch an einem schwachen Hoch. Zögern Sie hier, reiten die
            letzten 40 % bis -60 % nach unten.
          """,
    94: """Was das Hoch 2025 gelehrt hat""",
    95: """
              Von 126.080 $ am 6. Oktober 2025 auf 40.832 $ am 5. Dezember 2026 sind etwa -68 %. Der Überhitzungs-Score am Hoch lag bei 65 % —
              knapp an der ersten Schwelle und weit von der zweiten.
              <strong>Allein Stufe eins und drei hätten 70 % der Position über 100.000 $ abgestoßen.</strong> Mit nur Zielen von
              150.000·180.000·220.000 wäre überhaupt nichts gefüllt worden. Je schwächer das Indikatorsignal an einem Hoch, desto mehr
              Gewicht tragen die Preisregeln.
            """,
    96: """
            Löst Stufe zwei nie aus, falten Sie sie in Stufe drei: 70 % statt 40 % beim Trendbruch verkaufen. Schreiben Sie diesen Satz in
            den Plan — 2025 war genau dieser Fall.
          """,
    97: """4. Stufe 3 · Danach: was nach dem Verkauf zu tun ist""",
    98: """① Vorab entscheiden, was mit dem Rest geschieht""",
    99: """
            „Die letzten 30 % werden nie verkauft“ oder „bei -40 % 10 % zurückkaufen“. Von Fall zu Fall zu entscheiden führt dazu, dass man
            eine volle Position in den Bärenmarkt trägt oder am Tief verkauft.
          """,
    100: """② Die Wiedereinstiegsbedingungen schreiben""",
    101: """
            Wiedereinstieg ist eine <strong>Bedingung</strong>, kein Preis: Rückeroberung der 200-Wochen-Linie, sechs Monate Seitwärtskurs,
            Überhitzungs-Score 25 oder darunter. Mitten im Abschwung zurückzuspringen wiederholt denselben Verlust.
          """,
    102: """③ Das Bargeld aufteilen""",
    103: """
            Teilen Sie den Erlös in Lebenskosten, Steuer und Wiederanlage. Die koreanische Steuer wird im folgenden Mai gezahlt, halten Sie
            also etwa 20 % des Verkaufs zurück. Wiederanlage über mindestens sechs Monate strecken.
          """,
    104: """④ Die Aufzeichnung führen""",
    105: """
            Stufe, Bedingung, Preis, Größe, Erlös. Notieren Sie auch die Fälle, in denen <strong>eine Bedingung erfüllt war und Sie nicht
            verkauften</strong> — dieser Eintrag macht die nächste Entscheidung schneller.
          """,
    106: """5. Den Erlös wieder arbeiten lassen""",
    107: """
            Der Sinn der Gewinnmitnahme ist nicht, ewig Bargeld zu halten; es ist <strong>Kaufkraft für den nächsten Zyklus</strong>. Am
            Anfang eines Abschwungs wieder einzusteigen verschwendet den Verkauf, also warten Sie auf drei Dinge zusammen:
          """,
    108: """<strong>Preis</strong> — 50 % oder mehr unter dem alten Hoch oder unter dem 200-Wochen-Durchschnitt.""",
    109: """<strong>Zeit</strong> — mindestens sechs Monate vom Hoch; frühere Tiefs kamen 12–14 Monate danach.""",
    110: """<strong>Indikator</strong> — Überhitzungs-Score 25 oder darunter, Fear &amp; Greed 20 oder darunter oder MVRV Z nahe null.""",
    111: """
            Teilen Sie das Bargeld in Drittel. Ein durchgerechnetes Beispiel: 100.000 $ zu 33.333 $ bei 53.000, 46.000 und 38.000 kaufen
            ergibt 0,6289 + 0,7246 + 0,8772 = 2,2307 BTC, einen Durchschnitt von <strong>44.830 $</strong>. Alles-in beim Tief von
            40.832 $ hätte 2,4490 BTC gekauft, in diesem Beispiel gewinnt also alles-in. Aber zu wissen, dass es das Tief war, ist
            Rückblick; der gestaffelte Weg ist der, den man ohne dieses Wissen laufen kann, und wäre der Kurs nie unter 38.000 $ gefallen,
            hätte das erste Drittel immerhin etwas gekauft statt nichts.
          """,
    112: """6. Fünf häufige Fehler""",
    113: """<strong>Nur Zielpreise setzen</strong> — ein Hoch, das nie kommt, heißt, dass nichts verkauft wird.""",
    114: """<strong>Alles auf einmal verkaufen</strong> — zu sehen, wie es weiter steigt, erzeugt Reue und im nächsten Zyklus eine größere Wette.""",
    115: """<strong>Die Steuer aufschieben</strong> — eine Lücke im Mai erzwingt Verkäufe von etwas anderem.""",
    116: """<strong>Sofort wieder einsteigen</strong> — der häufigste Verlustpfad am Anfang eines Abschwungs.""",
    117: """<strong>Keine Aufzeichnung</strong> — derselbe Fehler wiederholt sich in jedem Zyklus.""",
    118: """7. Steuern und gestaffelter Verkauf""",
    119: """
            Gestaffelter Verkauf verteilt die Realisierung über Steuerjahre: Der Freibetrag von 2,5 Mio. Won gilt jedes Jahr, und Einkommen
            wird nicht in einer Stufe gebündelt. Einen Verkauf nur des nächsten Jahres wegen aufzuschieben trägt jedoch Kursrisiko. Lassen
            Sie die Steuer nicht allein den Zeitpunkt bestimmen.
          """,
    120: """
            Bei Auslands-ETFs lassen sich Gewinne und Verluste auf Auslandsvermögen im selben Jahr verrechnen, Gewinner und Verlierer zusammen
            zu glätten kann den steuerpflichtigen Betrag senken. Südkoreas Krypto-Regime soll nach dem Start einen dreijährigen
            Verlustvortrag einführen. Sätze und Termine ändern sich per Gesetz — prüfen Sie den
            <a href="/en/guides/crypto-tax-22-percent-guide.html">22-%-Guide</a> vor dem Verkauf.
          """,
    121: """8. Wann Vorsicht gilt — Grenzen und Ausnahmen""",
    122: """<strong>Das Hoch kann man nicht verkaufen.</strong> Das hebt den Durchschnitt, mehr nicht; eine 50-prozentige Rally nach dem ersten Verkauf erzeugt echte Opportunitätskosten.""",
    123: """<strong>Signale liegen manchmal falsch.</strong> Ein hoher Überhitzungs-Score kann höher gehen, und die -20-%-Regel löst spät aus.""",
    124: """<strong>Manche Zyklen lösen Stufe zwei nie aus.</strong> 2025 war einer. Falten Sie sie schriftlich in Stufe drei.""",
    125: """<strong>Steuerrecht ändert sich.</strong> Startdaten und Sätze bewegen sich mit der Gesetzgebung; mit einer Fachperson bestätigen.""",
    126: """<strong>Verwahrrisiko ist separat.</strong> Ein Verkaufsplan schützt nicht vor einem Börsenausfall, wie FTX-Halter 2022 lernten.""",
    127: """<strong>Emotion schlägt Regeln.</strong> Zeigt die Aufzeichnung, dass Sie den Plan ständig brechen, verkleinern Sie die Gewichte, bis der Plan einer ist, dem Sie folgen können.""",
    128: """9. Häufige Fragen""",
    129: """Was, wenn Stufe zwei nie auslöst?""",
    130: """Falten Sie das Gewicht von Stufe zwei in Stufe drei: 70 % statt 40 % beim Trendbruch verkaufen. Schreiben Sie diesen Satz von Anfang an in den Plan. Das Hoch 2025 war genau dieser Fall — die Überhitzung erreichte 65 %, weit unter der zweiten Schwelle.""",
    131: """Ist gestaffelter Verkauf besser als Halten?""",
    132: """Das hängt vom Zyklus ab. Im Rückgang 2025–2026 ergaben Stufe eins und drei 87.996 $ gegen 40.832 $ beim Halten. Wäre der Kurs nach dem ersten Verkauf auf 180.000 $ gelaufen, hätte derselbe Plan 18.600 $ entgangenen Gewinn gekostet. Gestaffelter Verkauf tauscht die Chance auf das exakte Hoch gegen eine engere Spanne von Ergebnissen.""",
    133: """Wie viel eines Verkaufs sollte ich für die Steuer zurückhalten?""",
    134: """Sobald die koreanische Krypto-Steuer greift, sind es 22 % inklusive lokaler Steuer nach 2,5 Mio. Won Freibetrag; US-gelistete Spot-ETFs liegen bereits bei 22 %. Etwa 20 % des Erlöses zurückzuhalten deckt die meisten Fälle, bei zusammenfließendem anderen Einkommen prüfen Sie es mit einer Fachperson.""",
    135: """Wann sollte ich nach dem Verkauf wieder einsteigen?""",
    136: """Wenn Preis, Zeit und Indikator zusammenpassen: 50 % oder mehr unter dem alten Hoch oder unter dem 200-Wochen-Durchschnitt, mindestens sechs Monate vom Hoch, und ein Überhitzungs-Score von 25 oder darunter. Bargeld in Dritteln einsetzen und bei weiteren Rückgängen aufstocken.""",
    137: """10. Checkliste vor dem Start""",
    138: """Plan""",
    139: """Ziel als Betrag geschrieben, nach Steuern""",
    140: """Position in drei Stufen geteilt""",
    141: """Indikator- und Preistests je Stufe""",
    142: """Auslassen von Stufe zwei in Stufe drei gefaltet""",
    143: """Steuern und Gebühren berechnet""",
    144: """Ausführung""",
    145: """Ein Tag pro Woche zum Prüfen""",
    146: """Das geschriebene Gewicht verkaufen, wenn ein Test auslöst""",
    147: """Regel für die verbleibende Position""",
    148: """Wiedereinstiegsbedingungen geschrieben""",
    149: """Aufzeichnungsblatt bereit""",
    150: """
            <a class="btn btn-sm" href="/en/peak.html">Eigene Stufen simulieren →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Acht öffentliche Strategien im Backtest →</a>
            <a class="btn btn-sm btn-ghost" href="/en/cashflow.html">Cashflow-Rechner nach Steuern →</a>
          """,
    151: """Betreibernotiz — auf unserem Modell neu gerechnet""",
    152: """
              Auf dem Modell dieser Seite neu bewertet ergibt das Hoch vom Oktober 2025 einen Score von 65 (alle sieben Indikatoren). Gegen
              100 im Jahr 2017 und 92 im Jahr 2021 ist das schwer ein Hoch zu nennen, weshalb die Staffelungsregel Preis- und
              Zeitbedingungen mit dem Score verbindet. Am 11. Dezember 2026 sind nur 2 von 7 Indikatoren gefüllt, daher wird der Score nicht
              als Referenzzahl gezeigt.
            """,
    154: """
            <strong>Wichtig</strong> — Dieser Artikel ist ein Verfahrensleitfaden nur zur Information, keine Empfehlung, einen Vermögenswert
            zu kaufen oder zu verkaufen, und keine Anlage- oder Steuerberatung. Die Zahlen sind beispielhaft oder aus öffentlichen
            Aufzeichnungen, keine tatsächlichen Handelsergebnisse. Krypto-Werte können ihren gesamten Wert verlieren; jede Entscheidung und
            ihre Folgen liegen bei Ihnen.
          """,
    156: """
            <a class="related-item" href="/en/guides/halving-cycle-timing.html"><span>GUIDE 18</span><strong>Wie viele Monate vom Halving zum Hoch?</strong></a>
            <a class="related-item" href="/en/guides/bitcoin-mdd-bear-market.html"><span>GUIDE 01</span><strong>Bitcoin-MDD: Drawdown und Erholung</strong></a>
            <a class="related-item" href="/en/guides/crypto-tax-22-percent-guide.html"><span>GUIDE 22</span><strong>Südkoreas 22-%-Krypto-Steuer: Formel und Checkliste</strong></a>
            <a class="related-item" href="/en/guides/mvrv-z-score.html"><span>GUIDE 06</span><strong>MVRV Z-Score: Werte und dieser Zyklus</strong></a>
            <a class="related-item" href="/en/peak.html"><span>TOOL</span><strong>Überhitzungs-Score und Simulator für gestaffelten Verkauf</strong></a>
          """,
    158: """<a href="#stage1">1. Stufe 1 · Planen</a>""",
    159: """<a href="#math">2. Drei Varianten durchgerechnet</a>""",
    160: """<a href="#stage2">3. Stufe 2 · Ausführen</a>""",
    161: """<a href="#stage3">4. Stufe 3 · Danach</a>""",
    162: """<a href="#reinvest">5. Wiedereinstieg</a>""",
    163: """<a href="#mistakes">6. Häufige Fehler</a>""",
    164: """<a href="#tax">7. Steuern</a>""",
    165: """<a href="#limits">8. Grenzen und Ausnahmen</a>""",
    167: """<a href="#checklist">10. Checkliste</a>""",
    168: """Der Simulator wendet Ihre Stufenschwellen auf die Kurse dieses Zyklus an, bevor Sie Geld binden.""",
    169: """<a href="/en/peak.html">Den Simulator öffnen →</a>""",
}
