# -*- coding: utf-8 -*-
"""MVRV Z-Score /de/guides/mvrv-z-score.html — Deutsch."""

ATTRS = {
    "title": """MVRV Z-Score: Formel, Werte und dieser Zyklus | BT Cycle""",
    "meta:description": """Der MVRV Z-Score ist Marktkapitalisierung minus realisierte Kapitalisierung geteilt durch deren Standardabweichung. Was 0, 2–3 und 3 im Dashboard bedeuten und warum der Höchstwert von 10,7 auf 3,4 fiel.""",
    "meta:og:title": """MVRV Z-Score: wie er berechnet und wie er gelesen wird""",
    "meta:og:description": """Der MVRV Z-Score ist Marktkapitalisierung minus realisierte Kapitalisierung geteilt durch deren Standardabweichung. Was 0 und 7 bedeutet haben und warum der Höchstwert von 10,7 auf 3,4 fiel.""",
    "meta:twitter:title": """MVRV Z-Score: wie er berechnet und wie er gelesen wird""",
    "meta:twitter:description": """Der MVRV Z-Score ist Marktkapitalisierung minus realisierte Kapitalisierung geteilt durch deren Standardabweichung. Was 0 und 7 bedeutet haben und warum der Höchstwert von 10,7 auf 3,4 fiel.""",
}

