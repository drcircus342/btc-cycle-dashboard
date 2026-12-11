# -*- coding: utf-8 -*-
"""backtest.js — テキスト部品（日本語）。"""

LIT = {
    "vs cycle low": "サイクル最安値比",
    ": show on chart": ": チャートに表示",
    "My strategy": "自分の戦略",
    "Plain DCA & hold": "シンプルなDCAと保有",
    "Benchmark": "ベンチマーク",
    "Buys the full monthly contribution at that week's close and never sells.":
        "毎月の積立額をその週の終値で全額買い、売却しません。",
    "Saylor-style accumulation": "セイラー型の積み上げ",
    "No selling": "売却なし",
    "Buys only 70% of the monthly amount in normal weeks and keeps the rest in cash; raises buying to 150% at -30% from the all-time high and 200% at -50%. Never sells.":
        "通常の週は毎月の金額の70%だけ買い、残りを現金で保持します。過去最高値から-30%で150%、-50%で200%に買い増しします。売却はしません。",
    "Cowen-style risk bands": "コーウェン型のリスク帯",
    "200W MA · drawdown": "200週MA · ドローダウン",
    "Buys all cash at or below the 200-week MA or at -50% from the all-time high; sells 30% of the position each month at 2.5× the 200-week MA or above.":
        "200週移動平均以下、または過去最高値から-50%で現金をすべて買います。200週移動平均の2.5倍以上で毎月ポジションの30%を売ります。",
    "PlanB-style floor and ceiling": "PlanB型の床と天井",
    "200W MA · halving": "200週MA · 半減期",
    "Buys all cash below the 200-week MA; from one year after the halving, sells 25% of the position each month at 2.2× the 200-week MA or above.":
        "200週移動平均を下回ると現金をすべて買います。半減期から1年後以降、200週移動平均の2.2倍以上で毎月ポジションの25%を売ります。",
    "Brandt-style trend and stop": "ブラント型のトレンドとストップ",
    "50W MA breakout": "50週MAのブレイクアウト",
    "Enters with 60% of cash on a break above the 50-week MA; sells everything at -20% from the position high and waits for the next breakout.":
        "50週移動平均を上抜けたところで現金の60%で入ります。ポジションの高値から-20%で全売却し、次のブレイクアウトを待ちます。",
    "Hayes/Pal-style momentum": "ヘイズ/パル型のモメンタム",
    "Cycle momentum": "サイクル・モメンタム",
    "Buys all cash above the 50-week MA; below it, keeps only 30% of equity value invested and holds 70% in cash.":
        "50週移動平均を上回ると現金をすべて買います。下回る場合は資産価値の30%だけを投資し、70%を現金で持ちます。",
    "Custom": "独自ルール",
    "% or deeper from the ATH": "%以上、ATHから下",
    "× the 200-week MA": "倍の200週移動平均",
    "sell 20% each month after +": "+になってから毎月20%売却",
    "× the 200-week MA or above": "倍の200週移動平均以上",
    "Best return": "最高リターン",
    "Total return over the period": "期間のトータルリターン",
    "Compound annual growth rate": "年平均成長率（CAGR）",
    "Max drawdown of unit value (removes contribution timing)":
        "ユニット価値の最大ドローダウン（入金タイミングの影響を除く）",
    "Final cash weight": "最終の現金比率",
    "Buys / sells": "買い / 売り",
    "Period ": "期間 ",
    " months · Bitcoin ": " か月 · ビットコイン ",
    " · Strategy MDD is measured on unit value, so contribution timing is removed (unlike account-value drawdown). Fees and taxes assumed at 0.":
        " · 戦略のMDDはユニット価値で測るため、入金タイミングの影響は除かれます（口座評価額のドローダウンとは異なります）。手数料と税金は0と仮定。",
    " months · total invested ": " か月 · 投資総額 ",
    "Turn on at least one strategy to draw the chart.":
        "チャートを描くには、少なくとも1つの戦略をオンにしてください。",
    "Line chart of cumulative return by strategy": "戦略ごとの累積リターンの折れ線グラフ",
    "Close on the date": "その日の終値",
    "From ATH": "ATHから",
    "200-week MA": "200週移動平均",
    "vs 200-week MA": "200週移動平均比",
    "Weekly close of ": "週次終値 ",
    " · ATH = highest weekly close in the data, cycle low = lowest weekly close after that high":
        " · ATH = データ内で最も高い週次終値、サイクルの安値 = その高値の後で最も低い週次終値",
    "Real data ": "実データ ",
    "buy every month": "毎月買う",
    "buy at -": "買い：-",
    "% or deeper from the ATH": "%以上、ATHから下",
    "buy at or below ": "買い：",
    "no selling": "売却なし",
    "% total return": "%のトータルリターン",
    "sell 25% each month at ": "毎月25%売却：",
    "× the 200-week MA or above": "倍の200週移動平均以上",
    "sell everything at -": "すべて売却：-",
    "% from the position high": "%（ポジションの高値から）",
    " weeks": " 週",
    "Buys the whole monthly contribution every month.": "毎月の積立額を毎月全額買います。",
    "Buys all cash only at -": "現金の全額を買うのは-",
    "% or deeper from the all-time high.": "%以上、過去最高値から下がったときだけ。",
    "Buys all cash only at or below ": "現金の全額を買うのは",
    "× the 200-week MA.": "倍の200週移動平均以下のときだけ。",
    "Buys and holds without selling.": "買って保有し、売却しません。",
    "Sells 20% of the position each month once total return passes +":
        "トータルリターンが+を超えたら、毎月ポジションの20%を売却：+",
    "Sells 25% of the position each month at ": "毎月ポジションの25%を売却：",
    "Sells everything at -": "すべて売却：-",
    "% from the position high, then re-enters when the buy rule is met again.":
        "%（ポジションの高値から）で全売却し、買いルールを再び満たしたら入り直します。",
    r"Applied the backtest rules for \u2018": "「",
    r"\u2019. Change the buy or sell rule and the result recalculates immediately.":
        "」のバックテストルールを適用しました。買いまたは売りのルールを変えると、結果はすぐに再計算されます。",
    "This browser cannot run the simulator": "このブラウザではシミュレーターを実行できません",
    "Could not load the price data": "価格データを読み込めませんでした",
    "Could not load the historical price data (": "過去の価格データを読み込めませんでした（",
    "). Refresh the page or try again in a moment.": "）。ページを再読み込みするか、少ししてからお試しください。",
}

REPLACE = [
    (r'''els.customNote.textContent = "Applied the backtest rules for \u2018" + (state.custom.name || "My strategy") + "\u2019. Change the buy or sell rule and the result recalculates immediately.";''',
     '''els.customNote.textContent = "「" + (state.custom.name || "自分の戦略") + "」のバックテストルールを適用しました。買いまたは売りのルールを変えると、結果はすぐに再計算されます。";'''),
]
