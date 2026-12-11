# -*- coding: utf-8 -*-
"""Südkoreas 22 % Krypto-Steuer /de/guides/crypto-tax-22-percent-guide.html — Deutsch."""

ATTRS = {
    "title": """Südkoreas 22 % Krypto-Steuer: Formel und Checkliste | BT Cycle""",
    "meta:description": """Koreas Krypto-Steuer ab 1. Januar 2029: 22 % nach 2,5 Mio. Won Freibetrag, Verlustverrechnung, dreijähriger Verlustvortrag und die Bewertungsregel für 2028.""",
    "meta:og:title": """Südkoreas 22-%-Krypto-Steuer: Formel, Freibetrag und Checkliste""",
    "meta:og:description": """Koreas Krypto-Steuer ab 1. Januar 2029: 22 % nach 2,5 Mio. Won Freibetrag, Verlustverrechnung, dreijähriger Verlustvortrag und die Bewertungsregel für 2028.""",
    "meta:twitter:title": """Südkoreas 22-%-Krypto-Steuer: Formel, Freibetrag und Checkliste""",
    "meta:twitter:description": """Koreas Krypto-Steuer ab 1. Januar 2029: 22 % nach 2,5 Mio. Won Freibetrag, Verlustverrechnung, dreijähriger Verlustvortrag und die Bewertungsregel für 2028.""",
}

LD = {
    "South Korea's 22% crypto tax: the formula, the allowance and the checklist": """Südkoreas 22-%-Krypto-Steuer: Formel, Freibetrag und Checkliste""",
    "Korea's crypto tax from 1 January 2029: 22% after a 2.5 million won allowance, loss netting, three-year carry-forward and the 2028 valuation rule.":
        """Koreas Krypto-Steuer ab 1. Januar 2029: 22 % nach 2,5 Mio. Won Freibetrag, Verlustverrechnung, dreijähriger Verlustvortrag und die Bewertungsregel für 2028.""",
    "BitCycleLab operator": """Betreiber von BitCycleLab""",
}