LD = {
    "MVRV Z-Score: how it is calculated, and how to read it": """MVRV Z-Score: wie er berechnet und wie er gelesen wird""",
    "MVRV Z-Score is market cap minus realized cap over its standard deviation. What 0, 2–3 and 3 mean on the dashboard, and why the peak reading fell from 10.7 to 3.4.":
        """Der MVRV Z-Score ist Marktkapitalisierung minus realisierte Kapitalisierung geteilt durch deren Standardabweichung. Was 0, 2–3 und 3 im Dashboard bedeuten und warum der Höchstwert von 10,7 auf 3,4 fiel.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """On-Chain-Indikator""",
    15: """MVRV Z-Score: wie er berechnet und wie er gelesen wird""",
    19: """
            Der MVRV Z-Score ist <strong>(Marktkapitalisierung − realisierte Kapitalisierung) ÷ Standardabweichung der Marktkapitalisierung</strong>.
            Unter 0 liegt der ganze Markt unter seinen Einstandskosten; bei 2–3 wurde gestaffelter Verkauf erwogen, und 3+ ist die starke
            Überhitzungszone, die an früheren Bullenmarkt-Hochs zu sehen war. Die Arithmetik ist einfach; bei der Deutung geht es schief.
            Der häufigste Fehler ist, „unter 0 heißt Boden“ auf einen Zyklus anzuwenden, der nie dort ankam. Dieser Guide behandelt die
            Berechnung, die historischen Werte und warum das Top-Signal schwächer geworden ist.
          """,
    20: """
            <a class="btn btn-sm" href="/en/bottom.html#bottom-score">Die aktuellen Werte ansehen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Den Überhitzungs-Score öffnen →</a>
          """,
    21: """1. Was er misst: zwei Preise""",
    22: """
            Jeder Bitcoin wurde zuletzt an einem bestimmten Datum on-chain bewegt. Die Preise aller Coins an diesen Daten summiert ergeben
            die <strong>realisierte Kapitalisierung</strong>. Die <strong>Marktkapitalisierung</strong>, die Zahl aus den Nachrichten,
            bewertet jeden Coin zum heutigen Kurs. Die Differenz zwischen beiden ist der unrealisierte Gewinn oder Verlust, den der Markt
            als Ganzes mit sich trägt.
          """,
    23: """
            Liegt die Marktkapitalisierung über der realisierten, ist der durchschnittliche Halter im Gewinn; liegt sie darunter, ist er im Minus.
            Teilt man die Lücke durch die realisierte Kapitalisierung, erhält man das MVRV-Verhältnis; teilt man sie durch die
            Standardabweichung der Marktkapitalisierung, den Z-Score. Die Standardabweichung sorgt dafür, dass der Wert vergleichbar bleibt,
            während der Markt wächst. Eine Lücke von 500 Mio. $ im Jahr 2013 und im Jahr 2026 sind völlig verschiedene Ereignisse; die
            Division durch die Standardabweichung bringt sie auf eine Skala.
          """,
    24: """2. Die Formel und was die Zahl sagt""",
    25: """MVRV Z-Score = (Marktkapitalisierung − realisierte Kapitalisierung) ÷ Standardabweichung der Marktkapitalisierung""",
    26: """
            Ein hoher Wert bedeutet, dass der unrealisierte Gewinn des Marktes ungewöhnlich groß ist gegenüber seiner normalen Streuung;
            ein niedriger, dass unrealisierte Verluste ungewöhnlich sind. Zwei Linien werden seit Jahren praktisch verwendet.
          """,
    27: """Die drei Linien, die das Dashboard nutzt""",
    28: """
              <strong>0 und darunter</strong> — unterbewertet / Bodenzone. Marktkapitalisierung unter der realisierten, der durchschnittliche
              Halter im Minus. Gesehen an den Tiefs 2015, 2018, März 2020 und 2022.<br>
              <strong>2–3</strong> — gestaffelten Verkauf erwägen; hier stand der Markt in der Spätphase früherer Bullenmärkte oft.<br>
              <strong>3 und mehr</strong> — starke Überhitzung. Dezember 2024 (3,4) und das Hoch im Oktober 2025 (3,9) lagen hier.
            """,
    29: """
              Die feste 7 stammt aus der Zeit, als die Hochs 2013 und 2017 über 7 lagen. Dieser Zyklus toppte bei 3–4, deshalb nutzt das
              Dashboard (<a href="/en/peak.html">Top-Seite</a>) 0, 2–3 und 3 als Grenzen und vergleicht sie mit der Historie.
            """,
    30: """
            Entscheidend ist, dass diese Linien keine Regeln des Marktes sind, sondern <em>Zusammenfassungen früherer Beobachtung</em>.
            Anbieter berechnen die realisierte Kapitalisierung etwas anders und wählen andere Fenster für die Standardabweichung, derselbe
            Tag kann also auf zwei Seiten unterschiedlich stehen. Deshalb präsentiert das Dashboard hier nie einen Wert als die Antwort und
            nutzt ihn zur Richtungsbestätigung zusammen mit anderen Indikatoren.
          """,
    31: """3. Werte über frühere Zyklen""",
    32: """
            Aus öffentlichen On-Chain-Daten zusammengestellt sieht das Muster so aus. Die Werte unterscheiden sich je Methode, daher sind
            repräsentative Zahlen und Spannen angegeben.
          """,
    33: """MVRV-Z-Score-Hochs und -Tiefs je Bitcoin-Zyklus""",
    35: """Hoch im Bullenmarkt""",
    36: """Tief im Bärenmarkt""",
    38: """Etwa -0,6""",
    39: """Wenige Börsen; grobe Daten""",
    40: """Etwa 10 (2013)""",
    41: """Als „7+ = Top“ gängig wurde""",
    42: """Etwa 10 (2017)""",
    43: """Der Höchstwert des Indikators fast gleich dem Kurshoch""",
    44: """Etwa 7 (Februar 2021)""",
    45: """Der Indikator toppte neun Monate vor dem Kurs""",
    46: """2024–heute""",
    47: """3,4–3,9 (Dez. 2024, Okt. 2025)""",
    48: """Nie unter 0""",
    49: """Nur 3–4 selbst am Kurshoch""",
    50: """Werte unterscheiden sich je Anbieter und je Fenster der Standardabweichung. Ein Zehntel hin oder her ist normal.""",
    51: """Aus der Tabelle folgt zweierlei.""",
    52: """<strong>Das Bodensignal funktionierte wiederholt.</strong> Alle vier großen Tiefs von 2015 bis 2022 brachten den Wert unter 0, nur Tage vom Kurstief entfernt.""",
    53: """<strong>Das Top-Signal wurde in jedem Zyklus schwächer.</strong> 10,7 (2013) → 10,1 (2017) → 7,2 (Februar 2021) → 3,4–3,9 (Dezember 2024 und Oktober 2025).""",
    54: """4. Was sich in diesem Zyklus geändert hat""",
    55: """
            Der Zyklus 2021 warnte schon. Der Wert toppte im Februar 2021, während der Kurs im November toppte. Wer „über 7 verkaufen“
            folgte, verkaufte im Februar und verpasste neun Monate Gewinn. 2024–2026 ist die Neigung noch klarer: 3,4 im Dezember 2024 war
            das Hoch des Zyklus, und der Wert am Kurshoch im Oktober 2025 lag darunter.
          """,
    56: """
            Der Grund ist, dass die realisierte Kapitalisierung ihren Charakter geändert hat. Coins, die über Spot-ETFs und institutionelle
            Verwahrung gehalten werden, bewegen sich lange nicht. Die realisierte Kapitalisierung fixiert sie zum damaligen Kurs, also wächst
            mit steigendem Kurs die Marktkapitalisierung, während die realisierte langsam folgt. In diesem Zyklus war diese langsam folgende
            Größe bereits enorm, derselbe Kursanstieg erzeugte also eine kleinere Lücke gegenüber der Standardabweichung.
            <strong>Der Indikator ist nicht kaputt; die Struktur dessen, was er misst, hat sich geändert.</strong>
          """,
    57: """Die Merkwürdigkeit dieses Rückgangs""",
    58: """
              Durch den Rückgang nach dem Hoch vom Oktober 2025 ging der Z-Score nie unter 0. Selbst rund um das Tief 2026 nennen die
              meisten Analysen eine kleine positive Zahl. Da alle vier früheren Tiefs unter 0 gingen, <strong>hat eine Strategie „warte auf
              unter 0“ in diesem Zyklus vielleicht nie einen Kaufpunkt gegeben.</strong> Genau deshalb muss der Wert relativ genutzt werden,
              nicht als absolute Linie.
            """,
    59: """5. Vier Wege, ihn praktisch zu nutzen""",
    60: """① Die Richtung beobachten, nicht das Band""",
    61: """
            Ob der Wert nahe 0, 3 oder 5 liegt, ist weniger wichtig als die Frage, ob er über die letzten Monate gestiegen oder gefallen ist.
            Ein fallender Wert bei steigendem Kurs erschien oft nahe Hochs und liest sich als nachlassender Auftrieb.
          """,
    62: """② Gegen die Linie des realisierten Preises lesen""",
    63: """
            Realisierte Kapitalisierung geteilt durch den Umlauf ist der <strong>realisierte Preis</strong> — die durchschnittlichen
            Einstandskosten des Marktes. Ob der Kurs über oder unter dieser Linie liegt, ist oft intuitiver als der Z-Score, weil es der Punkt
            ist, an dem der durchschnittliche Halter vom Gewinn in den Verlust dreht.
          """,
    64: """③ Die Zeitachse hinzufügen""",
    65: """
            Phasen unter 0 dauerten von einer Woche bis zu mehreren Monaten. Schließen Sie nicht aus einem oder zwei Tagen; prüfen Sie, ob der
            Wert mehrere Tage oder Wochen hält.
          """,
    66: """④ Mit unabhängigen Indikatoren gegenprüfen""",
    67: """
            Prüfen Sie, ob Indikatoren mit völlig anderer Arithmetik — das
            <a href="/en/guides/puell-multiple.html">Puell Multiple</a>,
            <a href="/en/guides/pi-cycle-bottom.html">Pi Cycle Bottom</a>, der
            <a href="/en/guides/200-week-moving-average.html">200-Wochen-Durchschnitt</a> — in dieselbe Richtung zeigen. Die Wahrscheinlichkeit
            verbessert sich nur, wenn Indikatoren mit unterschiedlicher Logik gemeinsam auslösen.
          """,
    68: """6. Grenzen, die Sie kennen müssen""",
    69: """<strong>Werte unterscheiden sich je Anbieter.</strong> Die realisierte Kapitalisierung wird aus UTXOs berechnet, und wie verlorene oder sehr alte Coins behandelt werden, ändert das Ergebnis.""",
    70: """<strong>Die Stichprobe ist klein.</strong> „Boden unter 0“ sind vier oder fünf nicht unabhängige Beobachtungen. Eine Tendenz, keine Wahrscheinlichkeit.""",
    71: """<strong>Transfers innerhalb von Börsen sind unsichtbar.</strong> Handelsgeschäfte, die nie on-chain wandern, ändern den realisierten Preis nicht. Auch Derivate liegen außerhalb der Kennzahl.""",
    72: """<strong>Er enthält keine Zukunft.</strong> Nichts garantiert, dass ein niedriger Wert nicht noch tiefer geht.""",
    73: """<strong>Er hinkt hinterher.</strong> Das Bodensignal kommt tendenziell mit dem Tief, wird aber meist erst bestätigt, wenn die Erholung begonnen hat.""",
    74: """7. Die Reihenfolge, in der man ihn prüft""",
    75: """
            Schließen Sie nicht aus einer Zahl. ① In welchem Band liegt der Z-Score, ② wohin hat er sich über drei Monate bewegt,
            ③ liegt der Kurs über oder unter der Linie des realisierten Preises, ④ erzählen Puell, die 200-Wochen-Linie und der Drawdown
            dieselbe Geschichte — und schreiben Sie es dann im <a href="/en/bottom.html#bottom-score">Bodenähnlichkeits-Score</a> auf.
            Diese Reihenfolge verringert Fehler.
          """,
    76: """
            Der eigentliche Nutzen des Indikators ist nicht, den Boden zu treffen, sondern <strong>den Zustand des Marktes ohne Übertreibung
            zu beschreiben</strong>. Aus dieser Beschreibung legen Sie Betrag und Gewicht fest, die Sie wirklich tragen können.
          """,
    77: """
            <strong>Wichtig</strong> — Dieser Artikel ist eine Analyse nur zur Information und keine Empfehlung, einen Vermögenswert zu kaufen
            oder zu verkaufen. MVRV-Z-Score-Werte unterscheiden sich je Anbieter und Methode; die Zahlen hier sind Referenzwerte aus
            öffentlichen Quellen. Krypto-Werte können ihren gesamten Wert verlieren; jede Entscheidung liegt bei Ihnen.
          """,
    80: """
            <a class="related-item" href="/en/guides/puell-multiple.html"><span>GUIDE 03</span><strong>Das Puell Multiple: Miner-Erlöse und die Kapitulationszone</strong></a>
            <a class="related-item" href="/en/guides/200-week-moving-average.html"><span>GUIDE 07</span><strong>Der 200-Wochen-Durchschnitt von Bitcoin, richtig gelesen</strong></a>
            <a class="related-item" href="/en/guides/exchange-reserve-lth.html"><span>GUIDE 13</span><strong>Börsenreserven und der Bestand langfristiger Halter</strong></a>
          """,
    82: """<a href="#what">1. Was er misst: zwei Preise</a>""",
    83: """<a href="#formula">2. Die Formel und was die Zahl sagt</a>""",
    84: """<a href="#history">3. Werte über frühere Zyklen</a>""",
    85: """<a href="#this-cycle">4. Was sich in diesem Zyklus änderte</a>""",
    86: """<a href="#how-to-use">5. Vier Wege der Praxis</a>""",
    87: """<a href="#limits">6. Grenzen</a>""",
    88: """<a href="#checklist">7. Die Reihenfolge der Prüfung</a>""",
    89: """MVRV steht in der Boden-Checkliste neben Drawdown, Puell und der 200-Wochen-Linie.""",
    90: """<a href="/en/bottom.html#bottom-score">Den Ähnlichkeits-Score öffnen →</a>""",
}
