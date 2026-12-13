# -*- coding: utf-8 -*-
import re
"""Anleitung: Bitcoin in die eigene Wallet /de/guides/bitcoin-wallet-transfer.html (Quelle: en/guides/bitcoin-wallet-transfer.html)"""

ATTRS = {
    "title": """Bitcoin in die eigene Wallet in 4 Schritten, Bild für Bild | BT Cycle""",
    "meta:description": """Bitcoin von der Börse in die eigene Wallet (BlueWallet, Ledger) — Bild für Bild. Gebührenvergleich, die Prüfung auf das Bitcoin-Netzwerk, ein kleiner Testbetrag und die Aufbewahrung der Seed-Phrase in vier Schritten, denen Sie allein an den Bildern folgen können.""",
    "meta:keywords": """Bitcoin senden, Börse Auszahlung, Binance Auszahlungsgebühr, Wallet Übertragung, BlueWallet empfangen, Bitcoin Netzwerk, Travel Rule, Seed Phrase, Self-Custody""",
    "meta:author": """Chiyong Kim | Betreiber von BT Cycle""",
    "meta:og:title": """Bitcoin in die eigene Wallet in 4 Schritten, Bild für Bild""",
    "meta:og:description": """Netzwerk auf Bitcoin lassen, mit 10–20 $ testen, Seed-Phrase auf Papier. Eine Anleitung, der Sie an den Bildern folgen, mit Gebührenvergleich der Börsen.""",
    "meta:twitter:title": """Bitcoin in die eigene Wallet in 4 Schritten""",
    "meta:twitter:description": """Eine Anleitung mit Bildern, dem Gebührenvergleich der Börsen und der Netzwerkfalle, die Coins kostet.""",
}

ALTS = {
    "On this page": """Auf dieser Seite""",
}

LD = {
    "How to move Bitcoin to your own wallet in 4 steps, screen by screen": """Bitcoin in die eigene Wallet in 4 Schritten, Bild für Bild""",
    "The order for moving bitcoin from an exchange to your own wallet, drawn screen by screen: a fee comparison, the Bitcoin network check, a small test transfer and seed-phrase storage.":
        """Die Reihenfolge, mit der Bitcoin von der Börse in die eigene Wallet kommen, Bild für Bild: Gebührenvergleich, Prüfung des Bitcoin-Netzwerks, kleiner Testbetrag und Aufbewahrung der Seed-Phrase.""",
    "Moving coins to your wallet": """Coins in die eigene Wallet übertragen""",
    "Move bitcoin from an exchange to your own wallet": """Bitcoin von der Börse in die eigene Wallet übertragen""",
    "Four steps that move bitcoin from an exchange to your own wallet safely: copy the address, check the network, test with a small amount, then send the rest and store the seed phrase.":
        """Vier Schritte, mit denen Bitcoin sicher von der Börse in die eigene Wallet kommen: Adresse kopieren, Netzwerk prüfen, mit einem kleinen Betrag testen, dann den Rest senden und die Seed-Phrase verwahren.""",
    "Copy the bc1q receiving address from the wallet app": """Die bc1q-Empfangsadresse in der Wallet-App kopieren""",
    "In a wallet such as BlueWallet or Ledger Live, tap Receive and copy the address that starts with bc1q.":
        """In einer Wallet wie BlueWallet oder Ledger Live auf Empfangen tippen und die Adresse kopieren, die mit bc1q beginnt.""",
    "Check the network says Bitcoin (BTC) on the exchange": """Auf der Börse prüfen, dass das Netzwerk Bitcoin (BTC) ist""",
    "Paste the address on the exchange withdrawal screen and make sure the network is Bitcoin (BTC). BEP-20, ERC-20 or Lightning cannot be recovered.":
        """Die Adresse im Auszahlungsfenster der Börse einfügen und prüfen, dass das Netzwerk Bitcoin (BTC) ist. BEP-20, ERC-20 oder Lightning sind nicht wiederherstellbar.""",
    "Send a small amount first and confirm it arrives": """Zuerst einen kleinen Betrag senden und den Eingang prüfen""",
    "Send $10-20 before the full amount and check that the deposit appears in the wallet. It usually takes 10-30 minutes.":
        """Vor dem vollen Betrag 10–20 $ senden und prüfen, ob der Eingang in der Wallet erscheint. Es dauert meist 10–30 Minuten.""",
    "Send the rest and write the seed phrase on paper": """Den Rest senden und die Seed-Phrase auf Papier schreiben""",
    "Once the test has arrived, send the remaining amount, then write the 12-24 seed words on paper in order and keep the sheets in two separate places.":
        """Ist der Test angekommen, den Rest senden, dann die 12–24 Seed-Wörter der Reihe nach auf Papier schreiben und die Blätter an zwei getrennten Orten aufbewahren.""",
    "Korea's 22% crypto tax — when and how much": """Südkoreas 22 % Krypto-Steuer — wann und wie viel""",
    "Bitcoin: moving it to your own wallet in 4 steps": """Bitcoin in die eigene Wallet in 4 Schritten""",
    "You do not have to read this. <strong>Follow the screen pictures.</strong> One wrong network choice and the coins never come back, so every step is drawn out in order.":
        """Sie müssen das nicht lesen. <strong>Folgen Sie den Bildern.</strong> Ein falsches Netzwerk und die Coins kommen nie zurück — deshalb ist jeder Schritt der Reihe nach gezeichnet.""",
}

