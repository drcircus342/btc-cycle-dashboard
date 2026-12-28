# -*- coding: utf-8 -*-
"""altcoins.js — テキスト部品（日本語）。"""

LIT = {
    "daily close": "終値",
    "updated": "更新",
    "up out of 30": "30銘柄中",
    "{n} awaiting 10-day price": "{n}銘柄は10日前価格を集計待ち",
    "median": "中央値",
    "higher is worse for altcoins": "高いほどアルトに不利",
    "circulating": "流通",
    "10-day trend": "10日間の推移",
    "10d": "10日",
    "24h": "24時間",
    "no baseline": "基準なし",
    "reference data synced": "基準データを同期",
    "Loading prices…": "価格を読み込み中…",
    "Live": "リアルタイム",
    "Saved snapshot": "保存済みスナップショット",
    "Close 10 days ago": "10日前の終値",
    "No coins match these filters": "この条件に合うコインがありません",
    "Top gainer": "最大の上昇",
    "Rank": "順位",
    "Price": "価格",
    "Market cap": "時価総額",
    "vs ATH": "ATH比",
    "meme · high vol": "ミーム · 高ボラ",
    "high risk": "高リスク",
    "thin liquidity": "薄い流動性",
    "Etc": "その他",
    "Other": "その他",
    "Infra": "インフラ",
    "Meme": "ミーム",
    "Could not load the dataset. Please refresh in a moment.":
        "データを読み込めませんでした。少ししてから再読み込みしてください。",
}

_LABELS = {
    "Ethereum · L1 · smart contracts": "Ethereum · L1 · スマートコントラクト",
    "BNB · L1 · exchange chain": "BNB · L1 · 取引所チェーン",
    "XRP · L1 · payments": "XRP · L1 · 決済",
    "Solana · L1 · high-throughput chain": "Solana · L1 · 高スループットチェーン",
    "Hyperliquid · L1 · on-chain exchange": "Hyperliquid · L1 · オンチェーン取引所",
    "Zcash · Privacy coin": "Zcash · プライバシーコイン",
    "LEO Token · Exchange token": "LEO Token · 取引所トークン",
    "Dogecoin · Meme · the original": "Dogecoin · ミーム · 元祖",
    "Chainlink · Oracle · data": "Chainlink · オラクル · データ",
    "Stellar · L1 · payments": "Stellar · L1 · 決済",
    "Bitcoin Cash · L1 · Bitcoin fork": "Bitcoin Cash · L1 · ビットコインフォーク",
    "NEAR Protocol · L1 · AI-friendly chain": "NEAR Protocol · L1 · AI向けチェーン",
    "Litecoin · Payments · Bitcoin fork": "Litecoin · 決済 · ビットコインフォーク",
    "Bitway · New listing · high dilution": "Bitway · 新規上場 · 高い希薄化",
    "Canton · Institutional chain": "Canton · 機関向けチェーン",
    "Avalanche · L1 · subnets": "Avalanche · L1 · サブネット",
    "Sui · L1 · Move language": "Sui · L1 · Move言語",
    "Gram (prev. Toncoin) · L1 · Telegram ecosystem": "Gram（旧Toncoin） · L1 · Telegramエコシステム",
    "Hedera · L1 · enterprise hashgraph": "Hedera · L1 · 企業向けハッシュグラフ",
    "Cronos · L1 · Crypto.com chain": "Cronos · L1 · Crypto.comチェーン",
    "OKB · Exchange token · OKX": "OKB · 取引所トークン · OKX",
    "Bittensor · AI · decentralized training": "Bittensor · AI · 分散学習",
    "Quant · Infra · interoperability": "Quant · インフラ · 相互運用性",
    "Aave · DeFi · lending": "Aave · DeFi · 貸付",
}

import pprint as _pprint

REPLACE = [
    ('o.label = STR.lang === "en" ? o.catEn : o.catKo;',
     'o.label = (%s)[o.catEn] || o.catEn;' % _pprint.pformat(_LABELS, width=200, sort_dicts=False)),
]
