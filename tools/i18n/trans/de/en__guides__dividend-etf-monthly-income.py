# -*- coding: utf-8 -*-
"""3.000 $ im Monat aus Dividenden-ETFs /de/guides/dividend-etf-monthly-income.html — Deutsch."""

ATTRS = {
    "title": """3.000 $ im Monat aus Dividenden-ETFs, nach Steuern | BT Cycle""",
    "meta:description": """Das Kapital, das SCHD oder JEPI für 3.000 $ im Monat nach Steuern braucht, die Tabelle nach Rendite, und warum JEPIs 8 % nicht dasselbe Geld sind wie SCHDs 3 %.""",
    "meta:og:title": """3.000 $ im Monat aus Dividenden-ETFs, nach Steuern""",
    "meta:og:description": """Das Kapital, das SCHD oder JEPI für 3.000 $ im Monat nach Steuern braucht, die Tabelle nach Rendite, und warum JEPIs 8 % nicht dasselbe Geld sind wie SCHDs 3 %.""",
    "meta:twitter:title": """3.000 $ im Monat aus Dividenden-ETFs, nach Steuern""",
    "meta:twitter:description": """Das Kapital, das SCHD oder JEPI für 3.000 $ im Monat nach Steuern braucht, die Tabelle nach Rendite, und warum JEPIs 8 % nicht dasselbe Geld sind wie SCHDs 3 %.""",
}