# SVG-Beschriftungen der vier Bildschirm-Nachbildungen
POST = [
    # Bild 1
    (r">Copying the receiving address in a wallet app<", ">Die Empfangsadresse in einer Wallet-App kopieren<"),
    (r"On the wallet app's Receive screen, the copy button and the bc1q address beside it are highlighted in green\.",
     "Im Empfangen-Bildschirm der Wallet-App sind die Kopiertaste und die bc1q-Adresse daneben grün hervorgehoben."),
    (r">← Receive<", ">← Empfangen<"),
    (r">My bitcoin address<", ">Meine Bitcoin-Adresse<"),
    (r">Copy address<", ">Adresse kopieren<"),
    (r">Only this address receives · delete the app and the coins stay<", ">Nur diese Adresse empfängt · App löschen, Coins bleiben<"),
    (r">Tap Receive<", ">Auf Empfangen tippen<"),
    (r">At the bottom of the wallet's first screen<", ">Unten im Startbildschirm der Wallet<"),
    (r">bc1q… is your account number<", ">bc1q… ist Ihre Kontonummer<"),
    (r">The QR is for checking; use the text<", ">Der QR dient der Kontrolle; nutzen Sie den Text<"),
    (r">Tap “Copy address”<", ">Auf „Adresse kopieren“ tippen<"),
    (r">Never type it by hand\. One wrong<", ">Niemals abtippen. Ein falsches<"),
    (r">character sends the coins there for good<", ">Zeichen und die Coins sind endgültig dort<"),
    (r">Addresses differ per person, and you can make a new one\.<", ">Adressen sind je Person anders, und man kann eine neue erzeugen.<"),
    (r">A receiving address only receives\. It cannot send\.<", ">Eine Empfangsadresse empfängt nur. Sie kann nicht senden.<"),
    # Bild 2
    (r">Choosing Bitcoin as the network on an exchange withdrawal screen<", ">Bitcoin als Netzwerk im Auszahlungsfenster einer Börse wählen<"),
    (r"An exchange withdrawal screen\. In the network list Bitcoin \(BTC\) is marked green while BEP-20, ERC-20 and Lightning carry a red cross\. The place to paste the bc1q address is marked\.",
     "Ein Auszahlungsfenster einer Börse. In der Netzwerkliste ist Bitcoin (BTC) grün markiert, BEP-20, ERC-20 und Lightning tragen ein rotes Kreuz. Die Stelle für die bc1q-Adresse ist markiert."),
    (r">exchange\.com / withdraw<", ">exchange.com / auszahlen<"),
    (r">Withdraw BTC<", ">BTC auszahlen<"),
    (r">A withdrawal cannot be cancelled once submitted<", ">Eine Auszahlung lässt sich nach dem Absenden nicht stornieren<"),
    (r">Coin</text>", ">Coin</text>"),
    (r">Network</text>", ">Netzwerk</text>"),
    (r">✓ this one<", ">✓ diese hier<"),
    (r">✕ choose this and coins vanish<", ">✕ gewählt, und die Coins sind weg<"),
    (r">Receiving address<", ">Empfangsadresse<"),
    (r">Paste<", ">Einfügen<"),
    (r">Amount<", ">Betrag<"),
    (r">≈ \$15<", ">≈ 15 $<"),
    (r">Submit withdrawal<", ">Auszahlung absenden<"),
    (r">② Does it say Bitcoin\?<", ">② Steht dort Bitcoin?<"),
    (r">Read it with your own eyes<", ">Mit eigenen Augen lesen<"),
    (r">BEP-20 and ERC-20 are other coins<", ">BEP-20 und ERC-20 sind andere Coins<"),
    (r">① Paste the address<", ">① Adresse einfügen<"),
    (r">Make sure no space was<", ">Prüfen, dass vorn und hinten<"),
    (r">picked up at either end<", ">kein Leerzeichen mitkam<"),
    (r">③ Check the amount, submit<", ">③ Betrag prüfen, absenden<"),
    (r">The first transfer stays small<", ">Die erste Übertragung bleibt klein<"),
    (r">The fee is shown as well<", ">Die Gebühr steht daneben<"),
    (r">Binance needs extra care<", ">Bei Binance besonders aufpassen<"),
    (r">The network list has several<", ">Die Netzwerkliste hat mehrere<"),
    (r">entries, so pick BTC \(Bitcoin\)<", ">Einträge, wählen Sie BTC (Bitcoin)<"),
    (r">yourself\. Leaving the default<", ">selbst. Die Voreinstellung zu<"),
    (r">can end in an accident\.<", ">übernehmen endet im Unfall.<"),
    (r">Upbit and Bithumb in Korea support Bitcoin only\.<", ">Upbit und Bithumb in Korea unterstützen nur Bitcoin.<"),
    # Bild 3
    (r">Confirming arrival after a small test transfer<", ">Den Eingang nach einem kleinen Testbetrag prüfen<"),
    (r"On the left, the exchange's withdrawal receipt with three stages: request, block record, waiting for arrival\. On the right, the wallet app showing the deposit notification\.",
     "Links die Auszahlungsquittung der Börse mit drei Stufen: Antrag, Blockeintrag, Warten auf den Eingang. Rechts die Wallet-App mit der Eingangsbenachrichtigung."),
    (r">Withdrawal submitted<", ">Auszahlung beauftragt<"),
    (r">It cannot be cancelled, but it has not arrived yet<", ">Nicht stornierbar, aber noch nicht angekommen<"),
    (r">Amount sent<", ">Gesendeter Betrag<"),
    (r">Withdrawal fee<", ">Auszahlungsgebühr<"),
    (r">To address<", ">An Adresse<"),
    (r">Request received<", ">Antrag eingegangen<"),
    (r">The exchange has sent it<", ">Die Börse hat gesendet<"),
    (r">Being recorded in a block<", ">Wird in einen Block geschrieben<"),
    (r">About once every 10 minutes<", ">Etwa alle 10 Minuten<"),
    (r">Arrival confirmed \(10–30 min\)<", ">Eingang bestätigt (10–30 Min.)<"),
    (r">Exchanges credit after 2–3 confirmations<", ">Börsen buchen nach 2–3 Bestätigungen<"),
    (r">Wallet app · just now<", ">Wallet-App · gerade jetzt<"),
    (r">Deposit received<", ">Eingang erhalten<"),
    (r">Balance 0\.0003 BTC · now held by your key<", ">Guthaben 0,0003 BTC · jetzt unter Ihrem Schlüssel<"),
    (r">2/2 confirmations<", ">2/2 Bestätigungen<"),
    (r">Nothing after 30 minutes\?<", ">Nichts nach 30 Minuten?<"),
    (r">Do not send again\. It goes out twice\.<", ">Nicht erneut senden. Es geht doppelt raus.<"),
    (r">① Check the status in the withdrawal history<", ">① Status in der Auszahlungsübersicht prüfen<"),
    (r">② Check the address was your wallet's<", ">② Prüfen, ob die Adresse Ihre Wallet war<"),
    (r">③ Contact the exchange's support<", ">③ Den Support der Börse anschreiben<"),
    (r">Arrived\? Go to STEP 4<", ">Angekommen? Weiter mit SCHRITT 4<"),
    (r">Send the rest to the same address<", ">Den Rest an dieselbe Adresse senden<"),
    # Bild 4
    (r">Writing the seed phrase on paper and keeping it in two places<", ">Die Seed-Phrase auf Papier schreiben und an zwei Orten verwahren<"),
    (r"On the left, a sheet with the seed words numbered 1 to 12\. On the right, photographs, messengers and cloud storage are crossed out in red\. Below, a note to keep two sheets in two separate places\.",
     "Links ein Blatt mit den Seed-Wörtern 1 bis 12. Rechts sind Fotos, Messenger und Cloud rot durchgestrichen. Unten der Hinweis, zwei Blätter an zwei getrennten Orten zu verwahren."),
    (r">Seed phrase \(12 words\) · example<", ">Seed-Phrase (12 Wörter) · Beispiel<"),
    (r">Write them in the order the wallet showed<", ">In der Reihenfolge notieren, die die Wallet zeigte<"),
    (r">The words above are only an example\. Yours differ\.<", ">Die Wörter oben sind nur ein Beispiel. Ihre sind andere.<"),
    (r">Change the order and it will not restore\.<", ">Andere Reihenfolge, keine Wiederherstellung.<"),
    (r">Photo<", ">Foto<"),
    (r">Messenger<", ">Messenger<"),
    (r">Notes &amp; cloud<", ">Notizen &amp; Cloud<"),
    (r">Keep the seed phrase digitally and the coins go with the phone\.<", ">Digital gespeichert, und die Coins gehen mit dem Handy.<"),
    (r">Two sheets → two separate places<", ">Zwei Blätter → zwei getrennte Orte<"),
    (r">Home drawer<", ">Schublade zu Hause<"),
    (r">Parents' house<", ">Haus der Eltern<"),
    (r">split<", ">geteilt<"),
    (r">Last check — practise a restore on a new device<", ">Letzte Prüfung — eine Wiederherstellung auf einem neuen Gerät üben<"),
    (r">Wipe the wallet and restore it from the words: if the balance comes back unchanged, the paper is right\.<", ">Wallet zurücksetzen und aus den Wörtern wiederherstellen: Steht das Guthaben unverändert da, stimmt das Papier.<"),
    (r">Avoid pasting the words into a desktop screen\. Type them on the device only\.<", ">Nicht in einen Bildschirm am Rechner einfügen. Nur direkt ins Gerät tippen.<"),
    (r">Scroll sideways to see the screen larger\.<", ">Seitwärts scrollen, um den Bildschirm größer zu sehen.<"),
    (re.escape('>$750–7,500</button>'), '>$750–7.500</button>'),
]

