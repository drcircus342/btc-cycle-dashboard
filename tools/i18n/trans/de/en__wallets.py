# -*- coding: utf-8 -*-
import re
"""Wallets /de/wallets.html — Deutsch (Quelle: en/wallets.html). IDs: tools/i18n/segments/en__wallets.json"""

ATTRS = {
    "title": """Bitcoin-Wallet im Vergleich: 3 Wallet-Typen und 4 Schritte | BT Cycle""",
    "meta:description": """Ein Wallet-Leitfaden für alle, die noch nicht wissen, was eine Wallet ist. Börsen-, Mobile- und Hardware-Wallets mit Bildern und Skalen im Vergleich, die vier Schritte in die eigene Wallet, eine Checkliste gegen Übertragungsfehler und ein Wallet-Finder in 10 Sekunden.""",
    "meta:keywords": """Bitcoin Wallet, Wallet Vergleich, beste Bitcoin Wallet, BlueWallet, Ledger Nano, Trezor Safe 3, Börse Auszahlung, Bitcoin senden, Seed Phrase, Cold Wallet, Hot Wallet, Self-Custody""",
    "meta:author": """Chiyong Kim | Betreiber von BT Cycle""",
    "meta:og:title": """Bitcoin-Wallet im Vergleich: 3 Wallet-Typen und 4 Schritte | BT Cycle""",
    "meta:og:description": """Eine Wallet ist kein Eimer für Coins, sondern ein Schlüsselkasten. Drei Wallet-Typen im Bild verglichen, danach die vier Schritte, mit denen beim Übertragen nichts verloren geht.""",
    "meta:twitter:title": """Bitcoin-Wallets in 3 Minuten verstehen und Coins sicher übertragen""",
    "meta:twitter:description": """Börsen-, Mobile- und Hardware-Wallets im Bildvergleich, dazu eine Vier-Schritte-Checkliste, die den typischen Fehler vermeidet.""",
}

ALTS = {
    "Amount held": """Gehaltener Betrag""",
    "Holding purpose": """Zweck der Aufbewahrung""",
}

