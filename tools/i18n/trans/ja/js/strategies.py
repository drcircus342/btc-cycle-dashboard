# -*- coding: utf-8 -*-
"""strategies.js — テキスト部品（日本語）。"""

LIT = {
    " strategies": " 戦略",
    "Long-term growth": "長期成長",
    "Macro liquidity": "マクロ流動性",
    "On-chain cycle": "オンチェーン・サイクル",
    "Chart & risk": "チャートとリスク",
    "Long-term": "長期",
    "View details ▾": "詳細を見る ▾",
    "Collapse ▴": "閉じる ▴",
    "Expand all": "すべて開く",
    "Collapse all": "すべて閉じる",
    "Show the full strategy": "戦略の全文を表示",
    "Hide the full strategy": "戦略の全文を閉じる",
    "buy at -{v}% from ATH": "ATHから-{v}%で買う",
    "buy at {v}× 200W MA": "200週移動平均の{v}倍で買う",
    "sell 20% at +{v}%": "+{v}%で20%売る",
    "sell 25% at {v}× MA": "移動平均の{v}倍で25%売る",
    "The simulator is not ready yet. Please try again in a moment.":
        "シミュレーターの準備ができていません。少ししてからもう一度お試しください。",
    "My strategy": "自分の戦略",
    "Shared with you": "共有された戦略",
    "Added by you": "あなたが追加",
    "Shared": "共有",
    "Buy rule": "買いルール",
    "Sell & risk rule": "売りとリスクのルール",
    "Indicators": "指標",
    "Compare": "比較する",
    "Open in simulator": "シミュレーターで開く",
    "Save to my board": "ボードに保存",
    "Saved the shared strategy to your board.": "共有された戦略をボードに保存しました。",
    "Delete": "削除",
    "Strategy deleted.": "戦略を削除しました。",
    "All": "すべて",
    "\\u00A0strategies shown": "\\u00A0件の戦略を表示中",
    "You can compare up to ": "比較できるのは",
    "Sell & risk": "売りとリスク",
    "Strengths": "強み",
    "Weaknesses": "弱み",
    "Untitled": "タイトルなし",
    "Strategies are stacked vertically.": "戦略は縦に並びます。",
    "Swipe sideways to see all ": "横にスワイプすると",
    "Applied the \u2018": "「",
    "\u2019 rules in the backtester.": "」のルールをバックテスターに適用しました。",
    " strategies →": "件の戦略が見られます →",
    "The author left the buy rule blank.": "作成者は買いルールを空欄にしています。",
    "The author left the sell rule blank.": "作成者は売りルールを空欄にしています。",
    "Please enter a strategy name.": "戦略名を入力してください。",
    "Please enter a buy rule.": "買いルールを入力してください。",
    "Please enter a sell or stop rule.": "売りまたはストップのルールを入力してください。",
    "Could not read the shared link. Check that it was not cut off.":
        "共有リンクを読み取れませんでした。途中で切れていないか確認してください。",
    "Shared strategy shown at the top of the board. The same rules were applied in the backtester below.":
        "共有された戦略をボードの先頭に表示しています。同じルールを下のバックテスターに適用しました。",
    "Shared strategy shown at the top of the board.": "共有された戦略をボードの先頭に表示しています。",
    "You can save up to ": "保存できるのは",
    " strategies. Delete one and try again.": "件までです。1つ削除してもう一度お試しください。",
    "Added to the board. Press 'Copy share link' to create a link for this strategy.":
        "ボードに追加しました。「共有リンクをコピー」を押すと、この戦略のリンクを作成できます。",
    "Share link copied. Send the address below.": "共有リンクをコピーしました。下のアドレスを送ってください。",
    "Link created. Please copy the address below manually.":
        "リンクを作成しました。下のアドレスを手動でコピーしてください。",
    "Copied.": "コピーしました。",
    "Copy was blocked. Press and hold the address to copy it.":
        "コピーがブロックされました。アドレスを長押ししてコピーしてください。",
}

REPLACE = [
    (r'''msg("Applied the \u2018" + (name || "My strategy") + "\u2019 rules in the backtester.");''',
     '''msg("「" + (name || "自分の戦略") + "」のルールをバックテスターに適用しました。");'''),
]