PAGE = {
    # ---- Hero
    14: """Anleitung zum Übertragen""",
    15: """Bitcoin in die eigene Wallet in <span class="hl">4 Schritten</span>""",
    16: """Sie müssen das nicht lesen. <strong>Folgen Sie den Bildern.</strong>
        Ein falsches Netzwerk und die Coins kommen nie zurück — deshalb ist jeder Schritt der Reihe nach gezeichnet.""",
    17: """<span class="cf-fact"><strong>4</strong> Schritte</span>
        <span class="cf-fact">Etwa <strong>30 Minuten</strong></span>
        <span class="cf-fact">Börsengebühren <strong>im Vergleich</strong></span>
        <span class="cf-fact">Stand <strong>2026.12.14</strong></span>""",
    18: """Diese Anleitung weitergeben""",
    19: """An einen Freund senden""",
    20: """Link zur Anleitung kopieren""",
    21: """In einer anderen App teilen""",
    22: """Der Knopf kopiert eine kurze Zusammenfassung und den Link. In eine Nachricht einfügen und senden.""",
    23: """1 · Adresse kopieren""",
    24: """2 · Netzwerk prüfen""",
    25: """3 · Mit kleinem Betrag testen""",
    26: """4 · Rest + Seed-Phrase""",
    27: """Börsengebühren""",
    28: """Fragen""",
    29: """<span class="tg-strip-i">1</span><span><b>Das Netzwerk muss Bitcoin (BTC) sein</b>jeder andere Name kostet die Coins.</span>""",
    30: """<span class="tg-strip-i">2</span><span><b>Mit kleinem Betrag testen</b>10–20 $ senden, Eingang prüfen, dann den Rest.</span>""",
    31: """<span class="tg-strip-i">3</span><span><b>Die Seed-Phrase auf Papier</b>kein Foto, Messenger, Notiz-App oder Cloud.</span>""",

    # ---- Schritt 1
    32: """SCHRITT 1""",
    33: """Die <span style="color:var(--btc)">bc1q…</span> Empfangsadresse in der Wallet kopieren""",
    34: """Tippen Sie in einer Wallet-App wie BlueWallet oder Ledger Live auf Empfangen, dann erscheint Ihre Kontonummer.""",
    35: None,
    36: """Seitwärts scrollen, um den Bildschirm größer zu sehen.""",
    37: """Nach BlueWallet gezeichnet. Ledger Live zeigt dieselbe Adresse unter Empfangen.""",
    38: """In dieser Reihenfolge tippen""",
    39: """<b>1</b><span>Wallet-App öffnen und auf <strong>Empfangen</strong> tippen.</span>""",
    40: """<b>2</b><span>Erscheint eine Adresse mit <strong>bc1q</strong> am Anfang, auf <strong>Adresse kopieren</strong> tippen.</span>""",
    41: """<b>3</b><span>Sie im Auszahlungsfenster der Börse einfügen (SCHRITT 2).</span>""",
    42: """<span class="wl-tip-i" aria-hidden="true">💡</span>
              <span>Eine Adresse mit <b>bc1p am Anfang ist auch normal</b>. Beides sind Bitcoin-Adressen, und die neuere Form (bc1p) kostet meist etwas weniger Gebühr.</span>""",
    43: """Nur kopieren und einfügen""",
    44: """Die ersten vier Zeichen (bc1q) und die letzten vier mit den Augen vergleichen""",
    45: """Von Hand abschreiben""",
    46: """Eine Adresse aus einer Nachricht übernehmen""",

    # ---- Schritt 2
    47: """SCHRITT 2""",
    48: """Prüfen, dass bei der Börse <span style="color:var(--up)">Netzwerk = Bitcoin (BTC)</span> steht""",
    49: """Koreanische Börsen bieten nur Bitcoin an, das ist sicher; bei Binance stehen mehrere, dort wählen Sie selbst.""",
    50: None,
    51: """Seitwärts scrollen, um den Bildschirm größer zu sehen.""",
    52: """Nach den Web-Oberflächen von Upbit und Bithumb gezeichnet. Binance listet mehrere Netzwerke, lesen Sie den roten Hinweis.""",
    53: """In dieser Reihenfolge tippen""",
    54: """<b>1</b><span>Bei der Börse <strong>Ein- und Auszahlung → BTC → Auszahlen</strong> wählen.</span>""",
    55: """<b>2</b><span>Prüfen, ob das <strong>Netzwerk Bitcoin (BTC)</strong> ist. Gibt es nur eines, so lassen.</span>""",
    56: """<b>3</b><span>Die in SCHRITT 1 kopierte Adresse in <strong>Empfangsadresse</strong> einfügen.</span>""",
    57: """<b>4</b><span>Betrag eingeben und <strong>Auszahlung absenden</strong>.</span>""",
    58: """<span class="wl-warn-i" aria-hidden="true">⚠</span>
              <span><b>Ein anderes Netzwerk und die Coins sind weg.</b> BEP-20 (BSC), ERC-20 (ETH) und Lightning sind andere Systeme, nicht Bitcoin. Die Coins erreichen Ihre Wallet-Adresse nie, und keine Börse holt sie zurück.</span>""",
    59: """<span class="wl-warn-i" aria-hidden="true">🏦</span>
              <span><b>Bei einer koreanischen Börse können mehr als ₩1.000.000 an eine eigene Wallet blockiert sein.</b> Wegen der Travel Rule zahlt Upbit nur an <b>registrierte eigene Wallets</b> aus, und die registrierbaren Wallets sind begrenzt (Support-Seiten geprüft am 2026-12-14). Teilen Sie große Beträge auf oder fragen Sie zuerst den Support. Details stehen im <a href="#fees">Gebühren- und Regelvergleich</a>.</span>""",

    # ---- Schritt 3
    60: """SCHRITT 3""",
    61: """Zuerst einen <span style="color:var(--btc)">kleinen Betrag</span> senden und den Eingang prüfen""",
    62: """Senden Sie vor dem vollen Betrag 10–20 $ (bei einer koreanischen Börse sind ₩30.000–50.000 realistischer).""",
    63: None,
    64: """Seitwärts scrollen, um den Bildschirm größer zu sehen.""",
    65: """Börsen buchen einen Eingang meist nach 2–3 Bestätigungen. Bis dahin kann das Guthaben bei null stehen.""",
    66: """In dieser Reihenfolge prüfen""",
    67: """<b>1</b><span>Die Auszahlung für einen <strong>kleinen Betrag</strong> beantragen, nicht für alles.</span>""",
    68: """<b>2</b><span>Wallet-App öffnen und sehen, <strong>ob der Eingang erscheint</strong> (10–30 Minuten).</span>""",
    69: """<b>3</b><span>Ist er da, den Rest an <strong>dieselbe Adresse</strong> senden.</span>""",
    70: """<span class="wl-tip-i" aria-hidden="true">💸</span>
              <span><b>Eine koreanische Börse verlangt eine feste Gebühr</b>, also kosten auch ₩20.000 ganze ₩13.000. Darum testen viele mit ₩30.000–50.000.</span>""",
    71: """<span class="wl-warn-i" aria-hidden="true">🔁</span>
              <span><b>Zweimal senden heißt zweimal Gebühr</b> (0,0002 BTC × 2 ≈ 20 $). Wenn die Gebühr schmerzt, machen Sie den Testbetrag etwas größer.</span>""",

    # ---- Schritt 4
    72: """SCHRITT 4""",
    73: """Den Rest senden und die <span style="color:var(--btc)">Seed-Phrase</span> auf Papier schreiben""",
    74: """Die 12–24 Seed-Wörter sind der einzige Ersatzschlüssel für Ihr Vermögen.""",
    75: None,
    76: """Seitwärts scrollen, um den Bildschirm größer zu sehen.""",
    77: """Von Hand schreiben und an zwei Orten verwahren. Fotos, Messenger, Notizen und Cloud sind alle ausgeschlossen.""",
    78: """So vorgehen""",
    79: """<b>1</b><span>Den Rest an <strong>dieselbe Adresse</strong> wie in SCHRITT 3 senden.</span>""",
    80: """<b>2</b><span>Die <strong>12–24 Seed-Wörter</strong> der Wallet der Reihe nach auf Papier schreiben.</span>""",
    81: """<b>3</b><span>Ein Blatt zu Hause, eines woanders (bei Verwandten, im Safe).</span>""",
    82: """<span class="wl-warn-i" aria-hidden="true">📵</span>
              <span><b>Kein Foto, kein Messenger, keine Notiz-App, keine Cloud.</b> Die Seed-Phrase ist kein Passwort, sondern der Schlüssel selbst.</span>""",
    83: """<span class="wl-warn-i" aria-hidden="true">🚫</span>
              <span><b>Wer nach Ihrer Seed-Phrase fragt, ist zu 100 % ein Betrüger.</b> Kein Wallet-Hersteller, keine Börse und kein Polizist fragt danach.</span>""",

    # ---- Gebühren
    84: """Börsenvergleich""",
    85: """Auszahlungsgebühren und Schwierigkeit, Dezember 2026""",
    86: """Was es kostet, Coins von der Börse in die eigene Wallet zu schicken, und wo Einsteiger hängen bleiben.""",
    87: """Das Fenster vor dem Absenden gilt""",
    88: """<span class="badge">Upbit 0,0002 BTC</span>
        <span class="badge">Bithumb 0,0002 BTC</span>
        <span class="badge">Binance 0,00002 BTC</span>
        <span class="badge badge-up">Netzwerkgebühr kommt dazu</span>""",
    89: """Börse""",
    90: """BTC-Auszahlungsgebühr""",
    91: """In Dollar (ca.)""",
    92: """Netzwerkwahl""",
    93: """Einzahlung in Won""",
    94: """Schwierigkeit für Einsteiger""",
    95: """Wichtig zu wissen""",
    96: """Upbit (Korea)""",
    97: """0,0002 BTC""",
    98: """<strong>nur Bitcoin</strong>""",
    99: """Won (KRW)""",
    100: """<span class="badge badge-up">Einfach</span>""",
    101: """Unter ₩1.000.000 (≈ 750 $) nach Registrierung der Adresse; ab ₩1.000.000 an eine eigene Wallet nur über <strong>registrierte Wallets</strong>""",
    102: """Bithumb (Korea)""",
    103: """0,0002 BTC""",
    104: """<strong>nur Bitcoin</strong>""",
    105: """Won (KRW)""",
    106: """<span class="badge badge-up">Einfach</span>""",
    107: """Die Mindestauszahlung ist mit 0,001 BTC (≈ 50 $) angegeben, ein kleiner Test ist damit schwer""",
    108: """Binance""",
    109: """0,00002 BTC""",
    110: """<strong style="color:var(--down)">mehrere</strong> (BTC · BSC · ETH · Lightning)""",
    111: """<strong style="color:var(--down)">keine</strong> Won-Einzahlung""",
    112: """<span class="badge badge-down">Vorsicht nötig</span>""",
    113: """Am günstigsten, aber <strong>BTC (Bitcoin) selbst wählen</strong>. Ein anderes voreingestelltes Netzwerk kostet die Coins""",
    114: """<b>10 $ gegen 1 $</b> <span>Dieselben 0,0002 gegen 0,00002 BTC</span> <em>Koreanische Börsen verlangen pauschal 0,0002 BTC, zehn Übertragungen kosten also etwa 100 $.</em>""",
    115: """<b>Die Netzwerkgebühr kommt dazu</b> <span>Wenn Sie selbst aus einer Wallet senden</span> <em>Am 2026-12-14 lag die empfohlene Gebühr bei 1 sat/vB, etwa 0,10–0,20 $ für eine gewöhnliche Übertragung.</em>""",
    116: """<b>Zwischen Upbit-Mitgliedern kostenlos</b> <span>Die Funktion „Direktauszahlung“</span> <em>Aber in die eigene Wallet ist es eine normale Auszahlung, und die Gebühr fällt an.</em>""",
    117: """<span class="wl-warn-i" aria-hidden="true">🏦</span>
        <span>
          <b>Geht es an eine koreanische Börse, prüfen Sie zuerst deren Wallet-Regeln.</b>
          Die Support-Seiten von Upbit (geprüft am 2026-12-14) sagen: Eine Auszahlung an eine eigene Wallet ab ₩1.000.000 ist nur an eine <b>bei Upbit registrierte Wallet</b> möglich, registrierbar sind nur MetaMask, Kaia, Phantom, Polkadot und Kepler, und <b>die Registrierung einer Hardware-Wallet wird nicht unterstützt.</b>
          Wer große Beträge Bitcoin in die eigene Wallet bringen will, liest zuerst den Hinweis im Auszahlungsfenster und wendet sich bei einer Sperre an den Support (1588-5682) oder teilt den Betrag auf.
        </span>""",
    118: """<span class="wl-tip-i" aria-hidden="true">📌</span>
        <span>
          <b>Die Regel ändert sich gerade.</b> Im August 2026 hat die Regierung eine Änderung der Durchführungsverordnung zum koreanischen Gesetz über die Meldung und Nutzung bestimmter Finanzinformationen beschlossen, die die Schwelle von ₩1.000.000 für die Travel Rule streicht und auf jede Übertragung ausdehnt. Bis zum Inkrafttreten gilt die Grenze von ₩1.000.000 — prüfen Sie vor dem Übertragen die Mitteilung der Börse.
        </span>""",
    119: """Die Gebühren folgen der öffentlichen Gebührentabelle von Upbit (2026-12-13 06:00, BTC 0,0002, mindestens 0,00001 BTC), den Mitteilungen der Börsen und dem Wert im Auszahlungsfenster von Binance.
        Die Dollarbeträge rechnen mit Bitcoin zu ₩64.570.000 (Bithumb-Schluss, 2026-12-14 00:20) und ₩1.325 je Dollar. Gebühren, Mindestmengen und Regeln ändern sich ohne Vorankündigung, deshalb gilt <strong>der Wert unmittelbar vor dem Absenden</strong>.""",

    # ---- FAQ
    120: """FAQ""",
    121: """Wo Übertragungen hängen bleiben""",
    122: """<span class="wb-q-no">01</span>
            <span class="wb-q-text">
              <strong>Die Börse meldet, Auszahlungen seien gesperrt. Warum?</strong>
              <span class="wb-q-lead">Meist eines von drei: Zwei-Kanal-Prüfung, nicht registrierte Adresse oder die Grenze von ₩1.000.000.</span>
            </span>""",
    123: """<strong>① Zwei-Kanal-Prüfung.</strong> Ohne sie können Sie nur im Web am Rechner auszahlen. Richten Sie sie zuerst in der App ein.""",
    124: """<strong>② Eine nicht registrierte Auszahlungsadresse.</strong> Eine nicht registrierte Adresse ist auch unter ₩1.000.000 gesperrt. Registrieren Sie Ihre Wallet-Adresse unter „Auszahlungsadressen“ der Börse.""",
    125: """<strong>③ Auszahlungen an eine eigene Wallet ab ₩1.000.000</strong> sind nur an eine bei der Börse registrierte Wallet erlaubt. Kann die Börse keine Bitcoin-Wallet registrieren, teilen Sie den Betrag auf oder fragen Sie den Support.""",
    126: """<span class="wb-q-no">02</span>
            <span class="wb-q-text">
              <strong>Die 10 $ Gebühr schmerzen. Geht es günstiger?</strong>
              <span class="wb-q-lead">Weniger oft senden spart am sichersten.</span>
            </span>""",
    127: """<strong>Die Börsengebühr ist pauschal</strong>, also gehen 0,0002 BTC ab, egal ob 50 $ oder 5.000 $ — gleich viel.""",
    128: """<strong>Kleine Beträge mehrfach zu senden kostet Geld.</strong> Sammeln Sie sie in einer Übertragung und testen Sie nur einmal.""",
    129: """<strong>Binance verlangt 0,00002 BTC</strong>, viel weniger, nimmt aber keine Won-Einzahlungen und Sie müssen das Netzwerk selbst wählen. Für die erste Übertragung ist eine inländische Börse sicherer.""",
    130: """<span class="wb-q-no">03</span>
            <span class="wb-q-text">
              <strong>Ich habe das falsche Netzwerk gewählt. Komme ich zurück?</strong>
              <span class="wb-q-lead">Fast nie. Darum ist SCHRITT 2 das Herz dieser Anleitung.</span>
            </span>""",
    131: """<strong>Coins, die über ein anderes Netzwerk gesendet wurden, erreichen Ihre Wallet-Adresse nicht.</strong> Eine Bitcoin-Wallet liest nur die Einträge des Bitcoin-Netzwerks.""",
    132: """<strong>Ist der Empfänger eine Börse, die dasselbe Netzwerk unterstützt</strong>, kann diese manchmal bei der Rückholung helfen. An eine eigene Wallet oder eine Börse ohne dieses Netzwerk gesendet, ist es praktisch vorbei.""",
    133: """<strong>Noch ein Blick vor dem Senden</strong> — lesen Sie das Netzwerkfeld mit eigenen Augen und prüfen Sie, dass dort <strong>Bitcoin (BTC)</strong> steht.""",
    134: """<span class="wb-q-no">04</span>
            <span class="wb-q-text">
              <strong>Darf ich meine Wallet-Adresse weitergeben?</strong>
              <span class="wb-q-lead">Eine Empfangsadresse ja. Die Seed-Phrase niemals.</span>
            </span>""",
    135: """<strong>Eine bc1q…-Adresse ist eine Kontonummer.</strong> Wer sie kennt, kann Ihnen senden, aber Ihre Coins nicht abziehen — für Trinkgeld oder Abrechnungen ist sie also in Ordnung.""",
    136: """<strong>Die Seed-Phrase ist Passwort und Schlüssel zugleich.</strong> Wer sie sieht, kann alles nehmen.""",
    137: """Wenn Sie die Adresse weitergeben, sagen Sie dazu, dass <strong>das Netzwerk Bitcoin sein muss</strong>. Über ein anderes Netzwerk gesendet, kommt nichts an.""",

    # ---- Abschluss
    138: """<a class="btn btn-primary" href="/en/wallets.html">Die 3 Wallet-Typen vergleichen, Auswahl in 10 Sekunden →</a>
        <a class="btn" href="/en/wallets.html#move">Nur die Zusammenfassung in 4 Schritten →</a>""",
    139: """Link senden""",
    140: """Zusammenfassung + Link kopieren""",
    141: """Link zur Anleitung kopieren""",
    142: """In einer anderen App teilen""",
    143: """Auch lesenswert""",
    144: """<a class="related-item" href="/en/wallets.html"><span>WERKZEUG</span><strong>Bitcoin-Wallet im Vergleich — drei Typen und eine Auswahl in 10 Sekunden</strong></a>
          <a class="related-item" href="/en/why-bitcoin.html"><span>Einstieg</span><strong>Warum es Bitcoin gibt — in 3 Minuten erklärt</strong></a>
          <a class="related-item" href="/en/guides/crypto-tax-22-percent-guide.html"><span>GUIDE</span><strong>Südkoreas 22 % Krypto-Steuer — wann und wie viel</strong></a>""",
    145: """<strong>Keine Anlageberatung</strong> — Diese Seite dient der Information und empfiehlt keine Börse, Wallet oder ein Vermögen.
      Gebühren, Regeln und Mindestauszahlungen gelten zum Stichtag (2026.12.14), können sich ändern, und das Fenster der jeweiligen Börse hat Vorrang.
      Adresse und Netzwerk zu prüfen und die Schlüssel zu verwalten, liegt bei Ihnen.
      <a href="/en/about.html#disclaimer">Vollständiger Haftungshinweis</a>""",
    164: """<span>Daten: öffentliche Gebührentabellen von Upbit und Bithumb · Binance-Auszahlungsfenster · mempool.space</span>""",
}