LD = {
    "Bitcoin wallet comparison: 3 wallet types and 4 transfer steps": """Bitcoin-Wallet im Vergleich: 3 Wallet-Typen und 4 Übertragungsschritte""",
    "Compares exchange, mobile and hardware wallets for beginners with pictures and gauges, and sets out the four steps that move bitcoin from an exchange to your own wallet.":
        """Vergleicht Börsen-, Mobile- und Hardware-Wallets für Einsteiger mit Bildern und Skalen und beschreibt die vier Schritte, die Bitcoin von der Börse in die eigene Wallet bringen.""",
    "Wallet comparison": """Wallet-Vergleich""",
    "Four steps to move bitcoin from an exchange to your own wallet": """Vier Schritte: Bitcoin von der Börse in die eigene Wallet""",
    "The order that moves bitcoin from an exchange to your own wallet safely, where a small test transfer and a network check prevent an irreversible mistake.":
        """Die Reihenfolge, mit der Bitcoin sicher von der Börse in die eigene Wallet kommen, wobei ein kleiner Testbetrag und die Netzwerkprüfung einen nicht umkehrbaren Fehler verhindern.""",
    "A wallet to hold the bitcoin (mobile or hardware)": """Eine Wallet für die Bitcoin (mobil oder Hardware)""",
    "An exchange account": """Ein Börsenkonto""",
    "Copy the receiving address from your wallet": """Die Empfangsadresse in der Wallet kopieren""",
    "Tap Receive in the wallet app and copy the address that starts with bc1q. That address works as your account number.":
        """In der Wallet-App auf Empfangen tippen und die Adresse kopieren, die mit bc1q beginnt. Sie ist Ihre Kontonummer.""",
    "Check that the network says Bitcoin (BTC) on the exchange": """Prüfen, dass bei der Börse Bitcoin (BTC) als Netzwerk steht""",
    "On the exchange withdrawal screen keep the coin on BTC, set the network to Bitcoin (BTC) and paste the address. Any other network cannot be recovered.":
        """Im Auszahlungsfenster der Börse den Coin auf BTC lassen, das Netzwerk auf Bitcoin (BTC) stellen und die Adresse einfügen. Jedes andere Netzwerk ist nicht wiederherstellbar.""",
    "Send a small test amount first": """Zuerst einen kleinen Testbetrag senden""",
    "Send $10-20 before the full amount and confirm the deposit appears in the wallet. It is usually recorded within ten minutes and credited after two or three confirmations.":
        """Vor dem vollen Betrag 10–20 $ senden und prüfen, ob der Eingang in der Wallet erscheint. Meist ist er nach zehn Minuten gebucht und nach zwei bis drei Bestätigungen gutgeschrieben.""",
    "Send the rest and write the seed phrase on paper": """Den Rest senden und die Seed-Phrase auf Papier schreiben""",
    "Send the remaining amount, then write the 12-24 seed words on paper in order and keep the sheets in two separate places. Never photograph them or store them in a messenger, a notes app or the cloud.":
        """Den Rest senden und die 12–24 Seed-Wörter der Reihe nach auf Papier schreiben; die Blätter an zwei getrennten Orten aufbewahren. Niemals fotografieren und nie in Messenger, Notiz-App oder Cloud speichern.""",
    "If I lose my phone, are the coins gone?": """Wenn ich mein Handy verliere, sind die Coins dann weg?""",
    "No. The coins are recorded on the blockchain, not on the phone. Install the same wallet app on a new phone and enter the 12-24 seed words in order and the same wallet comes back. Lose the seed words as well and nothing can restore it; with an exchange app, account login and identity verification restore access.":
        """Nein. Die Coins stehen im Blockchain-Register, nicht im Handy. Dieselbe Wallet-App auf einem neuen Handy installieren, die 12–24 Seed-Wörter der Reihe nach eingeben, und die Wallet ist wieder da. Gehen die Wörter mit verloren, hilft nichts mehr; bei einer Börsen-App führen Login und Identitätsprüfung zurück.""",
    "How much does a Bitcoin transfer cost?": """Was kostet eine Bitcoin-Übertragung?""",
    "It depends on how busy the network is. The recommended fee on 14 December 2026 was 1 sat/vB, when an ordinary transfer cost about $0.10-0.20. When blocks fill, the same transfer can cost thousands of won. Exchanges charge their own withdrawal fee on top, which does not apply between your own wallets.":
        """Das hängt davon ab, wie voll das Netzwerk ist. Am 14. Dezember 2026 lag die empfohlene Gebühr bei 1 sat/vB, eine gewöhnliche Übertragung kostete damals etwa 0,10–0,20 $. Bei vollem Netz kosten dieselben Coins Tausende Won. Börsen verlangen zusätzlich ihre Auszahlungsgebühr, die zwischen eigenen Wallets nicht anfällt.""",
    "Why is a small test transfer necessary?": """Warum ist ein kleiner Testbetrag nötig?""",
    "Because a Bitcoin transfer cannot be cancelled. One wrong character or the wrong network and the coins cannot be recovered, so a small first transfer keeps the cost of a mistake small.":
        """Weil eine Bitcoin-Übertragung nicht storniert werden kann. Ein falsches Zeichen oder das falsche Netzwerk und die Coins sind verloren; eine kleine erste Überweisung hält den Preis eines Fehlers klein.""",
    "Can I just leave the coins on the exchange?": """Kann ich die Coins einfach auf der Börse lassen?""",
    "For small amounts you trade often, an exchange wallet is convenient. But the exchange holds the keys, so if it halts withdrawals or fails, you cannot take the coins out. Money you keep for years belongs in a wallet where you hold the keys.":
        """Für kleine Beträge und häufigen Handel ist eine Börsen-Wallet bequem. Die Börse hält aber die Schlüssel: Stoppt sie Auszahlungen oder fällt sie aus, kommen Sie nicht an die Coins. Geld für Jahre gehört in eine Wallet, deren Schlüssel Sie halten.""",
    "What happens if I lose the seed phrase?": """Was passiert, wenn ich die Seed-Phrase verliere?""",
    "The seed phrase is the only spare key. Without it, a broken device or a lost phone means the assets cannot be reached, and no support desk can restore them. Anyone who asks you for it is a scammer.":
        """Die Seed-Phrase ist der einzige Ersatzschlüssel. Ohne sie sind die Werte bei einem defekten Gerät oder verlorenen Handy nicht erreichbar, und kein Support kann sie wiederherstellen. Wer danach fragt, ist ein Betrüger.""",
    "Bitcoin wallets in 3 minutes, then move coins safely": """Bitcoin-Wallets in 3 Minuten verstehen, Coins sicher übertragen""",
    "A wallet is not a bucket for coins but a holder for keys. Compare three wallet types in pictures, then follow the four steps that move coins without a lost transfer.":
        """Eine Wallet ist kein Eimer für Coins, sondern ein Schlüsselkasten. Drei Wallet-Typen im Bild vergleichen, dann die vier Schritte folgen, mit denen beim Übertragen nichts verloren geht.""",
}

