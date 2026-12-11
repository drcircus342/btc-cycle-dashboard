# -*- coding: utf-8 -*-
"""Bitcoin-MDD /de/guides/bitcoin-mdd-bear-market.html — Deutsch."""

ATTRS = {
    "title": """Bitcoin-MDD: Rückgang vom Hoch und was die Erholung kostet | BT Cycle""",
    "meta:description": """MDD-Formel und Erholungsrechnung mit durchgerechneten Beispielen, alle Bärenmärkte seit 2011 in einer Tabelle, und warum die Rückgänge immer flacher werden.""",
    "meta:og:title": """Bitcoin-MDD — Rückgang vom Hoch und was die Erholung kostet""",
    "meta:og:description": """MDD-Formel und Erholungsrechnung mit durchgerechneten Beispielen, alle Bärenmärkte seit 2011 in einer Tabelle, und warum die Rückgänge immer flacher werden.""",
    "meta:twitter:title": """Bitcoin-MDD — Rückgang vom Hoch und was die Erholung kostet""",
    "meta:twitter:description": """MDD-Formel und Erholungsrechnung mit durchgerechneten Beispielen, alle Bärenmärkte seit 2011 in einer Tabelle, und warum die Rückgänge immer flacher werden.""",
}

LD = {
    "Bitcoin MDD — drawdown from the high, and what recovery takes": """Bitcoin-MDD — Rückgang vom Hoch und was die Erholung kostet""",
    "MDD formula and recovery maths with worked examples, every bear market since 2011 in one table, and why the drawdowns keep getting shallower.":
        """MDD-Formel und Erholungsrechnung mit durchgerechneten Beispielen, alle Bärenmärkte seit 2011 in einer Tabelle, und warum die Rückgänge immer flacher werden.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """Zyklusanalyse""",
    15: """Bitcoin-MDD — Rückgang vom Hoch und was die Erholung kostet""",
    19: """
            Bitcoins MDD (maximaler Drawdown) ist <strong>wie weit der Kurs vom vorigen Hoch bis zum tiefsten Punkt danach fiel</strong>,
            in Prozent. Ein Fall von 100.000 $ auf 30.000 $ ist ein Drawdown von -70 %, und von dort zum alten Hoch zurück braucht es
            +233 %. Dieser Guide legt zuerst die Drawdown-Formel und die Erholungsmathematik mit durchgerechneten Beispielen zum
            Nachrechnen dar und stellt dann jeden bisherigen Bärenmarkt auf dieselbe Basis — ein Drawdown-Vergleich von 2011 bis 2026 in
            einer Tabelle. Zum Schluss folgen die Bedingungen, die Sie anhängen müssen, bevor Sie diese Zahlen als Boden behandeln, und die
            Fälle, in denen sie schlicht brechen.
          """,
    20: """
            <a class="btn btn-sm" href="/en/bottom.html#mdd">Den MDD-Rechner öffnen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/bottom.html#cycles">Die Bärenmarkt-Tabelle ansehen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Den Überhitzungs-Score prüfen →</a>
          """,
    21: """1. Wie MDD berechnet und geprüft wird""",
    22: """MDD ist der <strong>Rückgang vom vorigen Hoch zum tiefsten Preis danach</strong>. Die Formel ist eine Zeile.""",
    23: """MDD (%) = (Tief ÷ Hoch − 1) × 100""",
    24: """In zwei Schritten: Tief durch Hoch teilen, dann 1 abziehen und mit 100 multiplizieren. Drei Beispiele, jeweils mit Rechenschritten zum Nachprüfen.""",
    25: """Drei MDD-Beispiele mit Rechenschritten""",
    28: """Rechenweg""",
    36: """Gegenprobe: 126.080 × (1 − 0,676) = 40.850, achtzehn Dollar neben dem Tief in der Tabelle — Rundung.""",
    37: """
            Ein Tag mit -5 % und ein MDD von -68 % sind völlig verschiedene Dinge: Das erste ist die Bewegung eines Tages, das zweite
            <em>der schlimmste Verlust jedes Käufers am Hoch</em>. Auch zwei gleich tiefe Rückgänge sind verschiedene Erfahrungen: Der
            Crash vom Mai 2021 erholte sich in Wochen, der aktuelle läuft seit über 400 Tagen. Darum sollte ein MDD-Wert immer
            <strong>mit seiner Dauer</strong> genannt werden.
          """,
    38: """
            Ein Vorbehalt zählt: Ein MDD ist erst endgültig, <strong>wenn das Tief bestätigt ist</strong>. Die heute berechenbaren -67,6 %
            sind der bisherige Drawdown; ein tieferer Kurs nächste Woche macht daraus -70 % oder -75 %. Deshalb rechnet das Dashboard dieser
            Seite die Zeile des laufenden Zyklus — Tief, Drawdown und Tage — live neu, statt eine feste Zahl zu drucken.
          """,
    39: """2. Die Erholung ist asymmetrisch""",
    40: """
            Der Gewinn, der einen Verlust aufhebt, ist nicht gleich dem Verlust. Ein Fall von 50 % wird nicht durch +50 % repariert; es
            braucht <strong>+100 %</strong>. Die Formel:
          """,
    41: """Nötiger Gewinn (%) = (Hoch ÷ Tief − 1) × 100""",
    42: """Nötiger Gewinn zur Erholung je Drawdown-Tiefe""",
    43: """Drawdown""",
    44: """Verbleibender Preis""",
    45: """Gewinn zur Erholung""",
    46: """Fall""",
    47: """70 % des Hochs""",
    48: """50 % des Hochs""",
    49: """32,4 % des Hochs""",
    50: """2025–2026 (laufend)""",
    51: """22,4 % des Hochs""",
    52: """15,8 % des Hochs""",
    53: """13,1 % des Hochs""",
    54: """6,4 % des Hochs""",
    55: """Rechnung: 1 ÷ (1 − Drawdown) − 1. Beispiel 1 ÷ 0,224 − 1 = 3,459, also +345,9 %.""",
    56: """
            Diese Asymmetrie ist der praktische Punkt. Von -68 % auf -84 % sind etwa 17 Prozentpunkte tiefer, doch der nötige Gewinn steigt
            von +209 % auf +534 % — etwa zweieinhalbmal. Darum ist „es muss ja nur wieder auf null“ spät im Bärenmarkt ein gefährlicher
            Gedanke. Andererseits sind +209 % von hier für Bitcoins eigene Geschichte nicht außergewöhnlich: Nach dem Tief 2022 lief der
            Kurs +346 %. Vom Hoch bis dahin vergingen 847 Tage — das ist der Teil, den man vergisst.
          """,
    57: """3. Jeder Bitcoin-Bärenmarkt auf einer Basis""",
    58: """
            Die großen Rückgänge, vom Intraday-Hoch zum Intraday-Tief, sehen so aus. Die Zahlen unterscheiden sich leicht je Börse und
            Datenanbieter; hier stehen die breit zitierten repräsentativen Werte. Die Erholungsspalte zählt Tage vom Tief bis zum erneuten
            Überschreiten des alten Hochs.
          """,
    59: """Hoch, Tief, maximaler Drawdown, Dauer und Erholung früherer Bitcoin-Bärenmärkte""",
    64: """Hoch → Tief""",
    65: """Tief → altes Hoch""",
    66: """Etwa 160 Tage""",
    67: """406 Tage""",
    68: """Etwa 771 Tage""",
    69: """363 Tage""",
    70: """Etwa 717 Tage""",
    71: """376 Tage""",
    72: """Etwa 471 Tage""",
    73: """2025–heute""",
    74: """40.832 $ (bisher)""",
    75: """-67,6 % (bisher)""",
    76: """425 Tage (bisher)""",
    77: """Nicht erholt""",
    78: """Intraday-Hoch und -Tief. Auf Tagesschlussbasis ist der Drawdown 1–3 Prozentpunkte kleiner. Die Erholung von 2011 fehlt, weil die Börsendaten dieser Zeit lückenhaft sind.""",
    79: """Drei Muster fallen auf.""",
    80: """<strong>Jeder Drawdown war flacher als der vorige.</strong> -93,6 % → -86,9 % → -84,2 % → -77,6 % → -67,6 % (laufend). Mit wachsender Marktkapitalisierung und breiterer Halterbasis fiel der Anteil des Marktes, der auf einmal kollabieren kann.""",
    81: """<strong>Die Dauer änderte sich kaum.</strong> Alle drei großen Rückgänge seit 2013 bodeten 360–410 Tage nach dem Hoch. Dieser Zyklus bodete 425 Tage nach dem Hoch, außerhalb dieses Fensters.""",
    82: """<strong>Die Erholung dauerte länger.</strong> Zum alten Hoch zurück brauchte es vom Hoch 2015 etwa 1.177 Tage, nach 2018 1.080 und nach 2022 847. Boden und Erholung sind getrennte Probleme.""",
    83: """4. Warum die Drawdowns immer flacher werden""",
    84: """
            Der erste Grund ist die <strong>Marktgröße</strong>. Bitcoins Marktkapitalisierung lag 2014 bei wenigen Milliarden Dollar; heute
            handelt es nahe einer Billion. Eine Milliarde im Jahr 2014 zu verkaufen bedeutete, einen großen Teil des ganzen Marktes zu
            absorbieren; heute ist es ein Bruchteil eines Tagesumsatzes, derselbe Prozentanteil abfließenden Geldes bewegt den Preis also
            viel weniger.
          """,
    85: """
            Der zweite ist, <strong>wer hält</strong>. Bis zum Zyklus 2017 war der Markt überwiegend Privatanleger. Heute gehören ETFs,
            Institutionen und Pensionsgelder zur Basis, und sie reduzieren Positionsgrößen, statt in einer Panik alles abzustoßen. Das
            glättet den Rückgang — und dämpft auch den Rückprall. Das Hoch-Multiple über dem Halving-Preis lag 2024–2025 bei etwa 2×,
            gegenüber 8× bis 94× in früheren Zyklen.
          """,
    86: """
            Der dritte ist der <strong>Hebel</strong>. Mit wachsenden Futures und Optionen wurden Crashes kürzer und tiefer, aber auch
            schneller liquidiert und umgekehrt. Der Ausverkauf am 21. November 2026 drückte den Preis binnen eines Tages um fast 10.000 $,
            dann schloss er weit über dem Tief. Diesen Intraday-Wert als Jahres-MDD zu lesen, überschätzt den Rückgang für jeden, der nicht
            zwangsausgestiegen wurde.
          """,
    87: """5. Dieser Zyklus in Zahlen""",
    88: """Die Geschichte dieses Zyklus: flacher, aber länger""",
    89: """
              Vom Hoch am 6. Oktober 2025 (126.080 $) bis zum Tief am 21. November 2026 (55.149 $) vergingen <strong>411 Tage</strong> —
              länger als die 406 Tage von 2013–2015 und der <strong>längste Rückgang der Geschichte</strong>. Der Drawdown zu diesem
              Zeitpunkt war 55.149 ÷ 126.080 − 1 = <strong>-56,3 %</strong>, flacher als die -87 %, -84 % und -78 % der drei früheren
              Zyklen. Im Dezember fiel der Kurs weiter auf 40.832 $ am 5. Dezember, was den Drawdown auf <strong>-67,6 %</strong> und die
              verstrichene Zeit auf <strong>425 Tage</strong> ausdehnte.
            """,
    90: """
            Gemessen an früheren Bärenmärkten beträgt der aktuelle Drawdown 67,6 ÷ 77,6 = <strong>87,1 %</strong> von 2021–2022, 80,3 %
            von 2017–2018, 77,8 % von 2013–2015 und 72,2 % von 2011. Mit einem Maßstab von 80–90 % ist das „acht bis neun Zehntel des
            Rückgangs des letzten Zyklus, im Preis“. In der Zeit liegt es bereits über 100 % (425 ÷ 376 = 113 %).
          """,
    91: """
            Kurz: <strong>flach im Preis, lang in der Zeit</strong>. Die drei früheren Tiefs kamen „tief, bei etwa 400 Tagen“; dieses kommt
            „flach, bei 425 Tagen“. Niemand weiß, welche Form das nächste Tief hat, aber ein Plan, der auf -80 % wartet, weil die Tabelle es
            sagt, tut in einem Zyklus nichts, in dem -80 % nie gedruckt werden. Umgekehrt ist es genauso teuer.
          """,
    92: """6. Drei Wege, MDD zur Bodenbeurteilung zu nutzen""",
    93: """① Den absoluten Drawdown ansehen""",
    94: """
            Frühere Tiefs bildeten sich meist zwischen -75 % und -87 %. Danach sind -68 % „weit unten, aber noch nicht in der historischen
            Bodenzone“. Werden Drawdowns strukturell flacher, wird dieser Maßstab mit jedem Zyklus konservativer — nutzen Sie ihn als Grenze,
            nicht als Kaufsignal.
          """,
    95: """② Mit dem vorigen Zyklus vergleichen""",
    96: """
            Fragen Sie, welcher Anteil des Rückgangs des letzten Bärenmarkts schon geliefert ist: 87,1 %, aus der Rechnung oben. Die Stärke
            ist, dass der Maßstab mit dem Markt wandert; die Schwäche, dass er die Tiefe des vorigen Zyklus als richtige Referenz annimmt.
            2018 als Referenz hätte 2022 acht Prozentpunkte zu früh mit dem Kaufen begonnen.
          """,
    97: """③ Die Zeitachse hinzufügen""",
    98: """
            Tiefe allein sagt „noch nicht tief genug“. Tiefe plus Zeit sagt etwas anderes: Über 400 Tage vom Hoch ist der äußere Rand des
            Fensters, in dem frühere Tiefs entstanden. Fügen Sie die <strong>Geschwindigkeit neuer Tiefs</strong> hinzu. Wurde das Tief vom
            21. November am 5. Dezember erneut gebrochen, ist der Rückgang nicht beendet. Zwei oder drei Wochen ohne neues Tief bei
            schrumpfendem Volumen sind die Bestätigung allein über den Preis.
          """,
    99: """
            Ein durchgerechneter Plan: 10 Mio. Won in 400/300/300 teilen und drei Bedingungen notieren — ① Drawdown -70 % (etwa 37.800 $),
            ② vier oder mehr Wochen unter dem 200-Wochen-Durchschnitt, ③ Fear &amp; Greed bei 10 oder darunter über zehn Tage. Bleibt der
            Kurs bei -68 % stehen, lassen ② und ③ Sie handeln; fällt er auf -80 %, greift ① zuerst. Lassen Sie nie eine Bedingung die ganze
            Position tragen.
          """,
    100: """7. Wann Vorsicht gilt — Grenzen und Ausnahmen""",
    101: """<strong>Er ändert sich, bis das Tief da ist.</strong> Die heutigen -67,6 % sind Fortschritt, kein Urteil. Ein Artikel, der sie als „den Boden“ zitiert, ist in einem Monat falsch.""",
    102: """<strong>Das Referenzhoch ändert die Antwort.</strong> Intraday gegen Schluss und die eine oder andere Börse verschieben MDD um 1–3 Prozentpunkte. Derselbe Tag kann auf Coinbase -67,6 % und anderswo -69 % sein.""",
    103: """<strong>Börsenausfälle stecken nicht in der Zahl.</strong> Beim FTX-Kollaps 2022 war der Kurs-Drawdown -77 %, doch wer auf der Börse hielt, verlor -100 %. Ein Kursindikator misst kein Verwahrrisiko.""",
    104: """<strong>Er überträgt sich nicht.</strong> Bitcoins Zyklusmuster auf Altcoins oder Einzelaktien anzuwenden erzeugt Fehler; Altcoins fallen regelmäßig zwei- bis dreimal tiefer.""",
    105: """<strong>Es ist ein Spot-Maß.</strong> Ein 3×-Produkt wird bei -33 % liquidiert, eine Zone von -30 % ist für es also kein überlebbarer Einstieg.""",
    106: """<strong>Er enthält keine Zukunft.</strong> MDD misst die Tiefe der Vergangenheit; über das nächste Tief sagt er nichts.""",
    107: """8. Häufige Fragen""",
    108: """Heißt ein MDD von -68 %, dass wir am Boden sind?""",
    109: """Nein. Ein MDD wird erst endgültig, wenn das Tief bestätigt ist, und der heutige Wert läuft noch. Frühere Tiefs bildeten sich bei -75 % bis -87 %, aber wenn Drawdowns strukturell flacher werden, ist keine Garantie, dass diese Spanne sich wiederholt. Eine Bodenaussage braucht Drawdown, Dauer und On-Chain-Werte zusammen.""",
    110: """Intraday-Tiefs oder Tagesschlusskurse?""",
    111: """Schlusskurse sind für Aussagen stabiler, Intraday-Tiefs besser für Risiko. Schlusskurse filtern Tagesdochte, Intraday-Werte zeigen, wo Liquidationen tatsächlich stattfanden. Beides zu nennen — „intraday -65 %, Schluss -63 %“ — führt am wenigsten in die Irre.""",
    112: """Wenn der Kurs 50 % fällt, wie viel braucht es zur Erholung?""",
    113: """+100 %. Aus 100 $ werden 50 $, es muss sich also verdoppeln. -67,6 % braucht +209 %, -84,2 % braucht +534 % und -93,6 % braucht +1.461 %. Der nötige Gewinn beschleunigt sich mit der Tiefe.""",
    114: """Wenn die Drawdowns weiter schrumpfen, kommt -80 % je wieder?""",
    115: """Für diese Sicht gibt es Argumente, aber keine Garantie. Vier aufeinanderfolgend flachere Drawdowns sind ein Fakt; Regulierung, ein großer Börsenausfall oder ein Makro-Schock können die Struktur in einem Zug ändern. Hebel auf der Annahme zu dimensionieren, -80 % könne nicht passieren, ist die gefährlichste Nutzung dieser Tabelle.""",
    116: """9. Was Sie jetzt prüfen""",
    117: """
            MDD ist eine Linse. Viel sicherer ist, zu sehen, was der
            <a href="/en/guides/200-week-moving-average.html">200-Wochen-Durchschnitt</a>, der
            <a href="/en/guides/mvrv-z-score.html">MVRV Z-Score</a>, das
            <a href="/en/guides/puell-multiple.html">Puell Multiple</a> und der
            <a href="/en/guides/fear-greed-index.html">Fear-&-Greed-Index</a> im selben Moment sagen. Der
            <a href="/en/bottom.html#bottom-score">Bodenähnlichkeits-Score</a> des Dashboards stellt diese Indikatoren auf einen Bildschirm.
          """,
    118: """
            <a class="btn btn-sm" href="/en/bottom.html#mdd">Eigenes Hoch und aktuellen Kurs eingeben →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Überhitzungs-Score und gestaffelter Verkauf →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Acht öffentliche Strategien im Backtest →</a>
          """,
    119: """
            Nutzen Sie die Tabelle oben bitte nicht als Bodenprognose. Vergangene Drawdowns geben eine <strong>Referenzspanne</strong>, keinen
            Haltepunkt. Legen Sie zuerst gestaffelten Kauf, Bargeldquote und Verlusttoleranz fest, dann nutzen Sie Indikatoren als begleitende
            Prüfung.
          """,
    120: """Betreibernotiz — was wir selbst gerechnet haben""",
    121: """
              Diese Seite misst Drawdowns auf Intraday-Hochs und -Tiefs. Mit dem Tief vom 5. Dezember 2026 von 40.832 $ ist der Drawdown
              -67,6 %; mit dem Kurs vom 11. Dezember von 47.010 $ neu gerechnet sind es -62,7 %. Auf Tagesschlussbasis über dasselbe Fenster
              fällt er 1–2 Prozentpunkte kleiner aus (etwa -53 % bei Schlusskursen vom 22. November gegen -56,3 % intraday). Prüfen Sie
              diesen Unterschied, bevor Sie unsere Zahlen mit einer anderen Seite vergleichen.
            """,
}

PAGE.update({
    123: """
            <strong>Wichtig</strong> — Dieser Artikel ist eine Analyse nur zur Information, keine Empfehlung, einen Vermögenswert zu kaufen
            oder zu verkaufen. Die Zahlen stammen aus öffentlichen Quellen und können von laufenden Kursen abweichen. Krypto-Werte können
            ihren gesamten Wert verlieren; jede Entscheidung und ihre Folgen liegen bei Ihnen.
          """,
    125: """
            <a class="related-item" href="/en/guides/200-week-moving-average.html"><span>GUIDE 07</span><strong>Der 200-Wochen-Durchschnitt: Brüche, Multiples und Mayer</strong></a>
            <a class="related-item" href="/en/guides/halving-cycle-timing.html"><span>GUIDE 18</span><strong>Wie viele Monate vom Halving zum Zyklus-Hoch?</strong></a>
            <a class="related-item" href="/en/guides/dca-vs-dip-buying.html"><span>GUIDE 20</span><strong>DCA oder im Crash kaufen: 624 Wochen Daten</strong></a>
            <a class="related-item" href="/en/guides/profit-taking-playbook.html"><span>GUIDE 19</span><strong>Gewinnmitnahme in drei Stufen</strong></a>
            <a class="related-item" href="/en/bottom.html#mdd"><span>TOOL</span><strong>Eigenes Szenario im MDD-Rechner durchspielen</strong></a>
          """,
    127: """<a href="#definition">1. Berechnung und Prüfung</a>""",
    128: """<a href="#recovery">2. Die Erholung ist asymmetrisch</a>""",
    129: """<a href="#history">3. Frühere Bärenmärkte</a>""",
    130: """<a href="#why-shallow">4. Warum die Drawdowns schrumpfen</a>""",
    131: """<a href="#this-cycle">5. Dieser Zyklus in Zahlen</a>""",
    132: """<a href="#how-to-use">6. MDD nutzen</a>""",
    133: """<a href="#limits">7. Grenzen und Ausnahmen</a>""",
    135: """<a href="#checklist">9. Was jetzt zu prüfen ist</a>""",
    136: """Geben Sie ein Hoch und den aktuellen Kurs ein, um Drawdown und nötigen Erholungsgewinn zu erhalten.""",
    137: """<a href="/en/bottom.html#mdd">Den MDD-Rechner öffnen →</a>""",
})
