# -*- coding: utf-8 -*-
"""Pi Cycle Bottom /de/guides/pi-cycle-bottom.html — Deutsch."""

ATTRS = {
    "title": """Pi Cycle Bottom: 150-Tage-EMA und 471-Tage-SMA | BT Cycle""",
    "meta:description": """Das Pi Cycle Bottom löst aus, wenn der 150-Tage-EMA unter 0,745 des 471-Tage-SMA fällt — die drei bisherigen Signale, das Overfitting und der Verzug dahinter.""",
    "meta:og:title": """Der Pi Cycle Bottom: wie er berechnet wird und wo er versagt""",
    "meta:og:description": """Das Pi Cycle Bottom löst aus, wenn der 150-Tage-EMA unter 0,745 des 471-Tage-SMA fällt — die drei bisherigen Signale, das Overfitting und der Verzug dahinter.""",
    "meta:twitter:title": """Der Pi Cycle Bottom: wie er berechnet wird und wo er versagt""",
    "meta:twitter:description": """Das Pi Cycle Bottom löst aus, wenn der 150-Tage-EMA unter 0,745 des 471-Tage-SMA fällt — die drei bisherigen Signale, das Overfitting und der Verzug dahinter.""",
}

LD = {
    "The Pi Cycle Bottom: how it is calculated, and where it fails": """Der Pi Cycle Bottom: wie er berechnet wird und wo er versagt""",
    "The Pi Cycle Bottom fires when the 150-day EMA falls below 0.745 of the 471-day SMA - the three past signals, and the overfitting and lag behind it.":
        """Das Pi Cycle Bottom löst aus, wenn der 150-Tage-EMA unter 0,745 des 471-Tage-SMA fällt — die drei bisherigen Signale, das Overfitting und der Verzug dahinter.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """Zyklusindikator""",
    15: """Der Pi Cycle Bottom: wie er berechnet wird und wo er versagt""",
    19: """
            Der Pi Cycle Bottom behandelt einen <strong>150-Tage-EMA, der unter 0,745 × den 471-Tage-SMA fällt</strong>, als Bodensignal.
            Der Name kommt von 471 ÷ 150 ≈ 3,14; der Faktor 0,745 wurde rückwärts so bestimmt, dass die Linie frühere Tiefs berührte.
            Dieser Guide legt genau dar, was der Indikator berechnet — und was nicht.
          """,
    20: """
            <a class="btn btn-sm" href="/en/bottom.html#bottom-score">Im Bodenähnlichkeits-Score prüfen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/puell-multiple.html">Den Puell-Multiple-Guide lesen →</a>
          """,
    21: """1. Vom Pi Cycle Top zum Bottom""",
    22: """
            2019 veröffentlichte der Analyst Philip Swift den <strong>Pi Cycle Top</strong>, um Bitcoins Hochs zu erwischen. Der Aufbau ist so.
          """,
    23: """Steigt der 111-Tage-SMA über <strong>2×</strong> den 350-Tage-SMA, ist das ein Top-Signal""",
    24: """350 ÷ 111 = 3,153 — nahe an π, daher der Name „Pi Cycle“""",
    25: """
            Im Juni 2021 übertrug der Trader Dončić dieselbe Idee auf <strong>Böden</strong> und veröffentlichte den
            <strong>Pi Cycle Bottom</strong>. Der erste Versuch drehte einfach das Paar 350/111 um, doch an den Tiefs 2015 und 2018
            kreuzten sich die Linien überhaupt nicht — sie holten erst spät auf. Also wurde die kurze Seite 150 Tage und die lange
            Seite π × 150 ≈ 471 Tage.
          """,
    26: """Pi Cycle Top und Pi Cycle Bottom im Vergleich""",
    27: """Indikator""",
    28: """Kurzer Durchschnitt""",
    29: """Langer Durchschnitt""",
    30: """Signal""",
    31: """Pi Cycle Top""",
    32: """111-Tage-SMA""",
    33: """350-Tage-SMA × 2""",
    34: """Kurze Linie &gt; lange Linie (Top)""",
    35: """Pi Cycle Bottom""",
    36: """150-Tage-EMA""",
    37: """471-Tage-SMA × 0,745""",
    38: """Kurze Linie &lt; lange Linie (Boden)""",
    39: """Die 0,745 im Boden-Indikator ist keine theoretische Konstante; sie wurde rückwärts an frühere Tiefs angepasst.""",
    40: """2. Warum eine Kreuzung dieser zwei Linien einen Boden bedeutet""",
    41: """
            Der lange Durchschnitt (471 Tage) ist der Mittelwert von etwa fünfzehn Monaten Kursen, er sinkt also auch in einem langen
            Abschwung langsam. Der 150-Tage-EMA gewichtet junge Kurse stärker und reagiert schnell auf einen scharfen Fall.
          """,
    42: """
            Ist der Rückgang lang und tief, schneidet die schnelle Linie unter die langsame. Das ist das Signal. Weil die langsame Linie mit
            0,745 multipliziert — auf etwa drei Viertel ihres Werts gesenkt — wird, geschieht die Kreuzung erst <strong>nach einem
            ziemlich tiefen Rückgang</strong>. Der Indikator ist ein mathematischer Weg, „der Kurs lag über ein Jahr deutlich unter seinem
            langen Durchschnitt“ zu erfassen.
          """,
    43: """3. Wie die bisherigen Signale aussahen""",
    44: """
            Nach öffentlichen Daten sind die Kreuzungen seit Ende 2011 — als der Indikator erstmals berechenbar wurde —
            <strong>selten genug für eine Hand</strong>. Eine öffentliche Zählung findet drei Kreuzungen, wobei die beiden Linien an rund
            12 % aller Tage invertiert waren.
          """,
    45: """<strong>Januar 2015</strong> — eine Kreuzung nahe dem Tief des Bärenmarkts 2013–2015, der genaueste Fall im ursprünglichen Entwurf.""",
    46: """<strong>Dezember 2018</strong> — eine Kreuzung nahe dem Tief 2017–2018, das sich binnen Tagen bildete.""",
    47: """<strong>2022</strong> — die Kreuzung kam, doch der Abstand zum tatsächlichen Tief war groß, was dem Ruf der „Drei-Tage-Genauigkeit“ schadete.""",
    48: """
            Entscheidend ist, dass <strong>die Stichprobe drei Ereignisse</strong> umfasst. Drei Ergebnisse sind viel zu wenige für „dieser
            Indikator fängt Böden“. Der Autor des Indikators hat den Punkt seit 2022 eingeräumt.
          """,
    49: """4. Vier Grenzen, die Sie kennen müssen""",
    50: """① Die Parameter wurden an die Vergangenheit angepasst (Overfitting)""",
    51: """
            471 Tage und 0,745 sind keine natürlichen Konstanten; sie wurden so eingestellt, dass die Linie die Tiefs 2015 und 2018 traf.
            Parameter, die zu alten Daten passen, passen zu diesen Daten gut und geben keine Garantie für einen neuen Zyklus.
          """,
    52: """② Das Signal ist spät""",
    53: """
            Beide Linien sind Durchschnitte über Hunderte von Tagen. Wenn sie sich kreuzen, liegt ein großer Teil des Rückgangs hinter Ihnen.
            Es ist treffender, ihn als Indikator zu lesen, der <strong>bestätigt, dass ein tiefer Rückgang stattfand</strong>, denn als einen,
            der einen Boden vorhersagt.
          """,
    54: """③ Das Signal kann zu spät zum Handeln kommen""",
    55: """
            Manchmal fällt der Kurs nach der Kreuzung weiter. Es als mechanisches Kaufsignal zu behandeln, kann den Verlust im folgenden
            weiteren Rückgang vertiefen.
          """,
    56: """④ Gleitende Durchschnitte im ETF-Zeitalter""",
    57: """
            Spot-ETFs und institutionelles Geld haben die Struktur der Volatilität verändert. Ein gleitender Durchschnitt ist nur das
            arithmetische Mittel vergangener Kurse und kann nicht abbilden, dass sich die Teilnehmer geändert haben. Ist der Vier-Jahres-Zyklus
            schwächer geworden, schwächt sich die Prämisse dieses Indikators mit ihm.
          """,
    58: """Lassen Sie sich vom Namen nicht täuschen""",
    59: """
              „Pi“ ist ein Verhältnis, das man der Bequemlichkeit halber wählte (471 ÷ 150 ≈ 3,14). Es bedeutet nicht, dass die
              Kreiskonstante die Märkte regiert. Die Symbolik des Namens bläht diesen Indikator meist über das hinaus auf, was tatsächlich
              getestet wurde.
            """,
    60: """5. Wo man ihn prüfen kann""",
    61: """<strong>TradingView</strong> — das öffentliche Skript „Pi Cycle Bottom Indicator“ lässt sich direkt auf einen Chart legen.""",
    62: """<strong>Bitbo, CryptoKeyhole</strong> und ähnliche — kostenlose Seiten mit beiden Linien und der Kreuzungshistorie.""",
    63: """Von Hand — Tagesschlusskurse nehmen, den 150-Tage-EMA und den 471-Tage-SMA berechnen, letzteren mit 0,745 multiplizieren und vergleichen. Eine Tabellenkalkulation genügt.""",
    64: """6. Zusammenfassung: wie man ihn nutzt""",
    65: """
            Der Pi Cycle Bottom hat den Vorzug einer <strong>einfachen, transparenten Berechnung</strong>, und er zeigt einen tiefen, langen
            Rückgang in einem Bild. Nutzen Sie ihn mit drei Grenzen im Kopf: eine Stichprobe von drei, an die Vergangenheit angepasste
            Parameter und Verzug.
          """,
    66: """
            In der Praxis nicht allein verwenden — prüfen Sie, ob er <strong>gleichzeitig</strong> mit
            <a href="/en/guides/bitcoin-mdd-bear-market.html">MDD</a>,
            <a href="/en/guides/puell-multiple.html">dem Puell Multiple</a>, dem 200-Wochen-Durchschnitt und dem Fear-&-Greed-Index auslöst.
            Alle stehen im <a href="/en/bottom.html#bottom-score">Bodenähnlichkeits-Score</a> des Dashboards; notieren Sie das Datum des Signals und
            den damaligen Kurs, und Sie haben gutes Material für den nächsten Zyklus.
          """,
    67: """
            <strong>Wichtig</strong> — Dieser Artikel dient nur der Information und ist keine Anlageberatung.
            Frühere Treffer garantieren keine künftigen Ergebnisse. Jede Entscheidung und ihre Folgen liegen bei Ihnen.
          """,
    70: """
            <a class="related-item" href="/en/guides/puell-multiple.html"><span>GUIDE 03</span><strong>Das Puell Multiple: Miner-Erlöse und die Kapitulationszone</strong></a>
            <a class="related-item" href="/en/guides/halving-cycle-etf.html"><span>GUIDE 05</span><strong>Gilt der Vier-Jahres-Halving-Zyklus im ETF-Zeitalter noch?</strong></a>
            <a class="related-item" href="/en/bottom.html#bottom-score"><span>TOOL</span><strong>Zusammen mit den anderen Bodenindikatoren prüfen</strong></a>
          """,
    72: """<a href="#origin">1. Vom Pi Cycle Top zum Bottom</a>""",
    73: """<a href="#how">2. Warum die Kreuzung einen Boden bedeutet</a>""",
    74: """<a href="#history">3. Wie die bisherigen Signale aussahen</a>""",
    75: """<a href="#limits">4. Vier Grenzen</a>""",
    76: """<a href="#where">5. Wo man ihn prüft</a>""",
    77: """<a href="#summary">6. Zusammenfassung: die Nutzung</a>""",
    78: """Drawdown, Puell, Pi Cycle und die 200-Wochen-Linie in einer Checkliste.""",
    79: """<a href="/en/bottom.html#bottom-score">Den Ähnlichkeits-Score öffnen →</a>""",
}
