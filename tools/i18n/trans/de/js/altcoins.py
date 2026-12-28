# -*- coding: utf-8 -*-
"""altcoins.js — Textbausteine (Deutsch)."""

LIT = {
    "daily close": "Schluss",
    "updated": "aktualisiert",
    "up out of 30": "im Plus von 30",
    "{n} awaiting 10-day price": "{n} mit 10-Tage-Preis ausstehend",
    "median": "Median",
    "higher is worse for altcoins": "höher ist schlechter für Altcoins",
    "circulating": "Umlauf",
    "10-day trend": "10-Tage-Trend",
    "10d": "10 T.",
    "24h": "24 Std.",
    "no baseline": "keine Basis",
    "reference data synced": "Referenzdaten synchronisiert",
    "Loading prices…": "Kurse werden geladen …",
    "Live": "Live",
    "Saved snapshot": "Gespeicherter Schnappschuss",
    "Close 10 days ago": "Schlusskurs vor 10 Tagen",
    "No coins match these filters": "Keine Coins passen zu diesen Filtern",
    "Top gainer": "Größter Gewinner",
    "Rank": "Rang",
    "Price": "Kurs",
    "Market cap": "Marktwert",
    "vs ATH": "ggü. ATH",
    "meme · high vol": "Meme · hohe Volatilität",
    "high risk": "hohes Risiko",
    "thin liquidity": "dünne Liquidität",
    "Etc": "Sonstige",
    "Other": "Andere",
    "Infra": "Infrastruktur",
    "Meme": "Meme",
    "Could not load the dataset. Please refresh in a moment.":
        "Der Datensatz konnte nicht geladen werden. Bitte aktualisieren Sie in einem Moment.",
}

# Kategorie-Beschriftungen aus assets/data/altcoins-snapshot.json (Feld category_label_en)
_LABELS = {
    "Ethereum · L1 · smart contracts": "Ethereum · L1 · Smart Contracts",
    "BNB · L1 · exchange chain": "BNB · L1 · Börsen-Chain",
    "XRP · L1 · payments": "XRP · L1 · Zahlungen",
    "Solana · L1 · high-throughput chain": "Solana · L1 · Hochdurchsatz-Chain",
    "Hyperliquid · L1 · on-chain exchange": "Hyperliquid · L1 · On-Chain-Börse",
    "Zcash · Privacy coin": "Zcash · Privacy-Coin",
    "LEO Token · Exchange token": "LEO Token · Börsen-Token",
    "Dogecoin · Meme · the original": "Dogecoin · Meme · das Original",
    "Chainlink · Oracle · data": "Chainlink · Orakel · Daten",
    "Stellar · L1 · payments": "Stellar · L1 · Zahlungen",
    "Bitcoin Cash · L1 · Bitcoin fork": "Bitcoin Cash · L1 · Bitcoin-Fork",
    "NEAR Protocol · L1 · AI-friendly chain": "NEAR Protocol · L1 · KI-freundliche Chain",
    "Litecoin · Payments · Bitcoin fork": "Litecoin · Zahlungen · Bitcoin-Fork",
    "Bitway · New listing · high dilution": "Bitway · Neues Listing · hohe Verwässerung",
    "Canton · Institutional chain": "Canton · Institutionelle Chain",
    "Avalanche · L1 · subnets": "Avalanche · L1 · Subnets",
    "Sui · L1 · Move language": "Sui · L1 · Move-Sprache",
    "Gram (prev. Toncoin) · L1 · Telegram ecosystem": "Gram (früher Toncoin) · L1 · Telegram-Ökosystem",
    "Hedera · L1 · enterprise hashgraph": "Hedera · L1 · Enterprise-Hashgraph",
    "Cronos · L1 · Crypto.com chain": "Cronos · L1 · Crypto.com-Chain",
    "OKB · Exchange token · OKX": "OKB · Börsen-Token · OKX",
    "Bittensor · AI · decentralized training": "Bittensor · KI · dezentrales Training",
    "Quant · Infra · interoperability": "Quant · Infrastruktur · Interoperabilität",
    "Aave · DeFi · lending": "Aave · DeFi · Kredite",
}

import json as _json
import pprint as _pprint

REPLACE = [
    ('o.label = STR.lang === "en" ? o.catEn : o.catKo;',
     'o.label = (%s)[o.catEn] || o.catEn;' % _pprint.pformat(_LABELS, width=200, sort_dicts=False)),
]
