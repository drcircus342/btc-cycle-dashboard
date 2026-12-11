# -*- coding: utf-8 -*-
import json
import os

"""Altcoins /de/altcoins.html — Deutsch (Quelle: en/altcoins.html). IDs: tools/i18n/segments/en__altcoins.json"""

ATTRS = {
    "title": """Top 30 Altcoins nach Marktkapitalisierung: 10-Tage-Rendite &amp; Risiko | BT Cycle""",
    "meta:description": """Die 30 größten Altcoins nach Marktkapitalisierung: laufendes Ranking, 10-Tage-Rendite, Rückgang vom ATH, Bitcoin-Dominanz und FDV-Verwässerungsrisiko. USD und KRW.""",
    "meta:keywords": """altcoin ranking, top 30 altcoins, altcoin marktkapitalisierung, 10 tage rendite, altcoin risiko, FDV, token unlock, bitcoin dominanz, altseason""",
    "meta:author": """Chiyong Kim | Betreiber von BT Cycle""",
    "meta:og:title": """Top 30 Altcoins nach Marktkapitalisierung: 10-Tage-Rendite &amp; Risiko | BT Cycle""",
    "meta:og:description": """Die 30 größten Altcoins nach Marktkapitalisierung: laufendes Ranking, 10-Tage-Rendite, Rückgang vom ATH, Bitcoin-Dominanz und FDV-Verwässerungsrisiko. USD und KRW.""",
    "meta:twitter:title": """Altcoin-Marktkapitalisierung Top 30""",
    "meta:twitter:description": """Die 30 größten Altcoins nach Marktkapitalisierung: laufendes Ranking, 10-Tage-Rendite, Rückgang vom ATH, Bitcoin-Dominanz und FDV-Verwässerungsrisiko. USD und KRW.""",
}

ALTS = {
    "Sort by": """Sortieren nach""",
    "Currency": """Währung""",
    "Category": """Kategorie""",
    "Search coins": """Coins suchen""",
    "10-day trend": """10-Tage-Trend""",
    "Bitcoin dominance from 2013 to now": """Bitcoin-Dominanz von 2013 bis heute""",
    "Search name or ticker": """Name oder Ticker suchen""",
}

LD = {
    "Altcoin Market Cap Top 30": """Altcoin-Marktkapitalisierung Top 30""",
    "The 30 largest altcoins by market cap: live ranking, 10-day returns, drawdown from ATH, Bitcoin dominance and FDV dilution risk. USD and KRW.":
        """Die 30 größten Altcoins nach Marktkapitalisierung: laufendes Ranking, 10-Tage-Rendite, Rückgang vom ATH, Bitcoin-Dominanz und FDV-Verwässerungsrisiko. USD und KRW.""",
    "Bitcoin dominance from 2013 to now": """Bitcoin-Dominanz von 2013 bis heute""",
}

# Wiederkehrende Bausteine der dynamisch erzeugten Coin-Zeilen und -Karten
POST = [
    (r">10일<", ">10 T.<"),
    (r"Market cap \$", "Marktwert $"),
    (r"vs ATH", "ggü. ATH"),
    (r" · circ ", " · Umlauf "),
    (r"smart contracts", "Smart Contracts"),
    (r"exchange chain", "Börsen-Chain"),
    (r"high-throughput chain", "Hochdurchsatz-Chain"),
    (r"on-chain exchange", "On-Chain-Börse"),
    (r"Privacy coin", "Privacy-Coin"),
    (r"thin liquidity", "dünne Liquidität"),
    (r"thin liquidity", "dünne Liquidität"),
    (r"Exchange token", "Börsen-Token"),
    (r"meme · high vol", "Meme · hohe Volatilität"),
    (r"high risk", "hohes Risiko"),
    (r"Meme · the original", "Meme · das Original"),
    (r"Oracle · data", "Orakel · Daten"),
    (r"Payments · Bitcoin fork", "Zahlungen · Bitcoin-Fork"),
    (r"AI-friendly chain", "KI-freundliche Chain"),
    (r"New listing · high dilution", "Neues Listing · hohe Verwässerung"),
    (r"Institutional chain", "Institutionelle Chain"),
    (r"Move language", "Move-Sprache"),
    (r"Telegram ecosystem", "Telegram-Ökosystem"),
    (r"enterprise hashgraph", "Enterprise-Hashgraph"),
    (r"Crypto.com chain", "Crypto.com-Chain"),
    (r"AI · decentralized training", "KI · dezentrales Training"),
    (r"Infra · interoperability", "Infra · Interoperabilität"),
    (r"DeFi · lending", "DeFi · Kredite"),
    (r"Privacy · Monero", "Privacy · Monero"),
    (r"L1 · payments", "L1 · Zahlungen"),
    (r"Payments", "Zahlungen"),
]

