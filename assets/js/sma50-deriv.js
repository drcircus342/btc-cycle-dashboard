/* ==========================================================================
   sma50-deriv.js — 50주 이동평균선 미분 & 가격 돌파 직관적 수익률 검증
   · 50W SMA 1차 미분(기울기 %/주) 2주 연속 +/- 전환 → 매수/매도 신호
   · 가격 50W SMA 상향/하향 돌파 vs 50W 미분 vs 단순 보유 누적 자산 곡선(2015~현재)
   · 2차 미분(4주 평활 가속도 %p/주) → 하락 둔화 조기 포착
   ========================================================================== */
(function () {
  "use strict";

  var C = window.BCChart;
  var D = window.BtcData;
  if (!C) return;

  var lang = String(document.documentElement.lang || "ko").toLowerCase().slice(0, 2);
  var I18N = {
    ko: {
      buy: "매수 · 상승 추세",
      sell: "매도 · 현금 대기",
      early: "하락 둔화 · 조기 관찰",
      sma50: "50주선",
      d1: "1차 미분 (기울기)",
      d2: "2차 미분 (가속도)",
      price: "BTC 가격 (로그)",
      buyPin: "미분 매수",
      sellPin: "미분 매도",
      perWeek: "%/주",
      ppPerWeek: "%p/주",
      noteBuy: "50주선 기울기가 2주 연속 플러스(+)입니다. 대세 상승 추세가 유지되고 있습니다.",
      noteSell: "50주선 기울기가 마이너스(-)입니다. 2차 미분이 플러스로 꺾일 때까지 현금 대기가 유리한 구간입니다.",
      noteEarly: "1차 미분은 아직 마이너스(-)지만 2차 미분(가속도)이 플러스(+)로 꺾여 하락 둔화가 시작됐습니다.",
      verifyTitle: "120일선 돌파 vs 50주선 돌파 vs 50주선 미분 vs 하이브리드 — 실제로 얼마나 벌었을까?",
      verifySub: "2015년 1월에 $10,000을 넣었을 때 자산 변화 (수평 구간 = 매도 후 현금 대기로 하락 방어)",
      winLabel: "승률",
      sHybrid: "⚡ 120일선+50주선 가속도 하이브리드 (수익·방어 1등)",
      sHybridDesc: "종가가 120일선 위에서 120일선이 상승 전환하고 50주선 2차 미분(가속도)이 +면 매수. 120일선 이탈 또는 고점 대비 -25% 추적 손절로 빠르게 탈출합니다.",
      sCross1: "가격 50주선 돌파 (방어 2등)",
      sCross1Desc: "최대 낙폭 -68.6%로 기존 3종 중 방어력이 가장 좋고 매매 횟수도 적은(12회) 무난한 전략.",
      sCross120: "가격 120일선 돌파 (수익 2등)",
      sCross120Desc: "약 17주선 기준. 가장 빠르게 상승장을 타고 하락장을 피해 수익 2위지만, 잦은 매매(22회)와 손절 감수 필요",
      sDeriv2: "🎯 50주선 미분 추세 (승률 100%)",
      sDeriv2Desc: "50주선 기울기가 2주 연속 +면 매수, -면 매도. 진입은 2~3개월 늦지만 2015년 이후 승률 100%",
      sHold: "단순 보유 (HODL)",
      sHoldDesc: "사고팔지 않고 끝까지 보유. 하락장(-77%~-84%)을 그대로 맞는 대신 매매 실수가 없음",
      wins: "승",
      losses: "패",
      mddLabel: "최대 낙폭(MDD)",
      nowLabel: "현재",
      posCash: "현금 대기",
      posBtc: "BTC 보유",
      recentTitle: "최근 실제 신호 비교 (2020년 ~ 현재)",
      recentCross: "가격 50주선 돌파",
      recentDeriv: "50주선 미분",
      recentHybrid: "하이브리드 (120일선+50주선 가속도)",
      holdingNow: "보유 중"
    },
    en: {
      buy: "BUY · Uptrend",
      sell: "SELL · Cash Wait",
      early: "Slowing Drop · Watch",
      sma50: "50W SMA",
      d1: "1st Deriv (Slope)",
      d2: "2nd Deriv (Accel)",
      price: "BTC Price (Log)",
      buyPin: "Slope Buy",
      sellPin: "Slope Sell",
      perWeek: "%/wk",
      ppPerWeek: "pp/wk",
      noteBuy: "The 50W SMA slope has stayed positive for 2+ weeks, confirming a macro uptrend.",
      noteSell: "The 50W SMA slope is negative. Historically safer to hold cash until the 2nd derivative turns positive.",
      noteEarly: "Slope is still negative, but 2nd derivative (acceleration) turned positive — bearish momentum is slowing.",
      verifyTitle: "120D Cross vs 50W Cross vs 50W Derivative vs Hybrid — Growth of $10,000",
      verifySub: "Equity curve since Jan 2015 (flat lines = sitting safely in cash during bear markets)",
      winLabel: "Win rate",
      sHybrid: "⚡ 120D + 50W Accel Hybrid (No.1 return & defense)",
      sHybridDesc: "Buys when the close is above the 120D SMA, that SMA is rising, and the 50W SMA 2nd derivative (acceleration) is positive. Exits on a close below the 120D SMA or a -25% trailing stop from the peak — fast in and out.",
      sCross1: "Price 50W Cross (No.2 defense)",
      sCross1Desc: "Buy above 50W SMA, sell below. Solid defense (-68.6%) with fewer trades, moderate whipsaws.",
      sCross120: "Price 120D Cross (No.2 return)",
      sCross120Desc: "~17W SMA. Very fast entry and high return (No.2), but requires frequent trading with 50% whipsaw rate.",
      sDeriv2: "50W SMA Derivative",
      sDeriv2Desc: "Buy/sell on 2-week 50W slope flip. Enters 2–3 months later, 100% win rate since 2015.",
      sHold: "Buy & Hold",
      sHoldDesc: "Hold through every cycle. No timing errors, but suffers full -77% to -84% drawdowns.",
      wins: "W",
      losses: "L",
      mddLabel: "Max Drawdown",
      nowLabel: "Now",
      posCash: "Cash",
      posBtc: "BTC",
      recentTitle: "Recent Trades (2020 – Present)",
      recentCross: "Price 50W Cross",
      recentDeriv: "50W Derivative",
      recentHybrid: "Hybrid (120D + 50W Accel)",
      holdingNow: "Open"
    },
    de: {
      buy: "KAUFEN · Aufwärtstrend",
      sell: "VERKAUFEN · Cash",
      early: "Verlangsamung · Fokus",
      sma50: "50W-SMA",
      d1: "1. Ableitung (Steigung)",
      d2: "2. Ableitung (Beschl.)",
      price: "BTC-Preis (Log)",
      buyPin: "Steig. Kauf",
      sellPin: "Steig. Verkauf",
      perWeek: "%/W",
      ppPerWeek: "Pp/W",
      noteBuy: "Die 50W-SMA-Steigung ist seit 2+ Wochen positiv — Makro-Aufwärtstrend bestätigt.",
      noteSell: "Die 50W-SMA-Steigung ist negativ. Historisch sicherer, Bargeld zu halten, bis die 2. Ableitung dreht.",
      noteEarly: "Steigung noch negativ, aber die 2. Ableitung dreht ins Plus — der Abwärtsdruck lässt nach.",
      verifyTitle: "120T-Ausbruch vs 50W-Ausbruch vs 50W-Ableitung vs Hybrid ($10.000)",
      verifySub: "Kapitalkurve seit Jan 2015 (flache Linien = sicher in Cash während Bärenmärkten)",
      winLabel: "Trefferquote",
      sHybrid: "⚡ 120T + 50W-Beschl. Hybrid (Rendite & Schutz Nr. 1)",
      sHybridDesc: "Kauft, wenn der Wochenschluss über dem 120T-SMA liegt, dieser SMA steigt und die 2. Ableitung des 50W-SMA (Beschleunigung) positiv ist. Verkauf bei Schluss unter dem 120T-SMA oder -25 % Trailing-Stop vom Hoch — schneller Ein- und Ausstieg.",
      sCross1: "Kurs 50W-Ausbruch (Schutz Nr. 2)",
      sCross1Desc: "Kauf über 50W-SMA, Verkauf darunter. Solider Schutz (-68,6 %), moderate Fehlsignale.",
      sCross120: "Kurs 120T-Ausbruch (Rendite Nr. 2)",
      sCross120Desc: "~17W-SMA. Sehr schneller Einstieg & hohe Rendite (Nr. 2), aber häufige Trades.",
      sDeriv2: "50W-SMA Ableitung",
      sDeriv2Desc: "Kauf/Verkauf bei 2W-Steigungswechsel. Späterer Einstieg, 100 % Trefferquote seit 2015.",
      sHold: "Buy & Hold",
      sHoldDesc: "Durchhalten ohne Verkauf. Kein Timing-Fehler, aber volle -77% bis -84% Rückgänge.",
      wins: "S",
      losses: "N",
      mddLabel: "Max. Rückgang",
      nowLabel: "Status",
      posCash: "Cash",
      posBtc: "BTC",
      recentTitle: "Letzte Signale (2020 – Heute)",
      recentCross: "Kurs 50W-Ausbruch",
      recentDeriv: "50W-Ableitung",
      recentHybrid: "Hybrid (120T + 50W-Beschl.)",
      holdingNow: "Offen"
    },
    ja: {
      buy: "買い · 上昇トレンド",
      sell: "売り · 現金待機",
      early: "下落鈍化 · 注目",
      sma50: "50週線",
      d1: "1次微分 (傾き)",
      d2: "2次微分 (加速度)",
      price: "BTC価格 (対数)",
      buyPin: "微分買い",
      sellPin: "微分売り",
      perWeek: "%/週",
      ppPerWeek: "pt/週",
      noteBuy: "50週線の傾きが2週連続プラスです。大局的な上昇トレンドが維持されています。",
      noteSell: "50週線の傾きがマイナスです。2次微分がプラスに転じるまで現金待機が有利な局面です。",
      noteEarly: "傾きはまだマイナスですが、2次微分（加速度）がプラスに転じ、下落の勢いが鈍化しています。",
      verifyTitle: "120日線 vs 50週線ブレイク vs 50週線微分 vs ハイブリッド — $10,000の資産推移",
      verifySub: "2015年1月からの推移（水平線＝現金待機で暴落を回避した期間）",
      winLabel: "勝率",
      sHybrid: "⚡ 120日線＋50週線アクセル・ハイブリッド（収益・防御1位）",
      sHybridDesc: "終値が120日線(約17週線)の上にあり、120日線が上昇に転じ、50週線の2次微分（加速度）がプラスのときに購入。120日線を下回るか、購入後の高値から-25%の追跡ストップで売却する高速な売買です。",
      sCross1: "価格 50週線ブレイク（防御2位）",
      sCross1Desc: "50週線上抜けで買い・下抜けで売り。最大下落 -68.6% で堅実なバランス型。",
      sCross120: "価格 120日線ブレイク（収益2位）",
      sCross120Desc: "約17週線基準。初動を最も早く捉え収益2位だが、売買回数とダマシも多い。",
      sDeriv2: "50週線 1次微分",
      sDeriv2Desc: "傾き2週連続反転で売買。反応は2〜3ヶ月遅いが2015年以降勝率100%。",
      sHold: "単純保有 (HODL)",
      sHoldDesc: "売買せず保有。-77%〜-84%の暴落をそのまま受ける。",
      wins: "勝",
      losses: "敗",
      mddLabel: "最大下落",
      nowLabel: "現在",
      posCash: "現金待機",
      posBtc: "BTC保有",
      recentTitle: "直近のシグナル比較 (2020年〜現在)",
      recentCross: "50週線ブレイク",
      recentDeriv: "50週線微分",
      recentHybrid: "ハイブリッド（120日線＋50週線加速）",
      holdingNow: "保有中"
    },
    es: {
      buy: "COMPRAR · Alcista",
      sell: "VENDER · Efectivo",
      early: "Frenando caída · Ojo",
      sma50: "SMA 50S",
      d1: "1.ª deriv. (Pendiente)",
      d2: "2.ª deriv. (Acel.)",
      price: "Precio BTC (Log)",
      buyPin: "Compra deriv.",
      sellPin: "Venta deriv.",
      perWeek: "%/sem",
      ppPerWeek: "pp/sem",
      noteBuy: "La pendiente de la SMA de 50 semanas lleva 2+ semanas en positivo, confirmando tendencia alcista.",
      noteSell: "La pendiente es negativa. Históricamente conviene esperar en efectivo hasta que gire la 2.ª derivada.",
      noteEarly: "La pendiente sigue negativa, pero la 2.ª derivada pasó a positivo: la caída pierde fuerza.",
      verifyTitle: "Cruce 120D vs Cruce 50S vs Derivada 50S vs Híbrido ($10,000)",
      verifySub: "Desde ene 2015 (líneas planas = en efectivo evitando mercados bajistas)",
      winLabel: "Tasa de acierto",
      sHybrid: "⚡ Híbrido 120D + Aceleración 50S (nº 1 en retorno y defensa)",
      sHybridDesc: "Compra cuando el cierre está sobre la SMA de 120D (~17S), esa SMA sube y la 2.ª derivada (aceleración) de la SMA de 50S es positiva. Vende si el cierre cae bajo la SMA de 120D o con un stop dinámico del -25% desde el máximo: entra y sale rápido.",
      sCross1: "Cruce Precio SMA 50S (nº 2 defensa)",
      sCross1Desc: "Compra sobre la SMA 50S, venta debajo. Buena defensa (-68,6%) y menos operaciones.",
      sCross120: "Cruce Precio 120D (nº 2 retorno)",
      sCross120Desc: "~SMA 17S. Entrada muy rápida y retorno alto (nº 2), pero con más operaciones falsas.",
      sDeriv2: "Derivada SMA 50S",
      sDeriv2Desc: "Compra/venta por giro de pendiente (2 sem). Entra más tarde pero 100% acierto desde 2015.",
      sHold: "Buy & Hold",
      sHoldDesc: "Mantener siempre. Sin errores de timing, pero sufre caídas del -77% al -84%.",
      wins: "G",
      losses: "P",
      mddLabel: "Caída máx.",
      nowLabel: "Estado",
      posCash: "Efectivo",
      posBtc: "BTC",
      recentTitle: "Señales recientes (2020 – Actualidad)",
      recentCross: "Cruce SMA 50S",
      recentDeriv: "Derivada 50S",
      recentHybrid: "Híbrido (120D + Acel. 50S)",
      holdingNow: "Abierto"
    },
    zh: {
      buy: "买入 · 上升趋势",
      sell: "卖出 · 现金观望",
      early: "跌势放缓 · 观察",
      sma50: "50周线",
      d1: "一阶导数 (斜率)",
      d2: "二阶导数 (加速度)",
      price: "BTC 价格 (对数)",
      buyPin: "导数买入",
      sellPin: "导数卖出",
      perWeek: "%/周",
      ppPerWeek: "%p/周",
      noteBuy: "50周线斜率已连续2周为正，宏观上升趋势得到确认。",
      noteSell: "50周线斜率为负。在二阶导数转正之前，历史上现金观望更有利。",
      noteEarly: "斜率仍为负，但二阶导数（加速度）已转正——下跌动能正在减弱。",
      verifyTitle: "120日线突破 vs 50周线突破 vs 50周线导数 vs 混合策略 — 1万美元的资产变化",
      verifySub: "2015年1月以来的资产曲线（水平线 = 卖出后持有现金、回避下跌）",
      winLabel: "胜率",
      sHybrid: "⚡ 120日线 + 50周线加速度混合 (收益、防御第1)",
      sHybridDesc: "收盘价在120日线之上、120日线转为上升且50周线二阶导数（加速度）为正时买入；收盘跌破120日线或自高点回撤-25%移动止损时卖出。",
      sCross1: "价格突破50周线 (防御第2)",
      sCross1Desc: "站上50周线买入、跌破卖出。最大回撤-68.6%，交易次数少，是稳妥的基准策略。",
      sCross120: "价格突破120日线 (收益第2)",
      sCross120Desc: "约17周线基准。最快捕捉起涨、收益第2，但交易频繁、假信号较多。",
      sDeriv2: "50周线导数趋势",
      sDeriv2Desc: "50周线斜率连续2周转正买入、转负卖出。入场晚2~3个月，但2015年以来胜率100%。",
      sHold: "单纯持有 (HODL)",
      sHoldDesc: "买入后一直持有。没有择时失误，但要承受-77%~-84%的回撤。",
      wins: "胜",
      losses: "败",
      mddLabel: "最大回撤",
      nowLabel: "当前",
      posCash: "现金观望",
      posBtc: "持有BTC",
      recentTitle: "最近实际信号比较 (2020年 ~ 当前)",
      recentCross: "价格突破50周线",
      recentDeriv: "50周线导数",
      recentHybrid: "混合策略 (120日线+50周线加速度)",
      holdingNow: "持有中"
    }
  };
  var T = I18N[lang] || I18N.ko;

  var DATA = null;
  var LIVE_USD = null;

  function $(id) { return document.getElementById(id); }

  function runBacktest(dates, prices, maArr, d1, startIdx, mode, d2) {
    var state = mode === "hold" ? "BTC" : "CASH";
    var cash = mode === "hold" ? 0 : 10000;
    var btc = mode === "hold" ? 10000 / prices[startIdx] : 0;
    var trades = [], entryP = prices[startIdx], entryD = dates[startIdx];
    var curve = [], peak = 10000, mdd = 0, peakP = 0;

    for (var i = startIdx; i < prices.length; i++) {
      if (mode === "cross") {
        if (maArr[i] && maArr[i - 1]) {
          if (state === "CASH" && prices[i] > maArr[i] && prices[i - 1] <= maArr[i - 1]) {
            btc = cash / prices[i]; cash = 0; state = "BTC"; entryP = prices[i]; entryD = dates[i];
          } else if (state === "BTC" && prices[i] < maArr[i] && prices[i - 1] >= maArr[i - 1]) {
            cash = btc * prices[i];
            trades.push({ ed: entryD, ep: entryP, xd: dates[i], xp: prices[i], ret: (prices[i] / entryP - 1) * 100 });
            btc = 0; state = "CASH";
          }
        }
      } else if (mode === "deriv2") {
        if (state === "CASH" && d1[i] > 0 && d1[i - 1] > 0 && d1[i - 2] <= 0) {
          btc = cash / prices[i]; cash = 0; state = "BTC"; entryP = prices[i]; entryD = dates[i];
        } else if (state === "BTC" && d1[i] < 0 && d1[i - 1] < 0 && d1[i - 2] >= 0) {
          cash = btc * prices[i];
          trades.push({ ed: entryD, ep: entryP, xd: dates[i], xp: prices[i], ret: (prices[i] / entryP - 1) * 100 });
          btc = 0; state = "CASH";
        }
      } else if (mode === "hybrid") {
        /* Hybrid: buy when close > 120D(17W) SMA and SMA is rising and 50W 2nd derivative > 0.
           Sell when close crosses below the 120D SMA or falls 25% from the peak close since entry. */
        if (state === "CASH") {
          if (i > 0 && maArr[i] && maArr[i - 1] && prices[i] > maArr[i] && maArr[i] > maArr[i - 1] && d2[i] > 0) {
            btc = cash / prices[i]; cash = 0; state = "BTC"; entryP = prices[i]; entryD = dates[i]; peakP = prices[i];
          }
        } else {
          if (prices[i] > peakP) peakP = prices[i];
          var crossDn = maArr[i] && maArr[i - 1] && prices[i] < maArr[i] && prices[i - 1] >= maArr[i - 1];
          if (crossDn || (prices[i] / peakP - 1) <= -0.25) {
            cash = btc * prices[i];
            trades.push({ ed: entryD, ep: entryP, xd: dates[i], xp: prices[i], ret: (prices[i] / entryP - 1) * 100 });
            btc = 0; state = "CASH"; peakP = 0;
          }
        }
      }
      var eq = cash + btc * prices[i];
      if (eq > peak) peak = eq;
      var dd = (eq / peak - 1) * 100;
      if (dd < mdd) mdd = dd;
      curve.push(eq);
    }
    var finalVal = curve[curve.length - 1];
    if (state === "BTC" && mode !== "hold") {
      trades.push({ ed: entryD, ep: entryP, xd: null, xp: prices[prices.length - 1], ret: (prices[prices.length - 1] / entryP - 1) * 100 });
    }
    var wins = trades.filter(function (t) { return t.ret > 0; }).length;
    return {
      finalVal: finalVal,
      mult: finalVal / 10000,
      mdd: mdd,
      wins: wins,
      losses: trades.length - wins,
      total: trades.length,
      state: state,
      curve: curve,
      trades: trades
    };
  }

  function compute(livePrice) {
    if (!DATA || !DATA.series) return null;
    var dates = DATA.series.d.slice();
    var prices = DATA.series.p.slice();
    if (livePrice && livePrice > 0) prices[prices.length - 1] = livePrice;
    var n = prices.length;
    var sma17 = new Array(n), sma50 = new Array(n), d1 = new Array(n), d1s = new Array(n), d2 = new Array(n);
    var i;
    for (i = 16; i < n; i++) {
      var s17 = 0;
      for (var k17 = i - 16; k17 <= i; k17++) s17 += prices[k17];
      sma17[i] = s17 / 17;
    }
    for (i = 49; i < n; i++) {
      var sum = 0;
      for (var j = i - 49; j <= i; j++) sum += prices[j];
      sma50[i] = sum / 50;
    }
    for (i = 50; i < n; i++) d1[i] = (sma50[i] / sma50[i - 1] - 1) * 100;
    for (i = 53; i < n; i++) d1s[i] = (d1[i] + d1[i - 1] + d1[i - 2] + d1[i - 3]) / 4;
    for (i = 54; i < n; i++) d2[i] = d1s[i] - d1s[i - 1];

    var state = "CASH", signals = [];
    for (i = 52; i < n; i++) {
      if (state === "CASH" && d1[i] > 0 && d1[i - 1] > 0 && d1[i - 2] <= 0) {
        state = "BTC";
        signals.push({ idx: i, type: "buy", date: dates[i], price: prices[i] });
      } else if (state === "BTC" && d1[i] < 0 && d1[i - 1] < 0 && d1[i - 2] >= 0) {
        state = "CASH";
        signals.push({ idx: i, type: "sell", date: dates[i], price: prices[i] });
      }
    }

    var btStart = 0;
    for (i = 0; i < n; i++) { if (dates[i] >= "2015-01-01") { btStart = i; break; } }
    var cross120 = runBacktest(dates, prices, sma17, d1, btStart, "cross");
    var cross1 = runBacktest(dates, prices, sma50, d1, btStart, "cross");
    var deriv2 = runBacktest(dates, prices, sma50, d1, btStart, "deriv2");
    var hybrid = runBacktest(dates, prices, sma17, d1, btStart, "hybrid", d2);
    var hold = runBacktest(dates, prices, sma50, d1, btStart, "hold");

    return {
      dates: dates, prices: prices, sma50: sma50, d1: d1, d2: d2,
      state: state, signals: signals, btStart: btStart,
      lastPrice: prices[n - 1], lastSma: sma50[n - 1], lastD1: d1[n - 1], lastD2: d2[n - 1],
      bt: { cross120: cross120, cross1: cross1, deriv2: deriv2, hybrid: hybrid, hold: hold }
    };
  }

  function updateKPIs(res) {
    if (!res) return;
    var badge = $("sma50SignalBadge");
    var note = $("sma50SignalNote");
    var isBuy = res.state === "BTC";
    var isEarly = !isBuy && res.lastD2 > 0;
    if (badge) {
      badge.textContent = isBuy ? T.buy : (isEarly ? T.early : T.sell);
      badge.className = "badge " + (isBuy ? "is-green" : (isEarly ? "is-yellow" : "is-red"));
    }
    if (note) {
      note.textContent = isBuy ? T.noteBuy : (isEarly ? T.noteEarly : T.noteSell);
    }
    var elSma = $("sma50CurVal"), elD1 = $("sma50CurD1"), elD2 = $("sma50CurD2");
    if (elSma) elSma.textContent = "$" + Math.round(res.lastSma).toLocaleString("en-US");
    if (elD1) {
      elD1.textContent = (res.lastD1 >= 0 ? "+" : "") + res.lastD1.toFixed(2) + T.perWeek;
      elD1.className = "v " + (res.lastD1 >= 0 ? "up" : "down");
    }
    if (elD2) {
      elD2.textContent = (res.lastD2 >= 0 ? "+" : "") + res.lastD2.toFixed(2) + T.ppPerWeek;
      elD2.className = "v " + (res.lastD2 >= 0 ? "up" : "down");
    }
  }

  function fmtVal(v) {
    if (v >= 1e6) return "$" + (v / 1e6).toFixed(2) + "M";
    if (v >= 1e3) return "$" + Math.round(v / 1e3).toLocaleString("en-US") + "K";
    return "$" + Math.round(v).toLocaleString("en-US");
  }

  function renderVerifyChart(res, W) {
    var dates = res.dates.slice(res.btStart);
    var c120 = res.bt.cross120.curve, c1 = res.bt.cross1.curve, d2 = res.bt.deriv2.curve, h = res.bt.hold.curve, hyb = res.bt.hybrid.curve;
    var n = dates.length;
    var compact = W < 540;
    var H = compact ? 220 : 270;
    var pad = { l: compact ? 48 : 60, r: 16, t: 16, b: 26 };

    var maxEq = 10000;
    for (var i = 0; i < n; i++) {
      if (c120[i] > maxEq) maxEq = c120[i];
      if (c1[i] > maxEq) maxEq = c1[i];
      if (d2[i] > maxEq) maxEq = d2[i];
      if (h[i] > maxEq) maxEq = h[i];
      if (hyb[i] > maxEq) maxEq = hyb[i];
    }
    var minLog = Math.log10(5000), maxLog = Math.log10(maxEq * 1.4);
    function X(idx) { return pad.l + (idx / (n - 1)) * (W - pad.l - pad.r); }
    function Y(v) {
      var lv = Math.log10(Math.max(5000, v));
      return pad.t + (1 - (lv - minLog) / (maxLog - minLog)) * (H - pad.t - pad.b);
    }

    var svg = ['<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Equity curve comparison">'];
    [10000, 100000, 1000000, 5000000].forEach(function (tv) {
      if (tv > maxEq * 1.3) return;
      var y = Y(tv);
      var lbl = tv >= 1e6 ? "$" + (tv / 1e6) + "M" : "$" + (tv / 1e3) + "K";
      svg.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) + '" stroke="#1e293b" stroke-width="1"/>');
      svg.push('<text x="' + (pad.l - 7) + '" y="' + (y + 3.5).toFixed(1) + '" font-size="10.5" fill="#94a3b8" text-anchor="end">' + lbl + '</text>');
    });

    var lastYr = "";
    for (i = 0; i < n; i++) {
      var yr = dates[i].slice(0, 4);
      if (yr !== lastYr) {
        lastYr = yr;
        var xy = X(i);
        svg.push('<line x1="' + xy.toFixed(1) + '" y1="' + pad.t + '" x2="' + xy.toFixed(1) + '" y2="' + (H - pad.b) + '" stroke="#172030" stroke-width="1"/>');
        if (!compact || Number(yr) % 2 === 0) {
          svg.push('<text x="' + xy.toFixed(1) + '" y="' + (H - 8) + '" font-size="10.5" fill="#94a3b8" text-anchor="middle">' + yr + '</text>');
        }
      }
    }

    function poly(arr, col, width, dash) {
      var p = "";
      for (var k = 0; k < arr.length; k++) {
        p += (k === 0 ? "M" : " L") + X(k).toFixed(1) + " " + Y(arr[k]).toFixed(1);
      }
      svg.push('<path d="' + p + '" fill="none" stroke="' + col + '" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : '') + '/>');
    }
    poly(h, "#64748b", "1.4", "4 3");
    poly(d2, "#22c55e", "2.1");
    poly(c1, "#38bdf8", "2.1");
    poly(c120, "#f59e0b", "2.2");
    poly(hyb, "#a78bfa", "2.5");

    svg.push('</svg>');
    return svg.join("");
  }

  function renderVerify(res, W) {
    var sec = $("sma50-deriv");
    if (!sec) return;
    var wrap = sec.querySelector(".wrap");
    if (!wrap) return;

    var box = $("sma50VerifyBox");
    if (!box) {
      box = document.createElement("div");
      box.id = "sma50VerifyBox";
      box.className = "card";
      box.style.marginTop = "18px";
      wrap.appendChild(box);
    }

    var c120 = res.bt.cross120, c1 = res.bt.cross1, d2 = res.bt.deriv2, h = res.bt.hold, hyb = res.bt.hybrid;
    var cards = [
      { title: T.sHybrid, col: "#a78bfa", desc: T.sHybridDesc, d: hyb, rec: hyb.wins + T.wins + " " + hyb.losses + T.losses },
      { title: T.sCross120, col: "#f59e0b", desc: T.sCross120Desc, d: c120, rec: c120.wins + T.wins + " " + c120.losses + T.losses },
      { title: T.sCross1, col: "#38bdf8", desc: T.sCross1Desc, d: c1, rec: c1.wins + T.wins + " " + c1.losses + T.losses },
      { title: T.sDeriv2, col: "#22c55e", desc: T.sDeriv2Desc, d: d2, rec: d2.wins + T.wins + " " + d2.losses + T.losses },
      { title: T.sHold, col: "#94a3b8", desc: T.sHoldDesc, d: h, rec: "—" }
    ];

    var cardsHtml = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:14px;">';
    cards.forEach(function (c) {
      var st = c.d.state === "BTC" ? T.posBtc : T.posCash;
      var wr = c.d.total > 0 ? Math.round(c.d.wins / c.d.total * 100) + "%" : "—";
      cardsHtml += '<div style="padding:14px;border-radius:10px;background:#0b1220;border:1px solid ' + (c.col === "#a78bfa" ? "#a78bfa" : "#1e293b") + ';">' +
        '<div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px;">' +
        '<span style="font-weight:700;color:' + c.col + ';font-size:0.92rem;line-height:1.3;">' + C.esc(c.title) + '</span>' +
        '<span style="flex:none;font-size:0.78rem;padding:2px 8px;border-radius:99px;background:#162032;color:#cbd5e1;">' + C.esc(st) + '</span>' +
        '</div>' +
        '<div style="font-size:1.35rem;font-weight:800;font-family:monospace;color:#f8fafc;">' + fmtVal(c.d.finalVal) + ' <span style="font-size:0.9rem;color:#22c55e;">(×' + Math.round(c.d.mult) + ')</span></div>' +
        '<div style="font-size:0.82rem;color:#94a3b8;margin:6px 0;">' + C.esc(T.mddLabel) + ': <strong style="color:#f87171;">' + c.d.mdd.toFixed(1) + '%</strong>' +
        (c.d.total > 0 ? ' · ' + C.esc(T.winLabel) + ' <strong style="color:#e2e8f0;">' + wr + '</strong> (' + C.esc(c.rec) + ')' : '') + '</div>' +
        '<p class="small muted mb-0" style="line-height:1.45;">' + C.esc(c.desc) + '</p>' +
        '</div>';
    });
    cardsHtml += '</div>';

    function tradeChips(trades) {
      return trades.slice(-4).map(function (tr) {
        var col = tr.ret >= 0 ? "#22c55e" : "#ef4444";
        var ed = tr.ed.slice(2, 7).replace("-", ".");
        var xd = tr.xd ? tr.xd.slice(2, 7).replace("-", ".") : T.holdingNow;
        return '<span style="display:inline-block;padding:4px 8px;margin:3px 4px 3px 0;border-radius:6px;background:#0f172a;border:1px solid #1e293b;font-size:0.8rem;">' +
          ed + '→' + xd + ' <strong style="color:' + col + ';">' + (tr.ret >= 0 ? "+" : "") + Math.round(tr.ret) + '%</strong></span>';
      }).join("");
    }

    var recentHtml = '<div style="margin-top:16px;padding-top:14px;border-top:1px solid #1e293b;">' +
      '<div style="font-size:0.88rem;font-weight:700;margin-bottom:8px;">' + C.esc(T.recentTitle) + '</div>' +
      '<div style="margin-bottom:6px;"><span style="font-size:0.82rem;color:#a78bfa;font-weight:600;margin-right:6px;">' + C.esc(T.recentHybrid) + ':</span>' + tradeChips(hyb.trades) + '</div>' +
      '<div style="margin-bottom:6px;"><span style="font-size:0.82rem;color:#f59e0b;font-weight:600;margin-right:6px;">' + C.esc(T.sCross120) + ':</span>' + tradeChips(c120.trades) + '</div>' +
      '<div style="margin-bottom:6px;"><span style="font-size:0.82rem;color:#38bdf8;font-weight:600;margin-right:6px;">' + C.esc(T.recentCross) + ':</span>' + tradeChips(c1.trades) + '</div>' +
      '<div><span style="font-size:0.82rem;color:#22c55e;font-weight:600;margin-right:6px;">' + C.esc(T.recentDeriv) + ':</span>' + tradeChips(d2.trades) + '</div>' +
      '</div>';

    box.innerHTML =
      '<h3 style="margin:0 0 4px;">' + C.esc(T.verifyTitle) + '</h3>' +
      '<p class="small muted" style="margin:0 0 10px;">' + C.esc(T.verifySub) + '</p>' +
      '<div class="chart-box">' + renderVerifyChart(res, W) + '</div>' +
      '<div class="cyc-legend" style="margin-top:6px;">' +
      '<span class="lg"><i style="background:#a78bfa"></i>' + C.esc(T.sHybrid) + '</span>' +
      '<span class="lg"><i style="background:#f59e0b"></i>' + C.esc(T.sCross120) + '</span>' +
      '<span class="lg"><i style="background:#38bdf8"></i>' + C.esc(T.sCross1) + '</span>' +
      '<span class="lg"><i style="background:#22c55e"></i>' + C.esc(T.sDeriv2) + '</span>' +
      '<span class="lg"><i style="background:#64748b"></i>' + C.esc(T.sHold) + '</span>' +
      '</div>' +
      cardsHtml + recentHtml;
  }

  function renderChart(host, W) {
    var res = compute(LIVE_USD);
    if (!res) return;
    updateKPIs(res);
    renderVerify(res, W);

    var startIdx = 0;
    for (var k = 0; k < res.dates.length; k++) {
      if (res.dates[k] >= "2014-01-01") { startIdx = k; break; }
    }

    var n = res.dates.length - startIdx;
    var compact = W < 540;
    var H = compact ? 340 : 410;
    var pad = { l: compact ? 44 : 58, r: 16, t: 18, b: 28 };
    var topH = Math.round((H - pad.t - pad.b) * 0.56);
    var gap = 20;
    var botTop = pad.t + topH + gap;
    var botH = H - pad.b - botTop;

    function X(i) { return pad.l + ((i - startIdx) / (n - 1)) * (W - pad.l - pad.r); }

    var minLog = Math.log10(150), maxLog = Math.log10(180000);
    function Yp(p) {
      var lp = Math.log10(Math.max(100, p));
      var ratio = (lp - minLog) / (maxLog - minLog);
      return pad.t + (1 - Math.max(0, Math.min(1, ratio))) * topH;
    }

    var d1Min = -4.5, d1Max = 8.5;
    function Yd(v) {
      var ratio = (Math.max(d1Min, Math.min(d1Max, v)) - d1Min) / (d1Max - d1Min);
      return botTop + (1 - ratio) * botH;
    }

    var svg = [];
    svg.push('<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="BTC 50W SMA & 1st Derivative">');

    [1000, 10000, 100000].forEach(function (pv) {
      var y = Yp(pv);
      svg.push('<line x1="' + pad.l + '" y1="' + y.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y.toFixed(1) + '" stroke="#1e293b" stroke-width="1"/>');
      svg.push('<text x="' + (pad.l - 7) + '" y="' + (y + 3.5).toFixed(1) + '" font-size="10.5" fill="#94a3b8" text-anchor="end">$' + (pv >= 1000 ? (pv / 1000) + 'K' : pv) + '</text>');
    });

    var lastY = "";
    for (var i = startIdx; i < res.dates.length; i++) {
      var yr = res.dates[i].slice(0, 4);
      if (yr !== lastY) {
        lastY = yr;
        var xy = X(i);
        svg.push('<line x1="' + xy.toFixed(1) + '" y1="' + pad.t + '" x2="' + xy.toFixed(1) + '" y2="' + (H - pad.b) + '" stroke="#172030" stroke-width="1"/>');
        if (!compact || Number(yr) % 2 === 0) {
          svg.push('<text x="' + xy.toFixed(1) + '" y="' + (H - 8) + '" font-size="10.5" fill="#94a3b8" text-anchor="middle">' + yr + '</text>');
        }
      }
    }

    var pathP = "", pathS = "";
    for (i = startIdx; i < res.dates.length; i++) {
      var px = X(i).toFixed(1);
      pathP += (i === startIdx ? "M" : " L") + px + " " + Yp(res.prices[i]).toFixed(1);
      if (res.sma50[i]) {
        pathS += (pathS === "" ? "M" : " L") + px + " " + Yp(res.sma50[i]).toFixed(1);
      }
    }
    svg.push('<path d="' + pathP + '" fill="none" stroke="#f7931a" stroke-width="1.5" opacity="0.85"/>');
    svg.push('<path d="' + pathS + '" fill="none" stroke="#38bdf8" stroke-width="2.0"/>');

    res.signals.forEach(function (sig) {
      if (sig.idx < startIdx) return;
      var sx = X(sig.idx).toFixed(1);
      var sy = Yp(sig.price).toFixed(1);
      var col = sig.type === "buy" ? "#22c55e" : "#ef4444";
      svg.push('<line x1="' + sx + '" y1="' + pad.t + '" x2="' + sx + '" y2="' + (H - pad.b) + '" stroke="' + col + '" stroke-width="1" stroke-dasharray="2 3" opacity="0.55"/>');
      svg.push('<circle cx="' + sx + '" cy="' + sy + '" r="4" fill="' + col + '" stroke="#0f172a" stroke-width="1.2"/>');
    });

    var y0 = Yd(0);
    svg.push('<line x1="' + pad.l + '" y1="' + y0.toFixed(1) + '" x2="' + (W - pad.r) + '" y2="' + y0.toFixed(1) + '" stroke="#64748b" stroke-width="1"/>');
    svg.push('<text x="' + (pad.l - 7) + '" y="' + (y0 + 3.5).toFixed(1) + '" font-size="10.5" fill="#94a3b8" text-anchor="end">0%</text>');

    var pathD1 = "";
    for (i = startIdx; i < res.dates.length; i++) {
      var val = res.d1[i] || 0;
      var dx = X(i).toFixed(1), dy = Yd(val).toFixed(1);
      pathD1 += (i === startIdx ? "M" : " L") + dx + " " + dy;
    }
    svg.push('<path d="' + pathD1 + '" fill="none" stroke="#cbd5e1" stroke-width="1.3"/>');

    for (i = startIdx + 1; i < res.dates.length; i++) {
      var v0 = res.d1[i - 1] || 0, v1 = res.d1[i] || 0;
      var col = v1 >= 0 ? "rgba(34,197,94,0.32)" : "rgba(239,68,68,0.32)";
      var x0 = X(i - 1).toFixed(1), x1 = X(i).toFixed(1);
      svg.push('<polygon points="' + x0 + ',' + y0.toFixed(1) + ' ' + x0 + ',' + Yd(v0).toFixed(1) + ' ' + x1 + ',' + Yd(v1).toFixed(1) + ' ' + x1 + ',' + y0.toFixed(1) + '" fill="' + col + '"/>');
    }

    svg.push('<text x="' + (W - pad.r) + '" y="' + (botTop + 10) + '" font-size="10" fill="#94a3b8" text-anchor="end">' + C.esc(T.d1) + '</text>');
    svg.push('</svg>');
    host.innerHTML = svg.join("");

    var legend = $("sma50DerivLegend");
    if (legend) {
      legend.innerHTML =
        '<span class="lg"><i style="background:#f7931a"></i>' + C.esc(T.price) + '</span>' +
        '<span class="lg"><i style="background:#38bdf8"></i>' + C.esc(T.sma50) + '</span>' +
        '<span class="lg"><i style="background:#22c55e"></i>' + C.esc(T.buyPin) + '</span>' +
        '<span class="lg"><i style="background:#ef4444"></i>' + C.esc(T.sellPin) + '</span>';
    }
  }

  function boot() {
    var host = $("sma50DerivChart");
    if (!host) return;
    C.watch(host, function (w) {
      if (!w || w < 140) return;
      renderChart(host, w);
    });
    if (D && D.on) {
      D.on(function () {
        var d = D.state.data;
        if (d && d.usd && d.usd !== LIVE_USD) {
          LIVE_USD = d.usd;
          if (host.clientWidth >= 140) renderChart(host, host.clientWidth);
        }
      });
    }
  }

  C.fetchJson(C.dataUrl("assets/data/cycle-metrics.json"))
    .then(function (j) {
      DATA = j;
      boot();
    })
    .catch(function () {});
})();
