# -*- coding: utf-8 -*-
"""Fibonacci-Retracement /de/guides/fibonacci-retracement.html — Deutsch."""

ATTRS = {
    "title": """Bitcoin Fibonacci-Retracement-Rechner: 0,382 &amp; 0,618 | BT Cycle""",
    "meta:description": """Die Fibonacci-Formel, ein durchgerechnetes Beispiel mit dem Hoch 2025 und dem Tief 2026, warum 0,618 die meistbeachtete Marke ist und wo die Grenzen des Werkzeugs liegen.""",
    "meta:og:title": """So nutzen Sie den Fibonacci-Retracement-Rechner""",
    "meta:og:description": """Die Fibonacci-Formel, ein durchgerechnetes Beispiel mit dem Hoch 2025 und dem Tief 2026, warum 0,618 die meistbeachtete Marke ist und wo die Grenzen des Werkzeugs liegen.""",
    "meta:twitter:title": """So nutzen Sie den Fibonacci-Retracement-Rechner""",
    "meta:twitter:description": """Die Fibonacci-Formel, ein durchgerechnetes Beispiel mit dem Hoch 2025 und dem Tief 2026, warum 0,618 die meistbeachtete Marke ist und wo die Grenzen des Werkzeugs liegen.""",
}

LD = {
    "How to use the Fibonacci retracement calculator": """So nutzen Sie den Fibonacci-Retracement-Rechner""",
    "The Fibonacci formula, a worked example on the 2025 high and 2026 low, why 0.618 is the most watched level, and the limits of the tool.":
        """Die Fibonacci-Formel, ein durchgerechnetes Beispiel mit dem Hoch 2025 und dem Tief 2026, warum 0,618 die meistbeachtete Marke ist und wo die Grenzen des Werkzeugs liegen.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """Technische Analyse""",
    15: """So nutzen Sie den Fibonacci-Retracement-Rechner""",
    19: """
            Fibonacci-Retracement teilt den Rückgang zwischen einem Hoch und einem Tief durch <strong>0,236, 0,382, 0,5, 0,618 und
            0,786</strong> und ergibt so Erholungsziele und Unterstützungen. Die Arithmetik —
            <span class="mono">Tief + (Hoch − Tief) × Ratio</span> — ist so einfach, dass ein Schulkind sie rechnen kann. Schwer ist,
            <strong>wo man die Linien zieht</strong>. Dieser Guide behandelt die Formel, ein durchgerechnetes Beispiel mit echten
            Bitcoin-Zahlen und die Frage, wie weit man dem Werkzeug trauen kann.
          """,
    20: """
            <a class="btn btn-sm" href="/en/bottom.html#fibonacci">Den Fibonacci-Rechner öffnen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/bitcoin-mdd-bear-market.html">Das Tief mit der MDD prüfen →</a>
          """,
    21: """1. Von der Folge zum Retracement""",
    22: """
            1, 1, 2, 3, 5, 8, 13, 21, 34… — jede Zahl ist die Summe der beiden davor. Das Verhältnis benachbarter Glieder läuft auf
            1,618 zu (den Goldenen Schnitt), das von zwei auseinanderliegenden auf 0,618. Das „Fibonacci-Retracement“ der technischen
            Analyse begann mit der Beobachtung, dass ein in der Natur gefundenes Verhältnis auch in den Preisen auftaucht, die Menschen setzen.
          """,
    23: """Fünf Verhältnisse erledigen das meiste.""",
    24: """<strong>0,236</strong> — ein flacher Rücksetzer; eine Pause in einem starken Trend""",
    25: """<strong>0,382</strong> — eine normale Korrektur; weniger als die Hälfte der Bewegung wird abgegeben""",
    26: """<strong>0,5</strong> — genau die Hälfte; keine Fibonacci-Zahl, aber üblicherweise mit ihnen verwendet""",
    27: """<strong>0,618</strong> — der Goldene Schnitt; die am häufigsten zitierte Erholungs- und Stützzone""",
    28: """<strong>0,786</strong> — eine tiefe Korrektur; die Zone, in der ein Trendwechsel vermutet wird""",
    29: """2. Die Formel sind zwei Zeilen""",
    30: """Für ein <strong>Erholungsziel</strong> nach einem Rückgang misst man vom Tief nach oben.""",
    31: """Erholungsziel = Tief + (Hoch − Tief) × Ratio""",
    32: """Für eine <strong>Unterstützung</strong> im Rückgang misst man vom Hoch nach unten.""",
    33: """Unterstützung = Hoch − (Hoch − Tief) × Ratio""",
    34: """
            Der Punkt ist, dass (Hoch − Tief) — <strong>die Breite der Bewegung</strong> — in beiden Fällen gleich ist. Weil dieselbe
            Breite mit verschiedenen Ratios multipliziert wird, landen die 0,382-Erholungsmarke und die 0,618-Stützmarke oft von
            entgegengesetzten Richtungen auf demselben Kurs.
          """,
    35: """3. Mit echten Bitcoin-Zahlen gerechnet""",
    36: """
            Nehmen Sie das Hoch vom Oktober 2025 von <strong>126.080 $</strong> und das am 5. Dezember 2026 bestätigte Tief von
            <strong>40.832 $</strong>. Die Breite der Bewegung ist 126.080 − 40.832 = <strong>85.248 $</strong>.
          """,
    37: """Fibonacci-Marken für ein Hoch von 126.080 $ und ein Tief von 40.832 $""",
    38: """Ratio""",
    39: """Erholungsziel (vom Tief)""",
    40: """Unterstützung (vom Hoch)""",
    41: """Bedeutung""",
    42: """Flacher Rücksetzer""",
    43: """Erstes Ziel""",
    44: """Mittelpunkt (die Kreuzung)""",
    48: """<strong>Goldene Zone</strong>""",
    49: """Tiefer Rücksetzer""",
    50: """Beispiel berechnet am 5. Dezember 2026. Die Rechner wandeln zum laufenden Kurs in KRW um.""",
    51: """
            Die Tabelle zeigt eine saubere Eigenschaft: <strong>Die 0,382-Erholungsmarke (73.397 $) und die 0,618-Stützmarke sind
            derselbe Kurs</strong>. Das ist arithmetisch zwangsläufig (1 − 0,618 = 0,382). Daher spricht man von der „0,382–0,618-Zone“,
            und daher entscheidet der Kurs oft innerhalb dieser Zone über die Richtung.
          """,
    52: """
            Bei einem Kurs von 47.184 $ braucht das 0,236-Ziel etwa +29 %, das 0,382 etwa +56 % und das 0,618 etwa +98 %. Auf Papier
            sieht das attraktiv aus; garantiert ist keines davon. Fibonacci-Marken sind <strong>Kandidatenpunkte, keine Prognosen</strong>.
          """,
    53: """4. Warum 0,618 alle Aufmerksamkeit bekommt""",
    54: """
            Erstens <strong>Selbsterfüllung</strong>. Viele Händler rechnen dasselbe und platzieren Aufträge an derselben Stelle, Käufe
            und Verkäufe ballen sich dort also wirklich. Der Kurs reagiert manchmal, weil der Indikator beobachtet wird, nicht weil er recht hat.
          """,
    55: """
            Zweitens ist <strong>die Risikorechnung praktisch</strong>. Eine Erholung auf 0,618 hat fast zwei Drittel des Rückgangs
            aufgeholt, was auch im Abwärtstrend als nennenswerte Rally gilt. Dort einen Teil des Gewinns zu nehmen und den Rest dem Trend
            zu überlassen ist ein weit verbreitetes Muster.
          """,
    56: """
            Drittens <strong>überlappt es leicht</strong>. Eine 0,618-Marke, die mit früherem Widerstand, dem 200-Tage-Durchschnitt oder
            einer runden Zahl (etwa 100.000 $) zusammenfällt, ist glaubwürdiger. Suchen Sie in der Praxis nach
            <strong>mehreren Gründen auf einem Kurs</strong> statt nach einer Linie.
          """,
    57: """5. Die Reihenfolge""",
    58: """<strong>Wählen Sie ein aussagekräftiges Hoch und Tief.</strong> Ein beliebiges Hoch fügt nur Linien hinzu. Nehmen Sie Zyklus-Hochs und -Tiefs oder den klaren Anfang und das Ende einer Bewegung.""",
    59: """<strong>Beobachten Sie nur 0,382, 0,5 und 0,618.</strong> Alle fünf zu zeichnen verstärkt meist die Illusion, es „lande immer irgendwo“.""",
    60: """<strong>Prüfen Sie Überschneidungen.</strong> Liegen Volumen, frühere Unterstützung oder Widerstand oder ein gleitender Durchschnitt in derselben Zone?""",
    61: """<strong>Legen Sie zuerst fest, was die Idee ungültig macht.</strong> Der Ungültigkeitspreis kommt vor dem Ziel.""",
    62: """Es gibt auch Extensions""",
    63: """
              Überschreitet ein Retracement 100 %, nutzt man Ratios wie 1,272 und 1,618 als „Extensions“ — Ziele nach einem neuen Hoch.
              Auch das sind Kandidatenpunkte, keine Wahrscheinlichkeiten. Am Anfang genügen die fünf Retracement-Marken.
            """,
    64: """6. Grenzen, die Sie kennen müssen""",
    65: """<strong>Ändern Sie die Anker, ändert sich jede Zahl.</strong> Ein Hoch von 126.080 $ statt 126.296 $ verschiebt Ziele um Hunderte Dollar.""",
    66: """<strong>Im Abwärtstrend kann eine Erholung früh enden.</strong> Schon am 0,382 zu scheitern und zu drehen ist häufig.""",
    67: """<strong>Mehr Marken erzeugen mehr Sicherheit im Nachhinein.</strong> Wo der Kurs auch stoppt, irgendeine Linie hat ihn „gefangen“.""",
    68: """<strong>Gebühren und Steuern stecken nicht in der Rechnung.</strong> Ein Ziel zu berühren und Gewinn zu machen sind verschiedene Dinge.""",
    69: """7. Zusammenfassung""",
    70: """
            Fibonacci-Retracement ist <strong>einfach zu rechnen und transparent in seinen Eingaben</strong>. Mit demselben Hoch und
            Tief bekommt jeder dieselben Zahlen, was es zu einem nützlichen Anker macht, wenn die Emotionen laut sind: „Wo dachte ich,
            liegt das Ziel?“ Die Zahl ist kein Versprechen des Marktes. Um die Marken dieses Zyklus zu erhalten, tragen Sie Hoch und
            Tief in den <a href="/en/bottom.html#fibonacci">Fibonacci-Rechner</a> ein; er liefert die Marken und den Abstand zum aktuellen Kurs.
          """,
    72: """
            <strong>Wichtig</strong> — Dieser Artikel dient nur der Information und empfiehlt keinen Kauf oder Verkauf zu irgendeinem
            Kurs. Fibonacci-Marken sind Referenzpunkte aus vergangenen Kursbewegungen und sagen künftige Kurse nicht voraus.
            Jede Entscheidung und ihr Ergebnis liegen bei Ihnen.
          """,
    74: """
            <a class="related-item" href="/en/guides/bitcoin-mdd-bear-market.html"><span>GUIDE 01</span><strong>Bitcoin-MDD — Rückgang vom Hoch und was die Erholung kostet</strong></a>
            <a class="related-item" href="/en/guides/profit-taking-playbook.html"><span>GUIDE 05</span><strong>Ein Drei-Stufen-Plan für die Gewinnmitnahme</strong></a>
            <a class="related-item" href="/en/bottom.html#fibonacci"><span>TOOL</span><strong>Den Fibonacci-Rechner öffnen</strong></a>
          """,
    76: """<a href="#origin">1. Folge und Retracement</a>""",
    77: """<a href="#formula">2. Die Formel</a>""",
    78: """<a href="#example">3. Ein durchgerechnetes Beispiel</a>""",
    79: """<a href="#why-618">4. Warum 0,618</a>""",
    80: """<a href="#how-to-use">5. Die Reihenfolge</a>""",
    81: """<a href="#limits">6. Grenzen</a>""",
    82: """<a href="#summary">7. Zusammenfassung</a>""",
    83: """Alle fünf Marken, plus der Abstand zum aktuellen Kurs.""",
    84: """<a href="/en/bottom.html#fibonacci">Den Rechner öffnen →</a>""",
}