PAGE = {
    14: """Altcoin Top 30""",
    15: """Top <span class="hl">30 Altcoins</span> &amp; 10-Tage-Rendite""",
    16: """
        Die <strong>30 größten Altcoins nach Marktkapitalisierung</strong>, ohne Bitcoin und Stablecoins, laufend sortiert.
        Vergleichen Sie Kurs, Marktkapitalisierung, die Rendite der letzten 10 Tage und den Rückgang vom Allzeithoch in einer Tabelle —
        und lesen Sie dann die <strong>Risiken, die Sie vor dem Kauf eines Altcoins prüfen müssen</strong>.
      """,
    17: """
        <span class="hv-fact">Umfang <strong>30 Altcoins</strong></span>
        <span class="hv-fact">Basis <strong id="altBasisFact">Schlusskurs 1. Dez. 2026</strong></span>
        <span class="hv-fact">Aktualisierung <strong>alle 3 Min.</strong></span>
        <span class="hv-fact">Währung <strong>USD · KRW</strong></span>
      """,
    18: """
           <span class="k">Im Plus über 10 Tage</span>
           <span class="v" id="altKpiUp">1 / 30</span>
           <span class="s" id="altKpiUpSub">im Plus von 30</span>
        """,
    19: """
           <span class="k">Median über 10 Tage</span>
           <span class="v" id="altKpiMedian">-14.04%</span>
           <span class="s">Median der 30 Renditen</span>
        """,
    20: """
           <span class="k">Größter Gewinner (10 T.)</span>
           <span class="v" id="altKpiBest">+79.72%</span>
           <span class="s" id="altKpiBestSub">BTW</span>
        """,
    21: """
           <span class="k">Bitcoin-Dominanz</span>
           <span class="v" id="altKpiDom">54.0%</span>
           <span class="s" id="altKpiDomSub">höher ist schlechter für Altcoins</span>
        """,
    22: """01 · Zuerst lesen""",
    23: """Altcoins sind deutlich riskanter als Bitcoin""",
    24: """Prüfen Sie diese vier Punkte, bevor Sie die Tabelle lesen. Eine gut aussehende Zahl beseitigt das Risiko nicht.""",
    25: """Warnung — Altcoin-Investments verlangen echte Vorsicht""",
    26: """
              Altcoins steigen viel stärker und brechen viel härter ein als Bitcoin. <strong>Auch die Top-30-Coins sind keine Ausnahme</strong>,
              und der Verlust des größten Teils des Kapitals ist immer wieder vorgekommen.
            """,
    27: """
            <b>1. Die Volatilität ist eine andere</b>
            In früheren Bärenmärkten fielen große Altcoins um <strong>80 % bis 99 %</strong> von ihren Hochs — tiefer als Bitcoins
            70–85 %, und langsamer in der Erholung.
          """,
    28: """
            <b>2. Das Angebot wird laufend freigesetzt — FDV-Verwässerung</b>
            Wenn die zirkulierende Marktkapitalisierung nur ein Bruchteil der FDV ist, kommt mehr Angebot. Unlocks, Foundation-Wallets und
            Zuteilungen an Frühinvestoren können den Preis verwässern.
          """,
    29: """
            <b>3. Delisting und ausgetrocknete Liquidität</b>
            Dünnere Orderbücher bedeuten, dass ein bescheidener Verkauf den Preis hart bewegt, und ein Delisting kann es unmöglich machen,
            Ihr Kapital überhaupt zurückzuholen.
          """,
    30: """
            <b>4. Steigende Bitcoin-Dominanz zieht Altcoins nach unten</b>
            In Risk-off-Phasen fließt Kapital in Bitcoin. Steigt die Dominanz, fallen Altcoins meist härter als Bitcoin.
          """,
    31: """Fünf Prüfungen, bevor Sie einen Altcoin kaufen""",
    32: """Rendite gegen Bitcoin""",
    33: """Vergleichen Sie denselben Zeitraum mit Bitcoin. Hat der Altcoin schlechter abgeschnitten, ist das Halten schwer zu rechtfertigen.""",
    34: """Marktkapitalisierung gegen FDV""",
    35: """Prüfen Sie, welcher Anteil der FDV bereits zirkuliert. Je größer die Lücke, desto mehr Angebot kommt noch. Der Wert steht unter der Marktkapitalisierung.""",
    36: """Unlock-Kalender""",
    37: """Kennen Sie Termine und Größe der Token-Unlocks. Große Unlocks können den Preis belasten.""",
    38: """Einnahmen und Überlebensfähigkeit""",
    39: """Verdient das Projekt Gebühren? Kann sich die Foundation jahrelang finanzieren? Eine Coin, die nur von Kurssteigerungen getragen wird, hält selten lange.""",
    40: """Kleine Größe, Streuung, Stop-Loss""",
    41: """Setzen Sie nur Geld ein, dessen Verlust Sie verkraften, streuen Sie über mehrere Coins und notieren Sie sich vor dem Kauf ein Stop-Loss-Niveau.""",
    42: """02 · Laufendes Ranking""",
    43: """Top 30 Altcoins nach Marktkapitalisierung""",
    44: """
            Sortiert nach Marktkapitalisierung, Bitcoin, Stablecoins und Gold-Token ausgeschlossen.
            Die 10-Tage-Rendite ist <strong>(aktueller Kurs / Schlusskurs vor 10 Tagen − 1)</strong>.
            KRW nutzt denselben gemeinsamen Kurs wie die anderen Seiten. <span class="fx-note" id="fxSource">1.326 ₩ je USD · aus CoinGecko-Kursen · Schluss 10. Dez. 2026</span>
          """,
    45: """<input type="radio" name="altSort" value="cap" checked><span>Marktkapitalisierung</span>""",
    46: """<input type="radio" name="altSort" value="ret"><span>10-Tage-Rendite</span>""",
    47: """<input type="radio" name="altSort" value="dd"><span>Rückgang</span>""",
    48: """<input type="radio" name="altCur" value="usd" checked><span>USD</span>""",
    49: """<input type="radio" name="altCur" value="krw"><span>KRW</span>""",
    50: """<input type="radio" name="altCat" value="all" checked><span>Alle</span>""",
    51: """<input type="radio" name="altCat" value="l1"><span>L1/Infra</span>""",
    52: """<input type="radio" name="altCat" value="defi"><span>DeFi</span>""",
    53: """<input type="radio" name="altCat" value="ai"><span>KI/Daten</span>""",
    54: """<input type="radio" name="altCat" value="risk"><span>Meme/Risiko</span>""",
    55: """
        <span class="dot" id="altStatusDot"></span>
        <span id="altStatusText">Gespeicherter Schnappschuss · aktualisiert 2026-12-11</span>
      """,
    56: """Rang, Kurs, Marktkapitalisierung, 10-Tage-Rendite, 24-Stunden-Änderung und Rückgang vom Allzeithoch für die 30 größten Altcoins""",
    57: """Coin""",
    58: """Kurs""",
    59: """Marktkapitalisierung""",
    60: """10 T.""",
    61: """24 h""",
    62: """ggü. ATH""",
    63: """10-Tage-Trend""",
    154: """Seitlich scrollen für Rückgang vom ATH und Trend →""",
    245: """
        <strong>Basis</strong> <span id="altBasisNote">2026-12-01</span> Schlusskurs.
        Ausgeschlossen: Bitcoin, wrapped BTC und ETH, Stablecoins (USDT, USDC, DAI, USDe, PYUSD, RLUSD und andere Tokens nahe 1 $),
        Gold-Token (XAUT, PAXG), tokenisierte Fonds (BUIDL, USYC und ähnliche) und Liquid-Staking-Derivate.
        <em>FDV</em> unter der Marktkapitalisierung ist die vollständig verwässerte Bewertung, <em>Umlauf</em> der bereits zirkulierende Anteil der FDV.
      """,
    246: """03 · Zyklus und Zuflüsse""",
    247: """Die Bitcoin-Dominanz entscheidet über die Altcoin-Welle""",
    248: """Altcoins bewegen sich nicht von selbst. Dieselbe Coin kann sich verdoppeln oder halbieren, je nachdem, wo Bitcoin in seinem Zyklus steht und wohin die Dominanz läuft.""",
    249: """Bitcoin-Dominanz aktuell""",
    250: """
           <span class="v" id="altDomValue">54.05%</span>
           <span class="u">Anteil von Bitcoin an der gesamten Krypto-Marktkapitalisierung</span>
        """,
    251: """
          Steigt die Dominanz, rotiert Kapital in Bitcoin. Altcoin-Marktkapitalisierungen schrumpfen, und im selben Ausverkauf
          fallen Altcoins meist härter. Dreht die Dominanz, verteilt sich Kapital in Altcoins, und eine „Altcoin-Saison“
          folgt manchmal. Das ist ein Muster aus früheren Zyklen, keine Garantie.
        """,
    252: """Wöchentliche Stichprobe von CoinMarketCap (ab April 2013, alle 7 Tage). Die laufende Zahl oben kommt von CoinGecko (CoinPaprika als Ausweichquelle); das Coin-Universum unterscheidet sich, daher können beide 2–3 Punkte auseinanderliegen.""",
    253: """1. Bitcoin bewegt sich zuerst""",
    254: """Kehrt Liquidität zurück, geht großes Kapital zuerst in den tiefsten Markt. Altcoin-Rallys folgen meist, sobald die Bitcoin-Bewegung etabliert ist.""",
    255: """2. Altcoins fangen den Überlauf""",
    256: """Stockt Bitcoin, rotiert das verbleibende Geld in billigere Altcoins. Die Rotation kann schnell und heftig sein, aber oft kurzlebig.""",
    257: """3. In Risk-off werden Altcoins zuerst verkauft""",
    258: """Steigen die Zinsen oder wackelt der Markt, kehrt das Geld zu Bitcoin zurück, und die dünnsten Altcoins werden zuerst verkauft. Bemessen Sie Altcoin-Positionen mit Geld, dessen Verlust Sie verkraften.""",
    259: """Sinnvoll zusammen""",
    260: """
          Lesen Sie Altcoins mit der Position von Bitcoin im Kopf:
          <a href="/en/bottom.html">das Dashboard zur Bodenwahrscheinlichkeit</a> zeigt, wo der Zyklus steht,
          <a href="/en/halving.html">die Seite zu Halving und Vier-Jahres-Zyklus</a> zeigt die Zeit bis zum nächsten Halving, und
          <a href="/en/guides/btc-dominance.html">der Dominanz-Guide</a> zeigt, wie sich BTC.D bewegt, wenn Geld in Altcoins rotiert.
        """,
    261: """04 · Wie man die Zahlen liest""",
    262: """Diese Tabelle lesen, ohne sich selbst zu täuschen""",
    263: """10-Tage-Rendite""",
    264: """
            Aktueller Kurs geteilt durch den Schlusskurs vor 10 Tagen. Zehn Tage sind kurz, ein einzelner Ausschlag kann die Zahl verzerren.
            Vergleichen Sie sie mit dem Median über alle 30, um die Richtung des Marktes zu lesen.
          """,
    265: """Rückgang vom Allzeithoch""",
    266: """
            Wie weit der Kurs unter seinem Rekordhoch liegt. -90 % bedeutet ein Zehntel des Hochs — und ein 10-faches ist nötig, um zurückzukommen.
            Ein großer Rückgang allein heißt nicht billig.
          """,
    267: """Marktkapitalisierung und FDV""",
    268: """
            Die Marktkapitalisierung bewertet die bereits zirkulierenden Coins; die FDV bewertet das maximale Angebot zum heutigen Kurs.
            Ein niedriger Umlaufanteil bedeutet, dass mehr Angebot kommt.
          """,
    269: """Quellen und Aktualisierung""",
    270: """
            Kurse und Marktkapitalisierungen kommen aus der öffentlichen CoinGecko-API (CoinPaprika, falls das scheitert) in einem einzigen Aufruf,
            alle drei Minuten aktualisiert. Die 10-Tage-Basis ist ein Tagesschluss, der beim Bau der Seite gespeichert wurde.
            Ist die API blockiert, fällt die Seite auf den gespeicherten Schnappschuss zurück und sagt das über der Tabelle.
          """,
    271: """Formeln und ein durchgerechnetes Beispiel""",
    272: """10-Tage-Rendite = (Kurs ÷ Schlusskurs vor 10 Tagen − 1) × 100""",
    273: """Rückgang vom ATH = (Kurs ÷ Allzeithoch − 1) × 100""",
    274: """Umlaufanteil = Marktkapitalisierung ÷ FDV""",
    275: """<span>1,60 $ vor zehn Tagen → 2,00 $ jetzt</span><span>+25 %</span>""",
    276: """<span>ATH 5,00 $ → 2,00 $ jetzt</span><span>−60 % (+150 % zur Erholung)</span>""",
    277: """<span>200 Mio. $ Marktwert, 1 Mrd. $ FDV</span><span>20 % im Umlauf</span>""",
    278: """Vier Arten, wie die Zahlen täuschen""",
    279: """<strong>Ein großer Rückgang heißt nicht billig.</strong> Manche Coins erholen sich von −90 %, andere fallen weiter.""",
    280: """<strong>Die Marktkapitalisierung allein verbirgt das Angebot.</strong> Ein niedriger Umlaufanteil verwässert den Kurs beim nächsten Unlock.""",
    281: """<strong>10-Tage-Renditen messen Hitze, nicht Richtung.</strong> Ein Ausschlag ordnet die Tabelle neu.""",
    282: """<strong>Eine Altcoin-Saison braucht eine drehende Dominanz.</strong> Solange die Dominanz steigt, fallen die meisten Altcoins gemeinsam.""",
    283: """FAQ""",
    284: """Häufige Fragen""",
    285: """Was gilt hier als Altcoin?""",
    286: """
            Alles außer Bitcoin. Diese Seite sortiert die 30 größten nach Marktkapitalisierung, lässt aber Stablecoins (USDT, USDC, DAI
            und andere Tokens nahe einem Dollar), Gold-Token (XAUT, PAXG), wrapped Bitcoin und Liquid-Staking-Derivate aus.
            Ein Token, der an den Dollar gebunden ist, hat keine sinnvolle Rendite zum Vergleich, und Bitcoin ist der Maßstab,
            an dem die Altcoins gemessen werden.
          """,
    287: """Wie wird die 10-Tage-Rendite berechnet?""",
    288: """
            (Aktueller Kurs / Schlusskurs vor 10 Tagen − 1) × 100. Der Basis-Schlusskurs kommt aus Tagesskerzendaten, die mit der Seite
            gespeichert werden (das Basisdatum steht unter der Tabelle); der aktuelle Kurs wird alle drei Minuten aktualisiert. Eine kostenlose
            API einzeln für 30 Coins abzufragen läuft ins Rate-Limit (429), also holt die Seite 250 Coins in einem Aufruf, sortiert sie neu
            und vergleicht jede mit ihrem gespeicherten Basis-Schlusskurs.
          """,
    289: """Warum ist die FDV wichtig?""",
    290: """
            Die FDV (vollständig verwässerte Bewertung) ist der Marktwert, wenn das maximale Angebot bereits zirkulieren würde. Liegt die zirkulierende
            Marktkapitalisierung weit unter der FDV, steht viel Angebot noch aus. Unlocks und Zuteilungen an Foundation oder Frühinvestoren
            können den Preis verwässern, auch wenn die Nachfrage gleich bleibt — die Lücke zwischen Marktkapitalisierung und FDV lohnt also den ersten Blick.
          """,
    291: """Warum sind Altcoins riskanter als Bitcoin?""",
    292: """
            Erstens fallen sie tiefer: In früheren Bärenmärkten verloren viele große Altcoins 80 % bis 99 % von ihren Hochs.
            Zweitens erhöhen Token-Unlocks und FDV-Verwässerung das Angebot. Drittens sind Delisting und Liquiditätsabfluss echte Risiken.
            Viertens rotiert bei steigender Bitcoin-Dominanz Kapital in Bitcoin, und Altcoins schwächeln tendenziell gemeinsam.
          """,
    293: """Was sollte ich prüfen, bevor ich einen Altcoin kaufe?""",
    294: """
            Fünf Dinge: die Rendite über denselben Zeitraum mit Bitcoin vergleichen, die zirkulierende Marktkapitalisierung mit der FDV vergleichen,
            den Unlock-Kalender prüfen, prüfen, ob das Projekt echte Einnahmen und einen Finanzierungshorizont hat, und Positionsgröße,
            Streuung und Stop-Loss-Niveau vor dem Kauf festlegen.
          """,
    295: """Sollte ich einfach die Spitze dieser Liste kaufen?""",
    296: """
            Nein. Diese Tabelle ist ein Informationswerkzeug, das Marktkapitalisierungs-Rang und jüngste Kursbewegung zeigt; sie ist keine
            Empfehlung und keine Anlageberatung. Eine große Marktkapitalisierung bedeutet nicht sicher, und vergangene Renditen garantieren
            keine künftigen.
          """,
    297: """
        <strong>Keine Anlageberatung</strong> — Diese Seite dient nur der Information und ist keine Empfehlung, einen Vermögenswert zu kaufen oder zu verkaufen.
        Altcoins sind volatiler als Bitcoin und ein Totalverlust des Kapitals ist möglich. Angezeigte Kurse können verzögert oder ungenau sein,
        und ein hoher Marktkapitalisierungs-Rang bedeutet keine Sicherheit. Jede Entscheidung und ihre Folgen liegen beim Anleger selbst.
      """,
    299: """Kostenlose Werkzeuge und Guides, die den Bitcoin-Zyklus in Zahlen lesen. Keine Kaufrufe — Rechner, mit denen Sie selbst entscheiden.""",
}