LD = {
    "$3,000 a month from dividend ETFs, after tax": """3.000 $ im Monat aus Dividenden-ETFs, nach Steuern""",
    "The capital SCHD or JEPI needs to pay $3,000 a month after tax, the table by yield, and why JEPI's 8% is not the same money as SCHD's 3%.":
        """Das Kapital, das SCHD oder JEPI für 3.000 $ im Monat nach Steuern braucht, die Tabelle nach Rendite, und warum JEPIs 8 % nicht dasselbe Geld sind wie SCHDs 3 %.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """Dividende &amp; Cashflow""",
    15: """3.000 $ im Monat aus Dividenden-ETFs, nach Steuern""",
    19: """
            „Dreitausend Dollar im Monat aus Dividenden“ ist ein gutes Ziel. Der Haken: Die 3.000 $ sind <strong>nach Steuern</strong>.
            Die Dividende kommt bereits besteuert an, und bei einem US-gelisteten ETF wird Steuer einbehalten, bevor sie den Fonds
            überhaupt verlässt. Mit den Renditen von SCHD und JEPI Stand 8. Dezember 2026 berechnet dieser Guide das nötige Kapital und
            die Steuerstruktur dahinter.
          """,
    20: """
            <a class="btn btn-sm" href="/en/cashflow.html?preset=dividend">Den Cashflow-Rechner öffnen →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/dividend-tax-isa.html">Dividendensteuer und ISA →</a>
          """,
    21: """1. Welches Kapital brauchen 3.000 $ im Monat?""",
    22: """
            Drei Schritte: <strong>das Nachsteuerziel hochrechnen</strong>, dann durch die Rendite teilen. Bei 15 % Steuersatz sind
            3.000 $ im Monat 36.000 $ im Jahr netto, und 36.000 $ ÷ 0,85 = <strong>42.353 $ Bruttodividende im Jahr</strong>.
          """,
    23: """Die Formel""",
    24: """
              Nötiges Kapital = (Monatsziel nach Steuern × 12) ÷ (1 − Steuersatz) ÷ Dividendenrendite<br>
              3.000 $ im Monat · 3,0 % Rendite → 36.000 $ ÷ 0,85 ÷ 0,03 ≈ <strong>1.411.765 $</strong>
            """,
    25: """
            Ein Punkt Rendite verschiebt die Antwort um zig­tausend Dollar, „welche Rendite setze ich an“ ist also die zentrale Variable.
            Breite Dividenden-ETFs rentieren typisch mit 2–4 %, Covered-Call-Strategien mit 7–9 %.
          """,
    26: """2. Nötiges Kapital nach Rendite und was ein festes Kapital zahlt""",
    27: """
            Für <strong>3.000 $ im Monat nach Steuern</strong>, bei Renditen von 3,0 %, 3,5 %, 5,0 % und 8,0 %. Das Nachsteuer-Einkommen
            ist in jeder Zeile gleich; nur das Kapital ändert sich.
          """,
    28: """Nötiges Kapital für 3.000 $ im Monat bei 15 % Steuersatz""",
    29: """Rendite""",
    30: """Nötiges Kapital""",
    31: """Bruttodividende pro Jahr""",
    32: """Pro Jahr nach Steuern""",
    33: """Pro Monat nach Steuern""",
    34: """<strong>3,0 %</strong> <span class="tiny muted">etwa SCHD</span>""",
    40: """<strong>8,0 %</strong> <span class="tiny muted">etwa JEPI</span>""",
    42: """Ein steuerpflichtiges Konto bei 15 % Satz. Die Rendite ergibt sich aus Kaufpreis und Ausschüttung; wird die Dividende gekürzt, zahlt dasselbe Kapital weniger.""",
    43: """Andersherum gelesen: Das zahlt <strong>500.000 $</strong> bei jeder Rendite.""",
    44: """Nachsteuer-Einkommen auf 500.000 $ nach Rendite""",
    45: """Rendite""",
    46: """Brutto pro Jahr""",
    47: """Pro Jahr nach Steuern""",
    48: """Pro Monat nach Steuern""",
    49: """Bei 4 % Rendite erzeugt 500.000 $ genau 20.000 $ Bruttodividende — der Punkt, an dem Südkoreas Schwelle zur Gesamtbesteuerung beginnt.""",
    50: """3. Wo die Steuer abgezogen wird""",
    51: """
            Die Ausschüttung eines US-gelisteten ETF wird dort besteuert, wo Sie leben, mit dem Satz, den Konto und Einkommen vorgeben.
            Die Voreinstellung dieses Rechners ist 15 %, etwa die Mitte der 0/15/20-%-Spanne für qualifizierte Dividenden. Drei Dinge
            entscheiden, was Sie tatsächlich zahlen.
          """,
    52: """<strong>Das Konto</strong> — in einem IRA oder 401(k) geht bei der Dividende keine Steuer ab; in einem Roth ist die Auszahlung steuerfrei. In einem steuerpflichtigen Konto wird die Steuer für das Jahr fällig.""",
    53: """<strong>Qualifiziert oder gewöhnlich</strong> — „qualifizierte“ Dividenden werden je nach Stufe mit 0/15/20 % besteuert, sofern die Haltedauer erfüllt ist. Ausschüttungen aus Optionsprämien und zinsähnlichen Quellen werden stattdessen mit dem Grenzsteuersatz besteuert.""",
    54: """<strong>Zusatzsteuern und Schwellen</strong> — die 3,8 % Net Investment Income Tax gilt oberhalb bestimmter Einkommen, und Staatensteuer kann dazukommen.""",
    55: """
            Eine Annahme von 15 % ist also eine Planungszahl, kein Versprechen. In einem Roth IRA ist der Satz 0 % und das für dieselben
            3.000 $ nötige Kapital fällt bei 3 % Rendite auf 1,2 Mio. $.
          """,
    56: """Wenn Sie in Südkorea erklären""",
    57: """
              In Südkorea ansässige Personen treffen 15,4 % Quellensteuer (14 % Einkommensteuer plus lokal). Ausschüttungen US-gelisteter
              ETFs werden in den USA nach Abkommen mit 15 % einbehalten, und weil das über Koreas 14 % Einkommensteuersatz liegt, greift
              unterhalb der Schwelle von 20 Mio. ₩ Finanzeinkommen keine weitere koreanische Quellensteuer. Darüber addiert die
              Gesamtbesteuerung den Überschuss zum übrigen Einkommen und verrechnet die Differenz in der Erklärung im Mai.
            """,
    58: """4. SCHD und JEPI zahlen nicht dieselbe Art von Dividende""",
    59: """
            Stand 8. Dezember 2026 sehen die beiden Fonds so aus. JEPIs Rendite ist mehr als doppelt so hoch wie die von SCHD, und
            woher dieser Unterschied kommt, ist der Punkt.
          """,
    60: """SCHD und JEPI im Vergleich nach Rendite, Kosten und Gesamtrendite""",
    64: """Rendite der letzten 12 Monate""",
    66: """<strong>8,16 %</strong> (Ausschüttungsrate 8,70 %)""",
    67: """Ausschüttungsrhythmus""",
    68: """Vierteljährlich""",
    69: """Monatlich""",
    70: """Kostenquote""",
    71: """Gesamtrendite der letzten 12 Monate""",
    72: """Quelle der Ausschüttung""",
    73: """Unternehmensdividenden""",
    74: """Dividenden + Optionsprämie (kann Kapitalrückgabe enthalten)""",
    75: """Schluss vom 8. Dezember 2026: SCHD 35,57 $, JEPI 56,40 $. Rendite und Ausschüttungsrate bewegen sich monatlich mit Preis und Ausschüttung und unterscheiden sich leicht je Anbieter.""",
    76: """
            JEPIs 8 % sind nicht <strong>Gewinn, den Unternehmen erwirtschaftet und ausgeschüttet haben</strong>: Es mischt Prämien aus dem
            Verkauf von S&amp;P-500-Call-Optionen mit etwas Kapitalrückgabe. In einem steigenden Markt kommt das verkaufte Aufwärtspotenzial
            nie zurück, die Gesamtrendite ist also niedriger — tatsächlich brachte SCHD 33,49 % über das letzte Jahr gegen JEPIs 6,93 %.
            <strong>Eine hohe Ausschüttungsrate ist nicht dasselbe wie viel verdienen.</strong>
          """,
    77: """
            Acht Prozent auf das Ziel von 3.000 $ senken das nötige Kapital auf 529.412 $. Dafür akzeptieren Sie, dass das Kapital selbst
            erodieren kann, durch <strong>Ausschüttungskürzungen und Kursrückgänge</strong>. Ein Dividendenwachstums-ETF mit 3 % braucht
            1,41 Mio. $, hält aber Unternehmen, die ihre Dividende jedes Jahr erhöhen, das Einkommen selbst wächst also mit der Zeit.
          """,
    78: """5. Die Steuerschwelle verändert die Rechnung""",
    79: """
            42.353 $ Bruttodividende liegen deutlich über der Einkommenshöhe, ab der für die meisten Steuerpflichtigen Zusatzsteuern und
            höhere Stufen beginnen. Das ganze Ziel aus Dividenden zu füllen <strong>überschreitet also immer eine Schwelle</strong>, welche
            Rendite Sie auch ansetzen — und an diesem Punkt ändert sich die Rechnung erneut.
          """,
    80: """<strong>Unterhalb der Schwelle</strong> ist die Voreinstellung von 15 % eine faire Schätzung; <strong>darüber</strong> trifft ein Teil des Einkommens einen höheren Grenzsteuersatz oder die 3,8-%-Zusatzsteuer.""",
    81: """Bereits einbehaltene Steuer ist eine Vorauszahlung, beim Erklären wird also nur die <strong>Differenz</strong> verrechnet.""",
    82: """In Korea liegt die Grenze bei 20 Mio. ₩ Finanzeinkommen; bei 4 % Rendite sind das 500 Mio. ₩ Kapital, und das verwandelt den Satz von 15,4 % in 20–40 %.""",
    83: """Weil ein IRA oder Roth die jährliche Steuer ganz entfernt, ist die Kontoentscheidung oft wichtiger als die Fondsauswahl.""",
    84: """
            Wer von Dividenden lebt, für den heißt das Überschreiten der Schwelle „der Satz steigt“. Mit Gehalt daneben wird die
            Dividende mit Ihrem <strong>Grenz</strong>satz besteuert, die reale Last unterscheidet sich also stark je Person. Die Tabellen
            hier wenden einen Satz an; oberhalb der Schwelle wird das tatsächliche Einkommen niedriger sein als dort gezeigt.
          """,
    85: """6. In das richtige Konto legen""",
    86: """Ein steuerbegünstigtes Konto senkt oder schiebt die Steuer auf dieselbe Dividende auf. Welches Konto den Fonds halten kann, ist die Einschränkung.""",
    87: """Kontoarten und wie ihre Dividendensteuer funktioniert""",
    88: """Konto""",
    89: """Steuer auf die Dividende""",
    90: """Zugriff""",
    91: """Steuerpflichtiges Depot""",
    92: """Jährliche Steuer mit dem qualifizierten oder gewöhnlichen Satz""",
    93: """Jederzeit""",
    94: """Traditionelles IRA / 401(k)""",
    95: """Aufgeschoben; bei Auszahlung als ordentliches Einkommen besteuert""",
    96: """Strafe vor 59½ außer in bestimmten Fällen""",
    97: """Roth IRA""",
    98: """<strong>Keine</strong> bei qualifizierten Auszahlungen""",
    99: """Beiträge zugänglich; Erträge nach 59½""",
    100: """Koreas Rentensparen / ISA""",
    101: """Aufgeschoben oder 9,9 % separate Besteuerung über einem Freibetrag""",
    102: """ISA drei Jahre; Rente bis Alter 55""",
    103: """Die Pläne unterscheiden sich: Viele 401(k)-Pläne bieten diese Fonds nicht, ein selbstverwaltetes IRA kann es meist.""",
    104: """
            Die praktische Aufteilung ist, die höchstverzinslichen, steuerlich ineffizientesten Ausschüttungen in das steuerbegünstigte
            Konto zu legen und den breiten Dividendenfonds mit geringem Umschlag in das steuerpflichtige. Beide brauchen Geld, das Sie
            nicht sofort ausgeben.
          """,
    105: """7. Vier Risiken bei Dividenden-ETFs""",
    106: """<strong>Ausschüttungskürzungen</strong> — weniger Gewinn heißt weniger Dividende, und Covered-Call-Ausschüttungen schwanken stärker. JEPIs Monatsausschüttung stieg 2022 auf 0,62 $ je Anteil und fiel später auf 0,34–0,45 $ zurück.""",
    107: """<strong>Der Wechselkurs</strong> — eine 5-prozentige Bewegung Ihrer Währung verändert das erhaltene Einkommen um 5 %, und in manchen Jahren zählt FX mehr als die Rendite.""",
    108: """<strong>Kursbewegungen</strong> — 3 % Dividende bei 10 % Kursrückgang ist eine negative Gesamtrendite. Eine Dividende schützt kein Kapital.""",
    109: """<strong>Kapitalrückgabe</strong> — ist ein Teil einer Ausschüttung als ROC eingestuft, ist die Steuer niedriger, aber das investierte Kapital kleiner. Eine Ausschüttungsrate von 8 % ist nicht automatisch eine Rendite von 8 %.""",
    110: """8. Die Reihenfolge""",
    111: """<strong>Das Ziel nach Steuern aufschreiben.</strong> Sind 3.000 $ Ihre Lebenskosten, sind es 3.000 $ nach Steuern — und allein das verschiebt die Kapitalzahl um etwa 20 %.""",
    112: """<strong>Die Rendite vorsichtig ansetzen.</strong> Bei SCHD-ähnlichen 3 % brauchen Sie 1,41 Mio. $, bei 8 % etwa 530.000 $. Je höher die angenommene Rendite, desto kleiner wirkt das Kapital und desto größer das Risiko.""",
    113: """<strong>Die Schwelle zuerst ausrechnen.</strong> Wissen Sie, ab welchem Einkommen Ihr Satz springt und welches Kapital das erzeugt.""",
    114: """<strong>Die steuerbegünstigten Konten vor dem steuerpflichtigen füllen</strong> — und in Korea Rentensparen, dann ISA, dann das normale Konto.""",
    115: """<strong>Die Dividende neu rechnen.</strong> Rendite und Kapital ändern sich jedes Jahr; ändern Sie die Zahlen im Rechner unten.""",
    116: """9. Grenzen dieses Artikels""",
    117: """<strong>Renditen sind nicht fest.</strong> Die 2,97 % und 8,16 % sind Werte der letzten zwölf Monate zum 8. Dezember 2026 und werden sich ändern.""",
    118: """<strong>Ein Steuersatz ist nicht die ganze Geschichte.</strong> Oberhalb der Schwellen hängt die reale Last von Ihrem übrigen Einkommen ab, und die Behandlung als qualifiziert oder gewöhnlich entscheidet viel.""",
    119: """<strong>Gebühren und FX sind ausgeschlossen.</strong> Reale Eingänge sind um die Wechselkursspanne und die Kostenquote niedriger.""",
    120: """<strong>Steuerrecht ändert sich.</strong> Sätze, Schwellen und Kontoregeln bewegen sich mit der Gesetzgebung; prüfen Sie vor dem Zeichnen.""",
    121: """
            <strong>Wichtig</strong> — Dieser Artikel dient nur der Information und ist keine Anlage- oder Steuerberatung. Die genannten
            ETFs und Zahlen sind Referenzwerte aus öffentlichen Quellen und können von laufenden Kursen abweichen. Dividenden sind nicht
            garantiert und Kapital kann verloren gehen. Die Steuer hängt von individuellen Umständen ab, prüfen Sie daher die Hinweise der
            Steuerbehörde oder eine qualifizierte Steuerfachperson vor der Erklärung. Jede Anlageentscheidung und ihr Ergebnis liegen bei
            Ihnen.
          """,
    122: """Primärquellen und Stichtag""",
    123: """<a href="https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=70819&mi=2298" target="_blank" rel="noopener">National Tax Service — Finanzeinkommen (Zinsen &amp; Dividenden)</a>""",
    124: """<a href="https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7703&mi=2356" target="_blank" rel="noopener">National Tax Service — Quellensteuersätze</a> (Dividenden 14 %, 15,4 % mit lokaler Steuer)""",
    125: """<a href="https://www.law.go.kr/LSW/lsLinkProc.do?joNo=009118&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11" target="_blank" rel="noopener">Koreanisches Rechtsinformationszentrum — Gesetz zur Begrenzung der Sonderbesteuerung, Art. 91-18 (ISA)</a>""",
    126: """<a href="https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95" target="_blank" rel="noopener">Koreanisches Rechtsinformationszentrum — Einkommensteuergesetz</a>""",
    127: """<a href="https://www.moef.go.kr/" target="_blank" rel="noopener">Ministerium für Wirtschaft und Finanzen</a> — Pressemitteilungen zu Steueränderungen""",
    128: """Sätze und Grenzen spiegeln Gesetz und NTS-Hinweise, geprüft am <strong>11. Dezember 2026</strong>. Steuerrecht ändert sich; prüfen Sie den Originaltext vor Erklärung oder Zeichnung.""",
    131: """
            <a class="related-item" href="/en/guides/dividend-tax-isa.html"><span>GUIDE 17</span><strong>Südkoreas 15,4 % Dividendensteuer, die 20-Mio.-₩-Schwelle und ISA-Entlastung</strong></a>
            <a class="related-item" href="/en/guides/pension-isa-sp500-vs-btc-etf.html"><span>GUIDE 23</span><strong>Rente und ISA: S&amp;P 500 gegen einen Bitcoin-Spot-ETF, nach Steuern</strong></a>
            <a class="related-item" href="/en/cashflow.html"><span>TOOL</span><strong>Rechner für ein monatliches Dividenden-Cashflow-Ziel</strong></a>
          """,
    133: """<a href="#calc">1. Welches Kapital brauchen 3.000 $ im Monat?</a>""",
    134: """<a href="#table">2. Kapital nach Rendite und festes Kapital</a>""",
    135: """<a href="#wh">3. Wo die Steuer abgezogen wird</a>""",
    136: """<a href="#yield">4. SCHD und JEPI zahlen nicht dasselbe</a>""",
    137: """<a href="#limit">5. Die Steuerschwelle verändert die Rechnung</a>""",
    138: """<a href="#account">6. Das richtige Konto</a>""",
    139: """<a href="#risk">7. Vier Risiken bei Dividenden-ETFs</a>""",
    140: """<a href="#order">8. Die Reihenfolge</a>""",
    141: """<a href="#limits">9. Grenzen dieses Artikels</a>""",
    142: """Der Cashflow-Rechner addiert Einzahlungen, DRIP und eine Jahrestabelle.""",
    143: """<a href="/en/cashflow.html?preset=dividend">Den Rechner öffnen →</a>""",
}