# SVG-Beschriftungen (der Bild-Block ist ein Segment, das wir unübersetzt lassen)
POST = [
    (r">How the public Bitcoin ledger relates to my wallet<", ">Wie das öffentliche Bitcoin-Register mit meiner Wallet zusammenhängt<"),
    (r"The public blockchain ledger on the left records who owns which coins; my wallet on the right holds the key that can move them\. The wallet signs a transaction with the key and sends it to the ledger, and reads the balance back from the ledger\.",
     "Das öffentliche Blockchain-Register links hält fest, wer welche Coins besitzt; meine Wallet rechts hält den Schlüssel, mit dem sie sich bewegen lassen. Die Wallet signiert mit dem Schlüssel eine Transaktion, schickt sie ins Register und liest das Guthaben daraus zurück."),
    (r">Blockchain public ledger<", ">Öffentliches Blockchain-Register<"),
    (r">Where the coins are actually recorded<", ">Hier stehen die Coins wirklich<"),
    (r">Block #902,113<", ">Block #902.113<"),
    (r">Block #902,114<", ">Block #902.114<"),
    (r">Block #902,115<", ">Block #902.115<"),
    (r">Same copy<", ">Gleiche Kopie<"),
    (r">Thousands of nodes<", ">Tausende Knoten<"),
    (r">A block every 10 minutes · nobody can rewrite it<", ">Alle 10 Minuten ein Block · niemand kann ihn umschreiben<"),
    (r"① signed with the key", "① mit dem Schlüssel signiert"),
    (r"② balance read back", "② Guthaben zurückgelesen"),
    (r">My wallet \(app or device\)<", ">Meine Wallet (App oder Gerät)<"),
    (r">Keys only · no coins here<", ">Nur Schlüssel · keine Coins<"),
    (r">Key holder<", ">Schlüsselkasten<"),
    (r">Seed phrase =<", ">Seed-Phrase =<"),
    (r">spare key<", ">Ersatzschlüssel<"),
    (r">Delete the app, coins stay\.<", ">App löschen, Coins bleiben.<"),
    (r">Lose the key, they stay locked\.<", ">Schlüssel weg, Coins gesperrt.<"),
    (r">Coin</text>", ">Coin</text>"),
    (r">Network</text>", ">Netzwerk</text>"),
    (r">Confirmed, then the rest<", ">Bestätigt, dann der Rest<"),
    (r">On paper, in two places<", ">Auf Papier, an zwei Orten<"),
    (re.escape('>$750–7,500</button>'), '>$750–7.500</button>'),
    # Kurzfassung in den drei Karten (steht in <b> neben einem <p>)
    (re.escape('>Your coins sit in a ledger<'), '>Ihre Coins stehen im Register<'),
    (re.escape('>A wallet is a key holder<'), '>Eine Wallet ist ein Schlüsselkasten<'),
    (re.escape('>The spare key is the seed phrase<'), '>Der Ersatzschlüssel ist die Seed-Phrase<'),
]