PAGE = {
    14: """Steuern &amp; Konten""",
    15: """Südkoreas 22-%-Krypto-Steuer: Formel, Freibetrag und Checkliste""",
    19: """
            Zuerst die Schlussfolgerung: <strong>Stand Dezember 2026 hat die Krypto-Kapitalertragsteuer noch nicht begonnen, und der
            Starttermin wurde auf den 1. Januar 2029 verschoben.</strong> Am 2. Dezember 2026 beschloss die Nationalversammlung eine
            Einkommensteueränderung, die den Start 2027 um zwei Jahre verschiebt — die vierte Verschiebung. Dieser Guide legt die ab 2029
            geltende 22-%-Struktur und die Entlastungen dar, auf die Sie sich jetzt vorbereiten können. Weil sich sowohl Starttermin als auch
            Verlustregeln kürzlich geändert haben, prüfen Sie vor dem Verkauf Verkündungsstand und Inkrafttreten.
          """,
    20: """Dieser Artikel beschreibt <strong>südkoreanisches</strong> Steuerrecht. Eine Notiz am Ende behandelt, wie die USA dieselben Gewinne behandeln.""",
    21: """
            <a class="btn btn-sm" href="/en/cashflow.html?preset=btc">Simulator für Bitcoin-Auszahlung →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/btc-etf-vs-spot.html">Steuer bei Spot gegen ETF →</a>
          """,
    22: """1. Der Starttermin und die erste Erklärung""",
    23: """Südkoreas Zeitplan für die Krypto-Steuer""",
    25: """Detail""",
    26: """Starttermin""",
    27: """<strong>1. Januar 2029</strong> — am 2. Dezember 2026 von der Nationalversammlung beschlossen (zwei Jahre Verschiebung), noch nicht verkündet""",
    28: """Steuerzeitraum""",
    29: """Übertragungen und Verleih vom 1. Januar bis 31. Dezember 2029""",
    30: """Erste Erklärung""",
    31: """<strong>Mai 2030</strong>, als sonstige Einkünfte im Rahmen der Gesamteinkommensteuer erklärt""",
    32: """Methode""",
    33: """Sonstige Einkünfte, <strong>separat besteuert</strong> — nicht zum übrigen Einkommen addiert""",
    34: """Satz""",
    35: """20 % Einkommensteuer + 2 % lokale Einkommensteuer = <strong>22 %</strong>""",
    36: """Grundfreibetrag""",
    37: """<strong>2,5 Mio. ₩</strong> pro Jahr (beibehalten)""",
    38: """Verluste""",
    39: """Verrechnung im selben Jahr, plus ein neuer <strong>dreijähriger Verlustvortrag</strong> von Nettoverlusten""",
    40: """
              Bis die Änderung verkündet ist, bleibt das Inkrafttreten im Gesetz der 1. Januar 2027. Stand 9. Dezember 2026 ist sie nicht
              verkündet, prüfen Sie beides im Moment des Verkaufs erneut.
            """,
    41: """
            Ein häufiges Missverständnis ist „die Steuer beginnt nächstes Jahr“. Das tut sie nicht. Besteuert werden nur Übertragungen und
            Verleih <strong>am oder nach dem 1. Januar 2029</strong>, die erste Erklärung ist im Mai 2030. Vorher realisierte Gewinne liegen
            außerhalb dieser Steuer. Für Coins, die beim Steuerstart bereits gehalten werden, gilt eine Sonderregel zum Anschaffungswert
            (Abschnitt 6).
          """,
    42: """2. Was besteuert wird""",
    43: """<strong>Übertragungen</strong> — nicht nur der Verkauf von Bitcoin gegen Won, sondern auch <strong>der Tausch von Bitcoin gegen Ether, USDT oder andere Krypto</strong>.""",
    44: """<strong>Verleih</strong> — die Gebühr, die Sie für verliehene Krypto erhalten. Die Rückgabe des Kapitals ist kein Einkommen.""",
    45: """<strong>Nicht besteuert</strong> — das bloße Halten. Steigt der Preis und Sie verkaufen oder tauschen nicht, entsteht keine Steuer; sie trifft <strong>realisierte</strong> Gewinne, keine Buchgewinne.""",
    46: """<strong>Einkünfte anderer Art</strong> — Staking, Airdrops und Mining können je nach Auszahlungsform anders eingeordnet werden; prüfen Sie die Hinweise der Behörde.""",
    47: """3. Die 22-%-Rechnung in vier Schritten""",
    48: """Steuer = (Einnahmen − notwendige Ausgaben − 2,5 Mio. ₩) × 22 %""",
    49: """
              ① Einnahmen = Erlös aus der Übertragung + Verleihgebühren<br>
              ② Notwendige Ausgaben = Anschaffungskosten + Neben kosten der Anschaffung und Übertragung (Börsen-, Netzwerkgebühren)<br>
              ③ Den Freibetrag von 2,5 Mio. ₩ abziehen, um die Bemessungsgrundlage zu erhalten<br>
              ④ Bemessungsgrundlage × 22 % (20 % Einkommensteuer + 2 % lokale Steuer)
            """,
    50: """
            Entscheidend ist, dass <strong>die Steuer auf dem verbleibenden Gewinn liegt, nicht auf der ganzen Transaktion</strong>. Kauf
            zu 10 Mio. ₩, Verkauf zu 30 Mio. ₩, und Sie zahlen nicht 22 % von 30 Mio. ₩ (6,6 Mio. ₩), sondern 22 % des Gewinns nach Kosten
            und Freibetrag.
          """,
    51: """4. Was der Freibetrag von 2,5 Mio. ₩ wert ist""",
    52: """
            Der Freibetrag bedeutet „die ersten 2,5 Mio. ₩ Gewinn im Jahr sind steuerfrei“. Bei kleinen Gewinnen ist das die ganze
            Geschichte. Hier dieselben 10 Mio. ₩ Investition zu verschiedenen Verkaufspreisen.
          """,
    53: """Gewinn, Bemessungsgrundlage, Steuer und Gewinn nach Steuern je Verkaufspreis""",
    54: """Kauf → Verkauf""",
    55: """Gewinn""",
    56: """Bemessungsgrundlage""",
    57: """Steuer (22 %)""",
    58: """Gewinn nach Steuern""",
    77: """Vorausgesetzt werden 100.000 ₩ Gebühren, eine Person, ein Steuerjahr. Liegt der Gewinn bei 2,5 Mio. ₩ oder darunter, ist die Bemessungsgrundlage null und es entsteht keine Steuer.""",
    78: """
            Bei 20 Mio. ₩ Gewinn und 3,83 Mio. ₩ Steuer liegt der effektive Satz bei 19,2 % des Gewinns — so viel senkt der Freibetrag. Je
            größer der Gewinn, desto näher kommt der effektive Satz an 22 %.
          """,
    79: """5. Verrechnung funktioniert nur zwischen Krypto-Assets""",
    80: """
            Haben Sie im Jahr mehrere Coins gehandelt, werden <strong>Gewinne und Verluste verrechnet</strong>. 10 Mio. ₩ Gewinn mit
            Bitcoin und 6 Mio. ₩ Verlust mit Ether ergeben 4 Mio. ₩ Einkommen, besteuert nur auf 1,5 Mio. ₩ nach dem Freibetrag.
          """,
    81: """<strong>Verrechnet</strong> — Krypto-zu-Krypto-Gewinne und -Verluste im selben Jahr.""",
    82: """<strong>Vorgetragen</strong> — ein Nettoverlust ab 2029 kann, wenn erklärt, <strong>drei Folgejahre</strong> von Krypto-Einkommen abgezogen werden. Diese Regel ist neu in der Änderung.""",
    83: """<strong>Nicht verrechnet</strong> — Verluste aus Aktien, Fonds oder Immobilien, oder Arbeits- und Gewerbeeinkommen. Krypto-Verluste lassen sich auch nicht gegen Aktiengewinne stellen.""",
    84: """6. Wie der Anschaffungswert festgelegt wird""",
    85: """
            Je höher der Anschaffungswert, desto niedriger die Steuer. Krypto-Aufzeichnungen sind über Börsen und Wallets verstreut, wie es
            bei Aktien nicht der Fall ist, und hier passieren die meisten Fehler.
          """,
    86: """Methoden zur Bestimmung des Anschaffungswerts""",
    87: """Situation""",
    88: """Anschaffungswert""",
    89: """Normal (Aufzeichnungen vorhanden)""",
    90: """Kosten plus Nebenkosten, nach der <strong>gewichteten Durchschnittsmethode</strong>""",
    91: """Vor dem Starttermin gehalten""",
    92: """Der <strong>höhere</strong> von Marktpreis am <strong>31. Dezember 2028</strong> und tatsächlichen Kosten""",
    93: """Kosten nicht feststellbar""",
    94: """Ein fester Prozentsatz des Verkaufspreises (bis 50 %) wird als Ausgabe anerkannt, ohne separate Nebenkosten""",
    95: """Der Marktpreis ist der Durchschnitt der von jeder Börse um 00:00 Uhr am 1. Januar 2029 veröffentlichten Preise. Die Tests und Prozentsätze stehen in der Durchführungsverordnung.""",
    96: """
            Die Vorstart-Regel <strong>setzt den Buchgewinn praktisch zurück</strong>. Ist zu 8 Mio. ₩ gekaufter Bitcoin Ende 2028 20 Mio. ₩
            wert, wird der Anschaffungswert mit 20 Mio. ₩ anerkannt; ein Verkauf zu 30 Mio. ₩ in 2029 lässt nur 10 Mio. ₩ steuerbaren
            Gewinn.
          """,
    97: """
            Was jetzt zu tun ist: <strong>Menge und Preis zum 31. Dezember 2028 mit Belegen festhalten</strong>. Bewahren Sie
            Börsen-Screenshots, Trade-CSVs und Wallet-Stände auf. Später lässt sich das nicht rekonstruieren. Verschiebt sich der Starttermin
            erneut, verschiebt sich auch das Referenzdatum, wiederholen Sie die Übung also an jedem Jahresende.
          """,
    98: """7. In Bezug auf die Nachsteuerrendite""",
    99: """22 % heißt „22 % des Gewinns“, nicht „22 % des Kapitals“. Unten, ausgehend von 10 Mio. ₩, zu verschiedenen Ausstiegspreisen.""",
    100: """Rendite vor und nach Steuern je Ausstiegspreis""",
    101: """Verkaufspreis""",
    102: """Rendite vor Steuern""",
    103: """Steuer""",
    104: """Gewinn nach Steuern""",
    105: """Rendite nach Steuern""",
    106: """14 Mio. ₩""",
    110: """20 Mio. ₩""",
    114: """30 Mio. ₩""",
    118: """Vorausgesetzt werden 100.000 ₩ Gebühren und Verkäufe nach 2029. Die Steuer nimmt 3 bis 40 Prozentpunkte von der Rendite, bei Verlust entsteht keine Steuer.""",
    119: """8. Die Checkliste zum Steuersparen""",
    120: """<strong>Verluste vor Jahresende realisieren</strong> — in einem Gewinnjahr auch die verlierenden Coins schließen und verrechnen. Ein erklärter Nettoverlust wird drei Jahre vorgetragen; nicht erklärt ist er verloren.""",
    121: """<strong>Den Freibetrag von 2,5 Mio. ₩ jedes Jahr nutzen</strong> — über mehrere Jahre zu verkaufen nutzt ihn jährlich, doch das Kursrisiko des Wartens wächst.""",
    122: """<strong>Belege zu Beständen und Preisen am Referenzdatum aufbewahren</strong> — die Grundlage der Vorstart-Anschaffungsregel. Ende 2028 je Börse und je Wallet erfassen.""",
    123: """<strong>Gebührenbelege aufbewahren</strong> — Börsen-, Netzwerk- und Umtauschgebühren sind notwendige Ausgaben. Fünf Jahre aufbewahren.""",
    124: """<strong>Einen Tausch nicht für ein Nicht-Ereignis halten</strong> — in USDT zu wechseln oder in einen anderen Coin zu tauschen ist eine Übertragung, der Gewinn geht in das Jahreseinkommen.""",
    125: """<strong>Unterlagen von Auslandsbörsen und privaten Wallets zusammentragen</strong> — koreanische Börsendaten allein ergeben nicht den vollen Anschaffungswert; Wallet-Bewegungen müssen ergänzt werden.""",
    126: """<strong>Schenkungen sind ein eigenes Regime</strong> — Schenkungsteuer ist nicht Kapitalertragsteuer. Prüfen Sie nach einer Schenkung, ob der Anschaffungswert vom Schenker übergeht.""",
    127: """9. Fünf häufige Missverständnisse""",
    128: """<strong>„22 % des ganzen Gewinns“</strong> — Nein: Es gilt für die Bemessungsgrundlage nach dem Freibetrag von 2,5 Mio. ₩.""",
    129: """<strong>„Ich zahle ab nächstes Jahr“</strong> — Stand Dezember 2026 hat es nicht begonnen. Der Beschluss vom 2. Dezember 2026 lässt es für <strong>Übertragungen 2029</strong> gelten (noch nicht verkündet).""",
    130: """<strong>„Ich kann es gegen Aktienverluste verrechnen“</strong> — Nur Krypto gegen Krypto, und der dreijährige Vortrag bleibt im Krypto-Einkommen.""",
    131: """<strong>„Ein Rentenkonto oder ISA schützt es“</strong> — Beide können Krypto nicht direkt halten, und in Korea ist kein Bitcoin-Spot-ETF gelistet.""",
    132: """<strong>„Auslandsbörsen sind unsichtbar“</strong> — Auslandstrades einer ansässigen Person sind erklärungspflichtig; keine Erklärung bringt Strafen.""",
    133: """10. Grenzen dieses Artikels""",
    134: """<strong>Der Starttermin kann sich erneut verschieben.</strong> Ein für 2027 fälliges Gesetz wurde durch den Beschluss vom 2. Dezember 2026 auf 2029 verschoben und ist nicht verkündet; Aufhebung und weitere Verschiebung werden weiter diskutiert. Behandeln Sie es nicht als endgültig — prüfen Sie die Hinweise der Steuerbehörde.""",
    135: """<strong>Details hängen an der Durchführungsverordnung.</strong> Der Test „Kosten nicht feststellbar“, der Umfang der Ausgaben, die Erklärungsmethode beim Vortrag und die Behandlung von Staking oder Airdrops stehen in untergesetzlichen Regelungen. Die Regierung will die Detailregeln in der ersten Hälfte 2028 veröffentlichen.""",
    136: """<strong>Krankenversicherung und andere Systeme sind getrennt</strong> — Status als Unterhaltsberechtigter und Beitragsbemessungen können sich mit erklärtem Einkommen ändern.""",
    137: """<strong>Dies spiegelt den 9. Dezember 2026.</strong> Steuerrecht ändert sich jedes Jahr.""",
    138: """Wenn Sie in den Vereinigten Staaten erklären""",
    139: """
              Die USA besteuern Krypto bereits: Es gilt als Vermögen, ein Verkauf oder Tausch ist also ein steuerbares Ereignis und Gewinne
              sind Kapitalgewinne — kurzfristig zum ordentlichen Satz, langfristig zu 0/15/20 % mit 3,8 % Net Investment Income Tax über den
              Schwellen. Einen Jahresfreibetrag gibt es nicht, und anders als bei Wertpapieren gilt für Krypto derzeit keine Wash-Sale-Regel,
              Verluste zu realisieren und zurückzukaufen ist also ein anerkannter Planungsschritt. Halten Sie die Kostenbasis für jeden Kauf
              fest; die Erklärung erfolgt je Wallet und je Börse.
            """,
    140: """
            <strong>Wichtig</strong> — Dieser Artikel dient nur der Information und ist keine Steuerberatung. Das Krypto-Steuerregime kann
            sich durch Gesetzgebung und Durchführungsverordnungen ändern; prüfen Sie die Hinweise der Steuerbehörde und eine qualifizierte
            Steuerfachperson vor der Erklärung. Krypto-Werte können ihren gesamten Wert verlieren; jede Anlageentscheidung und ihr Ergebnis
            liegen bei Ihnen.
          """,
    141: """Primärquellen und Stichtag""",
    142: """<a href="https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EC%86%8C%EB%93%9D%EC%84%B8%EB%B2%95" target="_blank" rel="noopener">Koreanisches Rechtsinformationszentrum — Einkommensteuergesetz</a> (Vorschriften zu Einkünften aus virtuellen Vermögenswerten)""",
    143: """<a href="https://www.moef.go.kr/" target="_blank" rel="noopener">Ministerium für Wirtschaft und Finanzen</a> — Zeitplan und Verschiebungsmitteilungen zur Besteuerung virtueller Vermögenswerte""",
    144: """<a href="https://www.nts.go.kr/" target="_blank" rel="noopener">National Tax Service</a> — Hinweise und Formulare zur Steuer auf virtuelle Vermögenswerte""",
    145: """Inkrafttreten und Freibeträge spiegeln den Stand vom <strong>11. Dezember 2026</strong> und können sich mit der Gesetzgebung ändern. Bestätigen Sie es vor der Erklärung beim NTS.""",
    148: """
            <a class="related-item" href="/en/guides/btc-etf-vs-spot.html"><span>GUIDE 16</span><strong>Bitcoin direkt oder US-Spot-ETF: Gebühren, Steuer und Verwahrung</strong></a>
            <a class="related-item" href="/en/guides/pension-isa-sp500-vs-btc-etf.html"><span>GUIDE 23</span><strong>Rente und ISA: S&amp;P 500 gegen einen Bitcoin-Spot-ETF, nach Steuern</strong></a>
            <a class="related-item" href="/en/cashflow.html?preset=btc"><span>TOOL</span><strong>Simulator für langfristige Bitcoin-Auszahlung</strong></a>
          """,
    150: """<a href="#when">1. Starttermin und erste Erklärung</a>""",
    151: """<a href="#what">2. Was besteuert wird</a>""",
    152: """<a href="#formula">3. Die 22-%-Rechnung in vier Schritten</a>""",
    153: """<a href="#deduct">4. Was der Freibetrag wert ist</a>""",
    154: """<a href="#netting">5. Verrechnung nur zwischen Krypto</a>""",
    155: """<a href="#cost">6. Wie der Anschaffungswert festgelegt wird</a>""",
    156: """<a href="#rate">7. Nachsteuerrendite</a>""",
    157: """<a href="#checklist">8. Die Checkliste zum Steuersparen</a>""",
    158: """<a href="#myth">9. Fünf häufige Missverständnisse</a>""",
    159: """<a href="#limits">10. Grenzen dieses Artikels</a>""",
    160: """Die Bitcoin-Voreinstellung im Cashflow-Rechner rechnet eine gestaffelte Auszahlung durch.""",
    161: """<a href="/en/cashflow.html?preset=btc">Den Simulator öffnen →</a>""",
}