LABELS = {
    "Ethereum · L1 · smart contracts": """Ethereum · L1 · Smart Contracts""",
    "BNB · L1 · exchange chain": """BNB · L1 · Börsen-Chain""",
    "XRP · L1 · payments": """XRP · L1 · Zahlungen""",
    "Solana · L1 · high-throughput chain": """Solana · L1 · Hochdurchsatz-Chain""",
    "Hyperliquid · L1 · on-chain exchange": """Hyperliquid · L1 · On-Chain-Börse""",
    "Zcash · Privacy coin": """Zcash · Privacy-Coin""",
    "LEO Token · Exchange token": """LEO Token · Börsen-Token""",
    "Dogecoin · Meme · the original": """Dogecoin · Meme · das Original""",
    "Chainlink · Oracle · data": """Chainlink · Orakel · Daten""",
    "Stellar · L1 · payments": """Stellar · L1 · Zahlungen""",
    "Bitcoin Cash · L1 · Bitcoin fork": """Bitcoin Cash · L1 · Bitcoin-Fork""",
    "NEAR Protocol · L1 · AI-friendly chain": """NEAR Protocol · L1 · KI-freundliche Chain""",
    "Litecoin · Payments · Bitcoin fork": """Litecoin · Zahlungen · Bitcoin-Fork""",
    "Bitway · New listing · high dilution": """Bitway · Neues Listing · hohe Verwässerung""",
    "Canton · Institutional chain": """Canton · Institutionelle Chain""",
    "Avalanche · L1 · subnets": """Avalanche · L1 · Subnets""",
    "Sui · L1 · Move language": """Sui · L1 · Move-Sprache""",
    "Gram (prev. Toncoin) · L1 · Telegram ecosystem": """Gram (früher Toncoin) · L1 · Telegram-Ökosystem""",
    "Hedera · L1 · enterprise hashgraph": """Hedera · L1 · Enterprise-Hashgraph""",
    "Cronos · L1 · Crypto.com chain": """Cronos · L1 · Crypto.com-Chain""",
    "OKB · Exchange token · OKX": """OKB · Börsen-Token · OKX""",
    "Bittensor · AI · decentralized training": """Bittensor · KI · dezentrales Training""",
    "Quant · Infra · interoperability": """Quant · Infrastruktur · Interoperabilität""",
    "Aave · DeFi · lending": """Aave · DeFi · Kredite""",
}

ALLOW = set("""
ethereum binance solana tron hyperliquid zcash leo dogecoin monero chainlink cardano stellar near
protocol litecoin bitway canton avalanche sui uniswap gram toncoin hedera shiba inu cronos crypto
com okb okx bittensor quant pepe aave subnets hashgraph move meme defi dex privacy coin token chain
fork listing
""".split())


def _locate(s):
    for _en, _tr in LABELS.items():
        s = s.replace(_en, _tr)
    s = s.replace(" · circ ", " · Umlauf ")
    s = s.replace(">10일<", ">10 T.<")
    s = s.replace("Market cap<b>", "Marktwert<b>")
    s = s.replace("vs ATH<b>", "ggü. ATH<b>")
    return s


_SEG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                                   "segments", "en__altcoins.json"), encoding="utf-8"))
for _s in _SEG["segments"]:
    if any(k in _s["en"] for k in ("alt-sub", "alt-cap-sub", "alt-card-id", "alt-cat-line", "10일")):
        PAGE[_s["id"]] = _locate(_s["en"])