PAGE = {
    # ---- Hero
    14: """Bitcoin-Wallet, Schritt für Schritt""",
    15: """Bitcoin-Wallets in <span class="hl">3 Minuten</span> verstehen, Coins sicher übertragen""",
    16: """Eine Wallet ist kein Eimer für Coins, sondern der <strong>Schlüsselkasten</strong>, mit dem Sie sie herausnehmen. Ohne Fachbegriffe: erst die Bilder, dann die Reihenfolge, mit der beim Übertragen nichts schiefgeht.""",
    17: """<span class="cf-fact"><strong>3 Wallet-Typen</strong> im Vergleich</span>
        <span class="cf-fact"><strong>4 Schritte</strong> zum Übertragen</span>
        <span class="cf-fact">Wallet-Finder in <strong>10 Sekunden</strong></span>
        <span class="cf-fact">Stand <strong>2026.12.14</strong></span>""",
    18: """<a class="btn btn-sm btn-primary" href="#move">Die 4 Schritte ansehen →</a>
        <a class="btn btn-sm" href="#finder">Wallet in 10 Sekunden finden →</a>
        <a class="btn btn-sm btn-ghost" href="#types">Die 3 Wallet-Typen →</a>
        <a class="btn btn-sm btn-ghost" href="#faq">5 Einsteigerfragen →</a>""",

    # ---- Drei Sätze
    19: """Nicht in der Wallet, sondern im öffentlichen Register namens Blockchain.""",
    20: """Sie bewahrt keine Coins auf, sondern den Schlüssel zu Ihrem Eintrag.""",
    21: """12 bis 24 Wörter. Wer sie verliert, ist draußen; wer sie zeigt, auch.""",

    # ---- 01 Bild
    22: """01 · In einem Bild verstanden""",
    23: """Wo eine Bitcoin-Wallet sitzt und was sie tut""",
    24: """Dieses eine Bild erklärt, warum das Löschen der Wallet-App Ihre Coins nicht löscht.""",
    25: """Mit einer Bank gedacht""",
    26: None,
    27: """Seitwärts scrollen, um das Bild größer zu sehen.""",
    28: """<strong>Zusammenfassung in einem Satz</strong> — im Register links steht, wer was besitzt, identisch auf tausenden Rechnern weltweit; die Wallet rechts enthält nur den Schlüssel zu diesem Eintrag.
          Sie ist also weniger eine Bank, die Ihr Guthaben verwahrt, als <strong>der Schlüssel zu Ihrem eigenen Safe in Ihrer Tasche</strong>.""",

    # ---- Börsen-Wallet
    29: """① Börsen-Wallet""",
    30: """Konten bei Coinbase · Kraken · Binance""",
    31: """"Eine Bank, die es für Sie aufbewahrt" <em>— Sie nutzen den Schalter, sie haben die Schlüssel</em>""",
    32: """Keine eigenen Schlüssel · die Börse verwahrt sie""",
    33: """Anmelden genügt, und Kaufen und Verkaufen gegen Geld ist hier am einfachsten. Die Schlüssel gehören aber nicht Ihnen: Stoppt die Börse Auszahlungen, kommen Sie nicht an Ihr Geld.""",
    34: """<span>Komfort</span><i class="wl-g-track"><span class="wl-g-fill" style="width:100%"></span></i><b>100</b>""",
    35: """<span>Sicherheit</span><i class="wl-g-track"><span class="wl-g-fill" style="width:35%;--c:#38bdf8"></span></i><b>35</b>""",
    36: """<b>Passt zu</b> · gerade angefangen, kleine Beträge, häufiger Handel""",

    # ---- Mobile Wallet
    37: """② Mobile Wallet""",
    38: """BlueWallet und andere Handy-Apps (Hot Wallet)""",
    39: """"Die Wallet in der Hosentasche" <em>— schnell zur Hand, aber immer dabei</em>""",
    40: """Ihre Schlüssel · in der App""",
    41: """Empfangen und Senden erledigen Sie selbst in einer kostenlosen App. Geht das Handy verloren, holt die Seed-Phrase dieselbe Wallet auf ein neues Gerät zurück.""",
    42: """<span>Komfort</span><i class="wl-g-track"><span class="wl-g-fill" style="width:85%"></span></i><b>85</b>""",
    43: """<span>Sicherheit</span><i class="wl-g-track"><span class="wl-g-fill" style="width:65%;--c:#22c55e"></span></i><b>65</b>""",
    44: """<b>Passt zu</b> · unter 750 $, Bitcoin wie Taschengeld""",

    # ---- Hardware-Wallet
    45: """③ Hardware-Wallet""",
    46: """Ledger · Trezor, eine Cold Wallet""",
    47: """"Ein privater Safe ohne Internet" <em>— das große Geld kommt in den Tresor</em>""",
    48: """Ihre Schlüssel · im Gerät""",
    49: """Die Schlüssel liegen in einem kleinen Gerät, das nie ins Internet kommt. Stecken Sie es nur zum Senden an und bestätigen Sie Betrag und Adresse auf seinem Display.""",
    50: """<span>Komfort</span><i class="wl-g-track"><span class="wl-g-fill" style="width:45%"></span></i><b>45</b>""",
    51: """<span>Sicherheit</span><i class="wl-g-track"><span class="wl-g-fill" style="width:95%;--c:#f7931a"></span></i><b>95</b>""",
    52: """<b>Passt zu</b> · ab 7.500 $, Bitcoin, die Jahre liegen bleiben""",
    53: """Komfort- und Sicherheitswerte sind keine Wahrheit, sondern ein Vergleich der drei Wallets auf einer Skala bis 100.
        In die Sicherheit fließt vor allem eine Frage ein: Kontrollieren Sie die Schlüssel?""",

    # ---- 02 Vier Schritte
    54: """02 · Der wichtigste Teil""",
    55: """Coins in die eigene Wallet übertragen — in <span style="color:var(--btc)">4 Schritten</span>""",
    56: """Der Übertragungsfehler, vor dem Einsteiger am meisten Angst haben. Wer die Reihenfolge einhält, erlebt ihn fast nie.""",
    57: """Nicht umkehrbar · nicht stornierbar""",
    58: """Bild für Bild zum Nachmachen →""",
    59: """Link zur Anleitung kopieren""",
    60: """Eine ausführliche Ausgabe, der Sie allein an den Bildern folgen können · mit einem Tipp an Freunde weitergeben""",
    61: """Fortschritt <b id="wlDoneCount">0</b>/4 Schritte""",
    62: """Von vorn""",
    63: """Empfangsadresse in der Wallet kopieren""",
    64: """<span class="wl-check-box" aria-hidden="true">✓</span>Schritt erledigt""",
    65: """Tippen Sie im Startbildschirm der Wallet-App auf <strong>Empfangen</strong>, dann erscheint eine lange Adresse, die mit <strong>bc1q…</strong> beginnt. Sie ist Ihre Kontonummer.""",
    66: """<span class="wl-addr-tag">Beispiel · nicht dorthin senden</span>
                  <span><span class="pfx">bc1q</span>h8v3xk2m9p4t7r6s5d0c2z8q1w7e4n3b6y9u</span>""",
    67: """Das <strong style="color:var(--btc)">bc1q</strong> am Anfang kennzeichnet eine Bitcoin-Adresse. Sie ist bei jeder Person anders, und dieselbe App kann eine neue erzeugen.""",
    68: """<span class="wl-tip-i" aria-hidden="true">💡</span>
                  <span><b>Niemals abtippen.</b> Nur kopieren und einfügen. Ein falsches Zeichen und die Coins gehen endgültig an diese Adresse.</span>""",
    69: None,
    70: """Prüfen, ob bei der Börse <span>= Bitcoin (BTC)</span> als Netzwerk steht""",
    71: """<span class="wl-check-box" aria-hidden="true">✓</span>Schritt erledigt""",
    72: """Tippen Sie bei der Börse auf <strong>Auszahlen</strong> und füllen Sie in dieser Reihenfolge: ① Coin <strong>BTC</strong> ② Netzwerk <strong>Bitcoin (BTC)</strong> ③ Wallet-Adresse einfügen ④ Betrag.""",
    73: """<span class="wl-warn-i" aria-hidden="true">⚠</span>
                  <span><b>Ein anderes Netzwerk und die Coins sind weg.</b> BEP-20, ERC-20 oder Lightning laufen auf anderen Systemen; die Coins erreichen Ihre Wallet-Adresse nie, und niemand holt sie zurück — die Börse auch nicht.</span>""",
    74: """<span class="wl-tip-i" aria-hidden="true">💡</span>
                  <span>Wenn der Hinweis erscheint, dass ein falsches Netzwerk nicht wiederherstellbar ist: Das ist normal. Einmal mehr lesen und weiter.</span>""",
    75: None,
    76: """Zuerst einen kleinen Testbetrag senden und den Eingang prüfen""",
    77: """<span class="wl-check-box" aria-hidden="true">✓</span>Schritt erledigt""",
    78: """Senden Sie vor dem vollen Betrag nur <strong>10–20 $</strong>. Prüfen Sie, ob der Eingang in der Wallet erscheint und das Guthaben steigt.""",
    79: """Meist wird er nach rund zehn Minuten gebucht, Börsen schreiben ihn nach 2–3 Bestätigungen gut. <strong>Rechnen Sie mit 10–30 Minuten.</strong>""",
    80: """<span class="wl-warn-i" aria-hidden="true">⚠</span>
                  <span><b>Wenn nach 30 Minuten nichts erscheint, senden Sie nicht erneut.</b> Prüfen Sie erst Status und Adresse in der Auszahlungsübersicht. Zweimal senden heißt doppelt weg.</span>""",
    81: None,
    82: """Rest senden, dann die Seed-Phrase auf Papier schreiben""",
    83: """<span class="wl-check-box" aria-hidden="true">✓</span>Schritt erledigt""",
    84: """Ist der Test angekommen, senden Sie den Rest. Schreiben Sie dann die <strong>12–24 Seed-Wörter</strong>, die die Wallet zeigt, der Reihe nach auf Papier. Das ist der einzige Ersatzschlüssel für Ihr Vermögen.""",
    85: """<span class="wl-warn-i" aria-hidden="true">📵</span>
                  <span><b>Keine Fotos, keine Messenger, keine Notiz-App, keine Cloud.</b> Ein Foto der Seed-Phrase heißt: Die Coins sind weg, sobald Handy oder Konto kompromittiert sind.</span>""",
    86: """<span class="wl-warn-i" aria-hidden="true">🚫</span>
                  <span><b>Wer nach Ihrer Seed-Phrase fragt, ist zu 100 % ein Betrüger.</b> Kein Wallet-Hersteller, keine Börse und kein Polizist fragt danach.</span>""",
    87: """<span class="wl-tip-i" aria-hidden="true">📄</span>
                  <span>Schreiben Sie es auf zwei Blätter und verwahren Sie sie an <b>zwei getrennten Orten</b> (eine Schublade zu Hause, das Haus der Eltern). Ein Brand kann dann nicht beide holen.</span>""",
    88: None,
    89: """<span class="wl-tip-i" aria-hidden="true">🎉</span>
        <span><b>Alle vier Schritte geprüft.</b> Sehen Sie die Wallet-Adresse noch einmal an und prüfen Sie zuletzt, ob die Seed-Phrase an zwei Orten geteilt liegt.</span>""",
    90: """Die Häkchen liegen nur in diesem Browser (nichts geht an einen Server) und sind auf einem anderen Gerät oder im privaten Fenster wieder weg.""",

    # ---- 03 Finder
    91: """03 · In 10 Sekunden finden""",
    92: """Zwei Antworten, und Ihr Wallet-Typ steht fest""",
    93: """Wählen Sie Betrag und Zweck. Passender Wallet-Typ und Modell erscheinen sofort.""",
    94: """Keine einzige richtige Antwort · Ihre Lage zählt""",
    95: """<b>F1.</b> Wie viel Bitcoin halten Sie?""",
    96: """Unter 750 $""",
    97: """Über 7.500 $""",
    98: """<b>F2.</b> Wie wollen Sie sie verwahren?""",
    99: """Ich handle oft""",
    100: """Ich halte über Jahre""",
    101: """Der Betrag meint die Bitcoin, die Sie jetzt halten. Wollen Sie aufstocken, wählen Sie eine Stufe höher.
            Die Empfehlung ist allgemein und keine Anlageberatung.""",
    102: """<em aria-hidden="true">👆</em>
            <b>Tippen Sie links die zwei Fragen an</b>
            <span>Empfohlenes Wallet und Begründung erscheinen hier, sobald Sie wählen.</span>""",
    103: """03-2 · Vergleich""",
    104: """Vier beliebte Wallets auf einen Blick""",
    105: """Sicherheit und Komfort sind relativ; die Preise sind offizielle Shop-Preise vom 14. Dezember 2026.""",
    106: """Keine Affiliate-Links""",
    107: """Börsen-Wallet""",
    108: """Coinbase · Kraken · Binance""",
    109: """Kostenlos""",
    110: """Eine Bank, die es für Sie aufbewahrt""",
    111: """Anmeldung, Überweisung und Handel auf einem Bildschirm""",
    112: """Keine Seed-Phrase zu hüten""",
    113: """Die Schlüssel gehören nicht Ihnen""",
    114: """Blockiert, wenn Auszahlungen stoppen oder der Dienst ausfällt""",
    115: """<span>Sicherheit</span><i class="wl-g-track"><span class="wl-g-fill" style="width:35%;--c:#38bdf8"></span></i><b>35</b>""",
    116: """<span>Komfort</span><i class="wl-g-track"><span class="wl-g-fill" style="width:100%;--c:#f7931a"></span></i><b>100</b>""",
    117: """<span>Kosten</span><b>Kostenlos · Auszahlungsgebühr extra</b>""",
    118: """Mobile Wallet · Hot Wallet""",
    119: """BlueWallet""",
    120: """Kostenlos""",
    121: """Die Wallet in der Hosentasche""",
    122: """Sie halten Ihre eigenen Schlüssel""",
    123: """Kostenlos und Open Source, iPhone und Android""",
    124: """Verlorenes Handy oder Schadsoftware ist Ihr Risiko""",
    125: """Die Seed-Phrase verwalten Sie selbst""",
    126: """<span>Sicherheit</span><i class="wl-g-track"><span class="wl-g-fill" style="width:65%;--c:#22c55e"></span></i><b>65</b>""",
    127: """<span>Komfort</span><i class="wl-g-track"><span class="wl-g-fill" style="width:85%;--c:#f7931a"></span></i><b>85</b>""",
    128: """<span>Kosten</span><b>0 $</b>""",
    129: """Hardware-Wallet · Cold Wallet""",
    130: """Ledger Nano S Plus""",
    131: """Kostenpflichtig""",
    132: """Ein privater Safe ohne Internet""",
    133: """Schlüssel im Gerät, bestätigt auf seinem Display""",
    134: """USB-C an PC oder Android-Handy""",
    135: """Kein Standalone-Betrieb am iPhone""",
    136: """Gerätepreis, Versand, Support im Ausland""",
    137: """<span>Sicherheit</span><i class="wl-g-track"><span class="wl-g-fill" style="width:95%;--c:#f7931a"></span></i><b>95</b>""",
    138: """<span>Komfort</span><i class="wl-g-track"><span class="wl-g-fill" style="width:48%;--c:#f7931a"></span></i><b>48</b>""",
    139: """<span>Preis</span><b>Offizieller Shop 69 $</b>""",
    140: """Hardware-Wallet · Cold Wallet""",
    141: """Trezor Safe 3""",
    142: """Kostenpflichtig""",
    143: """Ein privater Safe ohne Internet""",
    144: """Offenes Design ist der Pluspunkt""",
    145: """Bestätigung über Display und Tasten""",
    146: """Kein Touchscreen (zwei Tasten)""",
    147: """Gerätepreis, Versand, Support im Ausland""",
    148: """<span>Sicherheit</span><i class="wl-g-track"><span class="wl-g-fill" style="width:94%;--c:#f7931a"></span></i><b>94</b>""",
    149: """<span>Komfort</span><i class="wl-g-track"><span class="wl-g-fill" style="width:50%;--c:#f7931a"></span></i><b>50</b>""",
    150: """<span>Preis</span><b>Offizieller Shop 79 $</b>""",
    151: """Die Preise sind die offiziellen Shops der Hersteller am 14. Dezember 2026 (69 $ und 79 $); Won-Angaben sind mit 1.325 ₩ je Dollar umgerechnet.
        Versand, Steuern und Wechselkurse verändern sie, und jeder Händler liegt anders. Diese Seite empfiehlt kein Produkt und erhält keine Provision. Prüfen Sie die Angaben des Herstellers.""",

    # ---- 04 FAQ
    152: """04 · Häufig gefragt""",
    153: """Die fünf Fragen, die Einsteiger am meisten stellen""",
    154: """Tippen Sie eine Frage an, um die Antwort zu öffnen.""",
    155: """JSON-LD enthalten""",
    156: """<span class="wb-q-no">01</span>
            <span class="wb-q-text">
              <strong>Wenn ich mein Handy verliere, sind die Coins dann weg?</strong>
              <span class="wb-q-lead">Nein. Die Coins liegen im Register, nicht im Handy. Mit der Seed-Phrase kommen sie zurück.</span>
            </span>""",
    157: """<strong>Die Coins bleiben im Blockchain-Register.</strong> Verloren ist nur die Hülle, die den Schlüssel hielt — das Handy. Installieren Sie dieselbe Wallet-App auf einem neuen Handy und geben Sie die 12–24 Seed-Wörter der Reihe nach ein, ist die Wallet wieder da.""",
    158: """<strong>Gehen die Seed-Wörter mit verloren, ist es endgültig vorbei.</strong> Eine Wallet hat kein „Passwort vergessen“. Die Wörter müssen auf Papier stehen, und Sie müssen wissen, wo dieses Papier liegt. Wer eine Börsen-App nutzt, kommt über Login und Identitätsprüfung wieder hinein.""",
    159: """<span class="wb-q-no">02</span>
            <span class="wb-q-text">
              <strong>Was kostet eine Übertragung?</strong>
              <span class="wb-q-lead">Derzeit etwa 0,10–0,20 $ je Übertragung. Bei vollem Netz Tausende Won.</span>
            </span>""",
    160: """<strong>Die Gebühr richtet sich danach, wie voll das Netzwerk ist.</strong> Am 14. Dezember 2026 lag die empfohlene Gebühr bei 1 sat/vB — ruhig — und eine gewöhnliche Übertragung kostete etwa 0,10–0,20 $. Bei Andrang kosten dieselben Coins Tausende Won.""",
    161: """<strong>Die Börse verlangt zusätzlich ihre Auszahlungsgebühr.</strong> Wer von einer koreanischen Börse wie Upbit oder Bithumb auszahlt, zahlt eine feste Gebühr, die im Auszahlungsfenster steht. Zwischen Ihren eigenen Wallets fällt keine Börsengebühr an, nur die Netzwerkgebühr.""",
    162: """<strong>Wechseln Sie das Netzwerk nicht, um zu sparen.</strong> Ein „billigeres Netzwerk“ macht daraus eine andere Coin, nicht Bitcoin.""",
    163: """<span class="wb-q-no">03</span>
            <span class="wb-q-text">
              <strong>Warum ist ein kleiner Test nötig?</strong>
              <span class="wb-q-lead">Eine Übertragung lässt sich nicht stornieren. Der Test begrenzt den Preis eines Fehlers auf 10–20 $.</span>
            </span>""",
    164: """<strong>Einmal gesendet, lässt sich eine Bitcoin-Übertragung nicht zurückholen.</strong> Es gibt kein „Ich habe es an die falsche Stelle geschickt, bitte zurück“ wie bei einer Überweisung. Bei einer fremden Gegenpartei erst recht nicht.""",
    165: """<strong>Ein falsches Zeichen oder ein falsches Netzwerk, und die Coins sind weg.</strong> Selbst beim Kopieren kann ein Leerzeichen mitkommen, oder die Börse hat ein anderes Netzwerk vorausgewählt. Ein Test von 10–20 $ zeigt das zu einem kleinen Preis.""",
    166: """<strong>Senden Sie den Rest, wenn der Test angekommen ist.</strong> Alles auf einmal und ungeprüft zu senden, ist der häufigste Einsteigerfehler.""",
    167: """<span class="wb-q-no">04</span>
            <span class="wb-q-text">
              <strong>Kann ich die Coins einfach auf der Börse lassen?</strong>
              <span class="wb-q-lead">Bei kleinen Beträgen und Handel ja. Bei einer großen Summe über Jahre nein.</span>
            </span>""",
    168: """<strong>Eine Börsen-Wallet ist kein Safe, sondern ein Konto, das die Börse Ihnen leiht.</strong> Das Guthaben auf dem Bildschirm sind keine Bitcoin, deren Schlüssel Sie halten, sondern ein als Ihr Betrag geführter Posten im Register der Börse.""",
    169: """<strong>Stoppt die Börse Auszahlungen, kommen Sie nicht an die Coins.</strong> Hacks, Abschaltungen und eingefrorene Einzahlungen hat es alles gegeben — ohne eigenen Schlüssel können Sie nichts tun.""",
    170: """<strong>Eine praktische Regel.</strong> Geld, mit dem Sie handeln, bleibt auf der Börse; Geld, das Monate oder Jahre liegt, geht in Ihre eigene Wallet. Bei großen Beträgen schlägt die Hardware-Wallet die mobile.""",
    171: """<span class="wb-q-no">05</span>
            <span class="wb-q-text">
              <strong>Was passiert, wenn ich die Seed-Phrase verliere?</strong>
              <span class="wb-q-lead">Nichts kann sie wiederherstellen. Darum ist Aufbewahren wichtiger als Kaufen.</span>
            </span>""",
    172: """<strong>Die Seed-Phrase ist der einzige Ersatzschlüssel.</strong> Bricht das Gerät oder ist das Handy weg, gibt es ohne die Wörter keinen Zugang zum Vermögen, und kein Support stellt es wieder her.""",
    173: """<strong>Zeigen Sie sie jemandem, kann dieser alles nehmen.</strong> Die Seed-Phrase ist kein Passwort, sondern der Schlüssel selbst. Anrufe, Nachrichten und Websites, die sie „zur Prüfung“ erfragen, sind Betrug.""",
    174: """<strong>Die sichere Reihenfolge.</strong> ① von Hand auf Papier ② Reihenfolge prüfen ③ auf zwei getrennte Orte verteilen ④ nie in Foto, Messenger, Notiz-App oder Cloud lassen. Mehr braucht es nicht.""",

    # ---- Abschluss
    175: """Auch lesenswert""",
    176: """<a class="related-item" href="/en/why-bitcoin.html"><span>Einstieg</span><strong>Warum es Bitcoin gibt — in 3 Minuten erklärt</strong></a>
          <a class="related-item" href="/en/guides/bitcoin-wallet-transfer.html"><span>Anleitung</span><strong>Bitcoin in die eigene Wallet in 4 Schritten — Bild für Bild</strong></a>
          <a class="related-item" href="/en/bottom.html"><span>Werkzeug</span><strong>Boden-Dashboard — ist das gerade billig?</strong></a>""",
    177: """<strong>Keine Anlageberatung</strong> — Alle Zahlen und Texte auf dieser Seite dienen der Information und sind keine Empfehlung, ein Vermögen oder ein Wallet-Produkt zu kaufen oder zu verkaufen.
      Gebühren und Preise gelten zum Stichtag (2026.12.14) und können sich ändern. Wer eine Wallet nutzt, trägt die Verantwortung für Schlüsselverwaltung und Übertragung.
      Krypto-Werte sind hochriskant, ein Totalverlust ist möglich; jede Entscheidung und ihr Ergebnis liegen bei Ihnen.
      <a href="/en/about.html#disclaimer">Vollständiger Haftungshinweis</a>""",
    196: """<span>Daten: CoinGecko, alternative.me, mempool.space</span>""",
}
