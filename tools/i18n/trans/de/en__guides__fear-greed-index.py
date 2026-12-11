# -*- coding: utf-8 -*-
"""Fear & Greed Index /de/guides/fear-greed-index.html — Deutsch."""

ATTRS = {
    "title": """Crypto Fear and Greed Index: historischer Backtest | BT Cycle""",
    "meta:description": """Was der Crypto Fear and Greed Index misst, jedes Jahresextrem seit 2018, warum beide Hochs 75 und 71 zeigten und was ein historischer Backtest trägt.""",
    "meta:og:title": """Der Crypto Fear &amp; Greed Index: wie man ihn liest — und seine Grenzen""",
    "meta:og:description": """Was der Crypto Fear and Greed Index misst, jedes Jahresextrem seit 2018, warum beide Hochs 75 und 71 zeigten und was ein historischer Backtest trägt.""",
    "meta:twitter:title": """Der Crypto Fear &amp; Greed Index: wie man ihn liest — und seine Grenzen""",
    "meta:twitter:description": """Was der Crypto Fear and Greed Index misst, jedes Jahresextrem seit 2018, warum beide Hochs 75 und 71 zeigten und was ein historischer Backtest trägt.""",
}

LD = {
    "The Crypto Fear & Greed Index: how to read it, and its limits": """Der Crypto Fear & Greed Index: wie man ihn liest — und seine Grenzen""",
    "What the Crypto Fear and Greed Index measures, every yearly extreme since 2018, why both tops printed 75 and 71, and what a historical backtest supports.":
        """Was der Crypto Fear and Greed Index misst, jedes Jahresextrem seit 2018, warum beide Hochs 75 und 71 zeigten und was ein historischer Backtest trägt.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """Stimmung""",
    15: """Der Crypto Fear &amp; Greed Index: wie man ihn liest — und seine Grenzen""",
    19: """
            Der Crypto Fear &amp; Greed Index macht die Stimmung des Marktes zu <strong>einer Zahl zwischen 0 und 100</strong>, einmal
            täglich. Nahe 0 ist extreme Angst, nahe 100 extreme Gier. Seine Passung zu konträren Strategien machte ihn populär, doch die
            Historie zeigt: Er ist <strong>nur in eine Richtung</strong> brauchbar. Dieser Guide zeigt warum, mit den Zahlen ab 2018,
            rechnet einen nachvollziehbaren Kombinations-Check durch und legt dar, wann der Wert täuscht.
          """,
    20: """
            <a class="btn btn-sm" href="/en/bottom.html#bottom-score">Den heutigen Wert ansehen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Den Überhitzungs-Score öffnen →</a>
          """,
    21: """1. Was der Index misst""",
    22: """
            Er misst nicht den Kurs selbst, sondern <em>die Reaktion auf den Kurs</em>: Volatilität (wie stark der Kurs zuletzt schwankte),
            Momentum und Volumen (wie stark er sich gegen seinen Durchschnitt bewegte), Social-Media-Erwähnungen, die Bitcoin-Dominanz und
            Suchvolumen werden zu einer Zahl verbunden. Die Veröffentlichung des Anbieters gewichtet Volatilität sowie Momentum und Volumen
            am stärksten. Er ist kein Indikator für tatsächlich geflossenes Geld wie On-Chain-Daten oder Börsenzuflüsse; er misst,
            <strong>wie sich die Teilnehmer gerade fühlen</strong>.
          """,
    23: """
            Die Reihe beginnt am 1. Februar 2018. Frühere Zyklen lassen sich damit nicht lesen, und das ist wichtiger, als es klingt:
            Die Manien von 2013 und 2017 sind in diesem Index nicht enthalten.
          """,
    24: """Warum die Gewichte wenig ausmachen""",
    25: """
              Komponenten und Gewichte setzt der Anbieter und kann sie ohne Ankündigung ändern. Eine Rechnung auf „Volatilität sind 25 %“
              zu bauen, ist deshalb brüchig. Was Sie von diesem Index brauchen, ist die <strong>historische Verteilung</strong> und ihre
              <strong>Beziehung zum Kurs</strong>, nicht das Rezept.
            """,
    26: """2. Die Bänder lesen""",
    27: """Fear-&-Greed-Bänder und häufige Fehldeutungen""",
    28: """Band""",
    29: """Bedeutung""",
    30: """Häufige Fehldeutung""",
    31: """Extreme Angst""",
    32: """Nicht „der Boden“, sondern „die Angst ist extrem“""",
    33: """Angst""",
    34: """Hält im Abwärtstrend monatelang an""",
    36: """Das wenig informativste Band""",
    37: """Gier""",
    38: """Nahe am Normalzustand eines Bullenmarkts""",
    39: """Extreme Gier""",
    40: """Allein als Top-Signal genutzt, verfehlt es meist""",
    41: """Bandgrenzen folgen den Bezeichnungen des Anbieters; andere Seiten ziehen sie etwas anders.""",
    42: """
            Eine Tageszahl ist verrauscht. Der Index kann binnen Wochen von Angst zu Gier und zurück wandern. 25 und 26 unterscheiden
            sich um einen Punkt, liegen aber in verschiedenen Bändern; wichtig ist also, <strong>wie viele Tage dasselbe Band hielt</strong>.
            Ein einstelliger Wert über Wochen, wie im Februar 2026, trägt viel mehr Information als ein einzelner Tag bei 20.
          """,
    43: """3. Jahresextreme seit 2018""",
    44: """Jahrestief und -hoch des Crypto Fear and Greed Index""",
    45: """Jahr""",
    48: """Charakter""",
    49: """8 (6. Feb.)""",
    50: """74 (17. Feb.)""",
    51: """Von Angst dominiert""",
    52: """5 (22. Aug.)""",
    53: """95 (26. Juni)""",
    55: """8 (14. März)""",
    56: """95 (1. Dez.)""",
    58: """10 (24. Mai)""",
    59: """95 (6. Jan.)""",
    61: """6 (18. Juni)""",
    62: """60 (28. März)""",
    63: """Von Angst dominiert""",
    64: """25 (7. Jan.)""",
    65: """75 (5. Dez.)""",
    67: """17 (6. Aug.)""",
    68: """94 (22. Nov.)""",
    69: """Von Gier dominiert""",
    70: """10 (27. Feb.)""",
    71: """84 (22. Jan.)""",
    73: """5 (12. Feb.)""",
    74: """78 (22. Sept.)""",
    75: """Von Angst dominiert""",
    76: """Aus der öffentlichen Historie von alternative.me zusammengestellt. Die Werte 2026 sind Jahresverlauf und können sich ändern.""",
    77: """
            Das Muster ist <strong>asymmetrisch</strong>: Extreme Angst erscheint viel häufiger und geht viel tiefer als extreme Gier.
            Einstellige Werte gibt es in fünf der neun Jahre (2018, 2019, 2020, 2022 und 2026), während Werte über 90 sich in 2019 und
            2020–2021 häufen. 2026 kehrte der Index im Februar in den einstelligen Bereich zurück und ist dort noch im Dezember.
          """,
    78: """
            Eine Vorsicht zur Tabelle: Tief und Hoch eines Jahres beschreiben das Jahr nicht. 2019 und 2020 zeigten beide Spannen der Art
            5 bis 95; sie auf 50 zu mitteln sagt nichts Nützliches. „Von Angst dominiert“ ergibt nur Sinn mit Lage und Dauer der Extreme.
          """,
    79: """
            Die Reihe wird zudem täglich revidiert, eine „aktuell 7“ aus dem Artikel des letzten Monats kann heute 12 sein. Zitieren Sie
            immer den <strong>Zeitpunkt des Ablesens</strong>; ein nacktes „aktuell extreme Angst“ führt den Leser in die Irre. Deshalb druckt
            das Dashboard dieser Seite Zeitstempel und Quelle neben die Zahl.
          """,
    80: """4. An den Hochs sagte der Index nie „extrem“""",
    81: """Zwei Zyklus-Hochs, zwei gewöhnliche Zahlen""",
    82: """
              Als Bitcoin am 10. November 2021 sein Allzeithoch setzte, stand der Index bei <strong>75</strong>. Am Hoch vom 6. Oktober
              2025 stand er bei <strong>71</strong>. Beides ist Gier, nichts davon extrem. Eine Regel „über 90 verkaufen“ verkaufte an
              keinem der Hochs etwas; eine Regel „bei 75 mit dem Verkaufen beginnen“ löste beide Male aus.
            """,
    83: """
            Der Grund ist mechanisch. Nahe einem Hoch steigt der Kurs schon lange, also beruhigt sich die Volatilität und das Momentum
            flacht ab. Volatilität und Momentum kehren zur Mitte zurück, während der Kurs auf seinem Höchststand ist — weil der Index
            <em>die Heftigkeit der Bewegung</em> misst, nicht die Höhe des Kurses.
          """,
    84: """
            An Böden ist es umgekehrt: Abstürze und Rückpralle erhöhen die Volatilität, Angst flutet soziale Medien und Suchanfragen und
            drückt den Index in den einstelligen Bereich. Diese <strong>strukturelle Asymmetrie</strong> zu verstehen, bewahrt Sie davor,
            oben auf eine symmetrische 90 zu warten, die laut Historie nicht kommt.
          """,
    85: """5. Was vor dem Zitieren eines Backtests zu prüfen ist""",
    86: """
            Sie werden lesen: „Nach extremer Angst brachten die nächsten 12 Monate im Schnitt X %“. Prüfen Sie zuerst drei Dinge.
          """,
    87: """<strong>Überlappende Stichproben.</strong> Dauert extreme Angst drei Monate, entstehen 90 Tagesbeobachtungen eines Ereignisses. Sie als unabhängig zu zählen, bläht die Sicherheit auf.""",
    88: """<strong>Der Nenner.</strong> Eine Statistik, die nicht sagt, welcher Anteil der Tage bei 10 oder darunter lag, ist nicht reproduzierbar.""",
    89: """<strong>Der Horizont.</strong> 30-Tage- und 365-Tage-Renditen sind verschiedene Aussagen; kurze Fenster sind verrauscht, lange mischen andere Variablen hinein.""",
    90: """
            Nützlicher als ein Durchschnitt ist die <strong>Verteilung</strong>: wie oft der Kurs drei und sechs Monate nach extremer Angst
            tiefer lag. Das macht aus „Warten kostet“ eine Zahl, mit der man planen kann. Ein Durchschnitt verdeckt es völlig.
          """,
    91: """6. Vier Arbeitsregeln""",
    92: """① Angst markiert eine Kaufzone — mehr nicht""",
    93: """
            Extreme Angst ist der Ort, an dem man einen gestaffelten Plan ausführt, kein Auslöser, alles zu kaufen. 2026 zeigt, dass
            einstellige Angst monatelang anhalten kann. Hängen Sie eine <strong>Dauerbedingung</strong> an: „25 oder darunter an zehn Tagen
            → ein Drittel der geplanten Größe“.
          """,
    94: """② Gier dient der Bestätigung, nicht dem Verkauf von allem""",
    95: """
            Über 75 prüfen Sie, ob <a href="/en/guides/mvrv-z-score.html">MVRV Z-Score</a> und
            <a href="/en/guides/btc-dominance.html">Dominanz</a> bestätigen, dass der Markt gestreckt ist. Allein genutzt verfehlte der
            Index beide jüngsten Hochs; als Auslöser erster Stufe bei 75 funktionierte er zweimal.
          """,
    96: """③ Aufeinanderfolgende Tage zählen""",
    97: """
            Eine einzelne 6 und dreißig Tage in Folge bei 20 oder darunter sind verschiedene Ereignisse. Je länger der Lauf, desto eher ist
            die Angst eingepreist. Ein Log mit vier Spalten — Datum, Wert, Band, Laufdauer — macht das sichtbar.
          """,
    98: """④ Immer Kursbedingungen anhängen""",
    99: """
            „Index bei 10 oder darunter, Drawdown über 50 %, Kurs unter dem 200-Wochen-Durchschnitt“ senkt die Zahl der Signale und hebt
            ihre Qualität. Im Dezember 2026 gelten alle drei: einstellige Angst, ein
            <a href="/en/guides/bitcoin-mdd-bear-market.html">Drawdown von -63 %</a> und ein Kurs unter dem langen Durchschnitt. Das ist
            die Zone, in der ein Plan ausgeführt wird — und für alle ohne Plan nur ein beängstigender Tag.
          """,
    100: """7. Ein Kombinations-Check, den man nachbauen kann""",
    101: """
            Die Entscheidung in drei Spalten mit Punkten aufzuteilen ist einfach und wiederholbar. Das Beispiel nutzt die Werte vom
            10. Dezember 2026.
          """,
    102: """Stimmung, Kurs und Trend bewerten""",
    103: """Bedingung""",
    104: """Wert""",
    105: """Erfüllt""",
    106: """Punkte""",
    107: """Stimmung: Fear &amp; Greed 10 oder darunter""",
    108: """Einstellig""",
    110: """Kurs: Drawdown 60 % oder mehr""",
    112: """Trend: unter dem 200-Wochen-Durchschnitt """,
    115: """<strong>Summe</strong>""",
    117: """Beispielhafte Gewichte. Der <a href="/en/bottom.html#bottom-score">Bodenähnlichkeits-Score</a> des Dashboards verbindet acht Indikatoren zu einer Summe von 0–100.""",
    118: """
            Entscheidend ist nicht die Summe, sondern <strong>wie viele Spalten leuchten</strong>. Auf eine leuchtende Spalte alles zu
            kaufen ist der übliche Fehler, und selbst bei drei leuchtenden kauft man in Stufen. Notieren Sie, was passiert, wenn eine
            Bedingung erlischt — etwa ein Drawdown, der sich auf -55 % erholt —, bevor es passiert.
          """,
    119: """8. Wann Vorsicht gilt — Grenzen und Ausnahmen""",
    120: """<strong>Extreme Bänder halten monatelang.</strong> 2022 und 2026 dauerte einstellige Angst lange genug, um jeden zu erschöpfen, der darauf kaufte. Verteilen Sie das Geld über die Zeit.""",
    121: """<strong>Keine Daten vor 2018.</strong> Wir können nicht wissen, was der Index an den Hochs 2013 und 2017 zeigte — drei Zyklen Evidenz für einen vierten.""",
    122: """<strong>Einige Komponenten und Gewichte sind nicht offengelegt.</strong> Eine Änderung des Anbieters bricht den Vergleich mit früheren Werten.""",
    123: """<strong>Social- und Suchdaten sind manipulierbar.</strong> Bots, Kampagnen und Werbung verzerren kurzfristige Werte.""",
    124: """<strong>Seit den ETFs haben sich Stimmung und Zuflüsse getrennt.</strong> Systematische institutionelle Zuflüsse können den Kurs stützen, während die Stimmung extrem ist.""",
    125: """<strong>Nicht auf andere Assets übertragen.</strong> Es gibt Altcoin-Indizes mit anderem Verhalten; dieser hier misst BTC.""",
    126: """9. Häufige Fragen""",
    127: """Heißt ein Wert von 5, dass der Boden da ist?""",
    128: """Nein. Eine 5 heißt, die Angst ist extrem, und am 12. Februar 2026 folgten auf eine 5 tiefere Kurse. Der Index verortet keinen Boden; er wird erst zu Evidenz, wenn man ihn mit Drawdown, 200-Wochen-Linie und On-Chain-Maßen liest.""",
    129: """Warum erreicht der Index an einem Hoch nie 90?""",
    130: """Weil er die Heftigkeit der Bewegung misst, nicht das Kursniveau. Nahe einem Hoch fällt die Volatilität und das Momentum flacht ab. Das Hoch 2021 las 75, das Hoch 2025 71.""",
    131: """Tageswert oder Mehrtages-Durchschnitt?""",
    132: """Durchschnitt für Bandurteile, Tageswert zum Erkennen von Schocks. Ein einzelner Tag kippt Bänder an Grenzen wie 25/26. Zu beobachten, wie viele Tage ein Band hielt, plus die Richtung des 7-Tage-Durchschnitts, vermeidet den meisten Lärm.""",
    133: """Kann ich allein nach dem Index handeln?""",
    134: """Nicht ratsam. Keines der jüngsten Zyklus-Hochs erzeugte extreme Gier, und extreme Angst kann monatelang dauern. Er misst eine Dimension — Stimmung —, also kombinieren Sie ihn mit mindestens einem Kursmaß und einem On-Chain-Maß.""",
    135: """10. Was jetzt zu prüfen ist""",
    136: """
            Vierzehn Monate nach dem Hoch vom Oktober 2025 steckt der Index in einstelliger extremer Angst. Prüfen Sie ①, wie viele Tage
            dieses Band schon hält, ② den Drawdown vom Hoch (der <a href="/en/bottom.html#mdd">MDD-Rechner</a> liefert ihn direkt) und
            ③, ob die On-Chain-Indikatoren gleichzeitig auf Bodenständen sind. Gestaffelten Kauf erst erwägen, wenn alle drei zusammenpassen;
            bis dahin am Plan festhalten.
          """,
    137: """
            <a class="btn btn-sm" href="/en/bottom.html#bottom-score">Den Bodenähnlichkeits-Score öffnen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Überhitzungs-Score und gestaffelter Verkauf →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Acht Strategien vergleichen →</a>
          """,
    138: """
            <strong>Wichtig</strong> — Dieser Artikel ist eine Analyse nur zur Information und keine Empfehlung, einen Vermögenswert zu
            kaufen oder zu verkaufen. Der Index ändert sich täglich, die Zahlen hier sind Referenzwerte aus öffentlichen Aufzeichnungen.
            Krypto-Werte können ihren gesamten Wert verlieren; jede Entscheidung liegt bei Ihnen.
          """,
    139: """Betreibernotiz — was wir selbst geprüft haben""",
    140: """
              Der Fear &amp; Greed Index aktualisiert einmal täglich und kann am Wochenende leer sein. Lässt sich ein Wert nicht abrufen,
              zeigt diese Seite den zuletzt bestätigten Wert mit dem Zeitpunkt der Bestätigung. Am 11. Dezember 2026 las der Index 5
              (extreme Angst) und MVRV Z -0,14; wir nutzen sie, um zu prüfen, ob zwei Indikatoren in dieselbe Richtung zeigen (unterbewertet).
            """,
    143: """
            <a class="related-item" href="/en/guides/mvrv-z-score.html"><span>GUIDE 06</span><strong>MVRV Z-Score: wie er berechnet und wie er gelesen wird</strong></a>
            <a class="related-item" href="/en/guides/btc-dominance.html"><span>GUIDE 12</span><strong>Bitcoin-Dominanz: Rotation mit BTC.D lesen</strong></a>
            <a class="related-item" href="/en/guides/200-week-moving-average.html"><span>GUIDE 07</span><strong>Der 200-Wochen-Durchschnitt, richtig gelesen</strong></a>
            <a class="related-item" href="/en/guides/bitcoin-mdd-bear-market.html"><span>GUIDE 01</span><strong>Bitcoin-MDD: Drawdown und was die Erholung kostet</strong></a>
            <a class="related-item" href="/en/bottom.html#bottom-score"><span>TOOL</span><strong>Zusammen mit den anderen Bodenindikatoren prüfen</strong></a>
          """,
    145: """<a href="#what">1. Was der Index misst</a>""",
    146: """<a href="#bands">2. Die Bänder lesen</a>""",
    147: """<a href="#history">3. Jahresextreme seit 2018</a>""",
    148: """<a href="#tops">4. An den Hochs sagte er nie „extrem“</a>""",
    149: """<a href="#stats">5. Vor dem Zitieren eines Backtests</a>""",
    150: """<a href="#how-to-use">6. Vier Arbeitsregeln</a>""",
    151: """<a href="#combo">7. Ein nachbaubarer Kombinations-Check</a>""",
    152: """<a href="#limits">8. Vorsicht — Grenzen und Ausnahmen</a>""",
    153: """<a href="#faq">9. Häufige Fragen</a>""",
    154: """<a href="#checklist">10. Was jetzt zu prüfen ist</a>""",
    155: """Der Index steht neben Drawdown, MVRV und der 200-Wochen-Linie in einer Checkliste.""",
    156: """<a href="/en/bottom.html#bottom-score">Den Ähnlichkeits-Score öffnen →</a>""",
}
