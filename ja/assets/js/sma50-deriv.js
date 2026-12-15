/* ==========================================================================
   sma50-deriv.js — 50주 이동평균선 미분 & 가격 돌파 수익률 검증 + 이메일 알림
   · 50W SMA 1차 미분(기울기 %/주) 2주 연속 +/- 전환 → 매수/매도 신호
   · 가격 50W SMA 상향/하향 돌파 (1주 / 2주 확인) 수익률 검증 비교
   · 2차 미분(4주 평활 가속도 %p/주) → 하락 둔화 조기 포착
   · 이메일 알림 신청 (/api/subscribe)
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
      crossBuyPin: "상향 돌파",
      crossSellPin: "하향 돌파",
      perWeek: "%/주",
      ppPerWeek: "%p/주",
      noteBuy: "50주선 기울기가 2주 연속 플러스(+)입니다. 대세 상승 추세가 유지되고 있습니다.",
      noteSell: "50주선 기울기가 마이너스(-)입니다. 2차 미분이 플러스로 꺾일 때까지 현금 대기가 유리한 구간입니다.",
      noteEarly: "1차 미분은 아직 마이너스(-)지만 2차 미분(가속도)이 플러스(+)로 꺾여 하락 둔화가 시작됐습니다.",
      verifyTitle: "가격 50주선 상향·하향 돌파 vs 50주선 미분 수익률 검증",
      verifySub: "2012년 1월 ~ 현재 · 초기 $10,000 거치식 기준 (수수료 제외 · 주봉 종가 매매)",
      colStrat: "전략",
      colFinal: "최종 평가액",
      colRet: "총 수익률",
      colWin: "승률 (승/총)",
      colPos: "현재 상태",
      sCross1: "가격 50주선 돌파 (1주 확인)",
      sCross2: "가격 50주선 돌파 (2주 확인)",
      sDeriv2: "50주선 1차 미분 (2주 확인)",
      sHold: "단순 보유 (Buy & Hold)",
      posCash: "현금 대기",
      posBtc: "BTC 보유",
      verifyInsight: "가격 50주선 돌파(1주)는 진입이 빨라 누적 수익률이 가장 높지만 횡보장 속임수(Whipsaw) 손절이 잦습니다. 반면 50주선 미분(2주)은 진입이 2~3개월 늦지만 2012년 이후 5전 5승으로 속임수 없이 대세 상승장만 걸러냅니다.",
      alertTitle: "🔔 50주선 신호 전환 이메일 알림 받기",
      alertDesc: "2차 미분(+) 조기 신호, 1차 미분(+) 매수 전환, 가격 50주선 상향/하향 돌파가 발생하면 이메일로 바로 알려드립니다.",
      emailPh: "이메일 주소 입력 (예: you@example.com)",
      sigD2: "2차 미분(+) 하락 둔화",
      sigD1: "1차 미분(+) 매수 전환",
      sigCross: "가격 50주선 상향·하향 돌파",
      btnSub: "알림 신청",
      msgInvalid: "올바른 이메일 주소를 입력해 주세요.",
      msgSending: "등록 중입니다...",
      msgOk: "알림 신청이 완료되었습니다! 신호 전환 시 이메일로 안내해 드립니다.",
      msgNotReady: "현재 이메일 발송 서버 연결 준비 중입니다. (선택하신 알림 조건은 이 브라우저에 임시 저장되었으며, 바로 받아보시려면 drcircus@gmail.com으로 신청해 주세요.)",
      msgErr: "잠시 오류가 발생했습니다. 다시 시도해 주세요."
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
      crossBuyPin: "Cross Above",
      crossSellPin: "Cross Below",
      perWeek: "%/wk",
      ppPerWeek: "pp/wk",
      noteBuy: "The 50W SMA slope has stayed positive for 2+ weeks, confirming a macro uptrend.",
      noteSell: "The 50W SMA slope is negative. Historically safer to hold cash until the 2nd derivative turns positive.",
      noteEarly: "Slope is still negative, but 2nd derivative (acceleration) turned positive — bearish momentum is slowing.",
      verifyTitle: "Price 50W SMA Cross vs. 50W SMA Derivative Backtest",
      verifySub: "Jan 2012 – Present · $10,000 initial lump sum (weekly close, excl. fees)",
      colStrat: "Strategy",
      colFinal: "Final Value",
      colRet: "Total Return",
      colWin: "Win Rate",
      colPos: "Status",
      sCross1: "Price vs 50W Cross (1W confirm)",
      sCross2: "Price vs 50W Cross (2W confirm)",
      sDeriv2: "50W SMA 1st Deriv (2W confirm)",
      sHold: "Buy & Hold",
      posCash: "Cash",
      posBtc: "BTC",
      verifyInsight: "The 1-week price cross captures rallies earliest with the highest cumulative return, but suffers frequent whipsaws in sideways markets. The 2-week 50W derivative enters later yet avoids false signals with a 100% win rate since 2012.",
      alertTitle: "🔔 Email Alerts for 50W SMA Signal Shifts",
      alertDesc: "Get notified immediately when the 2nd derivative turns positive, 1st derivative flips bullish, or price crosses the 50W SMA.",
      emailPh: "Enter your email (e.g. you@example.com)",
      sigD2: "2nd Deriv (+) Slowing Drop",
      sigD1: "1st Deriv (+) Buy Flip",
      sigCross: "Price 50W Cross Above/Below",
      btnSub: "Subscribe",
      msgInvalid: "Please enter a valid email address.",
      msgSending: "Subscribing...",
      msgOk: "Subscribed! You will receive an email when selected signals trigger.",
      msgNotReady: "Email delivery backend is being connected. Your preferences are saved locally; for immediate alerts, please contact drcircus@gmail.com.",
      msgErr: "Something went wrong. Please try again."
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
      crossBuyPin: "Ausbruch +",
      crossSellPin: "Bruch −",
      perWeek: "%/W",
      ppPerWeek: "Pp/W",
      noteBuy: "Die 50W-SMA-Steigung ist seit 2+ Wochen positiv — Makro-Aufwärtstrend bestätigt.",
      noteSell: "Die 50W-SMA-Steigung ist negativ. Historisch sicherer, Bargeld zu halten, bis die 2. Ableitung dreht.",
      noteEarly: "Steigung noch negativ, aber die 2. Ableitung dreht ins Plus — der Abwärtsdruck lässt nach.",
      verifyTitle: "Rendite-Vergleich: Kurs-Ausbruch vs. 50W-SMA-Ableitung",
      verifySub: "Jan 2012 – Heute · $10.000 Einmalanlage (Wochenschluss, ohne Gebühren)",
      colStrat: "Strategie",
      colFinal: "Endwert",
      colRet: "Gesamtrendite",
      colWin: "Trefferquote",
      colPos: "Status",
      sCross1: "Kurs vs. 50W-SMA (1W)",
      sCross2: "Kurs vs. 50W-SMA (2W)",
      sDeriv2: "50W-SMA 1. Ableitung (2W)",
      sHold: "Buy & Hold",
      posCash: "Bargeld",
      posBtc: "BTC",
      verifyInsight: "Der 1W-Ausbruch erzielt durch frühe Einstiege die höchste Gesamtrendite, hat aber häufigere Fehlsignale. Die 1. Ableitung (2W) vermeidet Fehlsignale mit 100 % Trefferquote seit 2012.",
      alertTitle: "🔔 E-Mail-Benachrichtigung bei 50W-Signalen",
      alertDesc: "Erhalten Sie eine E-Mail, sobald die 2. Ableitung dreht, die 1. Ableitung ein Kaufsignal gibt oder der Kurs den 50W-SMA kreuzt.",
      emailPh: "E-Mail-Adresse eingeben",
      sigD2: "2. Ableitung (+) Bremsung",
      sigD1: "1. Ableitung (+) Kaufsignal",
      sigCross: "Kurs 50W-SMA Kreuzung",
      btnSub: "Abonnieren",
      msgInvalid: "Bitte gültige E-Mail-Adresse eingeben.",
      msgSending: "Wird gesendet...",
      msgOk: "Erfolgreich angemeldet!",
      msgNotReady: "Der E-Mail-Server wird gerade verbunden. Ihre Auswahl wurde lokal gespeichert.",
      msgErr: "Fehler aufgetreten. Bitte erneut versuchen."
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
      crossBuyPin: "上抜け",
      crossSellPin: "下抜け",
      perWeek: "%/週",
      ppPerWeek: "pt/週",
      noteBuy: "50週線の傾きが2週連続プラスです。大局的な上昇トレンドが維持されています。",
      noteSell: "50週線の傾きがマイナスです。2次微分がプラスに転じるまで現金待機が有利な局面です。",
      noteEarly: "傾きはまだマイナスですが、2次微分（加速度）がプラスに転じ、下落の勢いが鈍化しています。",
      verifyTitle: "価格の50週線ブレイク vs 50週線微分の収益率検証",
      verifySub: "2012年1月〜現在 · 初期投資 $10,000 一括基準（週足終値・手数料除く）",
      colStrat: "戦略",
      colFinal: "最終評価額",
      colRet: "総収益率",
      colWin: "勝率",
      colPos: "現在",
      sCross1: "価格50週線ブレイク (1週確認)",
      sCross2: "価格50週線ブレイク (2週確認)",
      sDeriv2: "50週線 1次微分 (2週確認)",
      sHold: "単純保有 (Buy & Hold)",
      posCash: "現金待機",
      posBtc: "BTC保有",
      verifyInsight: "1週ブレイクは初動を素早く捉え累積リターンが最も高い反面、レンジ相場でダマシ損切りが多くなります。1次微分(2週)は2012年以降5戦5勝でダマシを回避します。",
      alertTitle: "🔔 50週線シグナル転換メール通知",
      alertDesc: "2次微分(+)の鈍化サイン、1次微分(+)の買い転換、価格の50週線ブレイク時にメールでお知らせします。",
      emailPh: "メールアドレスを入力",
      sigD2: "2次微分(+) 下落鈍化",
      sigD1: "1次微分(+) 買い転換",
      sigCross: "価格の50週線上抜け・下抜け",
      btnSub: "通知を登録",
      msgInvalid: "有効なメールアドレスを入力してください。",
      msgSending: "登録中...",
      msgOk: "登録が完了しました！",
      msgNotReady: "メール配信サーバーを接続準備中です（設定はブラウザに保存されました）。",
      msgErr: "エラーが発生しました。もう一度お試しください。"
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
      crossBuyPin: "Cruce arriba",
      crossSellPin: "Cruce abajo",
      perWeek: "%/sem",
      ppPerWeek: "pp/sem",
      noteBuy: "La pendiente de la SMA de 50 semanas lleva 2+ semanas en positivo, confirmando tendencia alcista.",
      noteSell: "La pendiente es negativa. Históricamente conviene esperar en efectivo hasta que gire la 2.ª derivada.",
      noteEarly: "La pendiente sigue negativa, pero la 2.ª derivada pasó a positivo: la caída pierde fuerza.",
      verifyTitle: "Cruce de Precio SMA 50S vs. Derivada SMA 50S — Backtest",
      verifySub: "Ene 2012 – Actualidad · $10,000 iniciales (cierre semanal, sin comisiones)",
      colStrat: "Estrategia",
      colFinal: "Valor final",
      colRet: "Retorno total",
      colWin: "Acierto",
      colPos: "Estado",
      sCross1: "Cruce Precio SMA 50S (1 sem)",
      sCross2: "Cruce Precio SMA 50S (2 sem)",
      sDeriv2: "1.ª Derivada SMA 50S (2 sem)",
      sHold: "Buy & Hold",
      posCash: "Efectivo",
      posBtc: "BTC",
      verifyInsight: "El cruce de 1 semana entra más rápido y logra el mayor retorno acumulado, pero sufre más señales falsas. La derivada (2 sem) evita el ruido con 100% de acierto desde 2012.",
      alertTitle: "🔔 Alertas por correo de señales SMA 50S",
      alertDesc: "Recibe un aviso cuando la 2.ª derivada pase a positivo, la 1.ª derivada dé compra o el precio cruce la SMA 50S.",
      emailPh: "Tu correo electrónico",
      sigD2: "2.ª deriv. (+) Freno de caída",
      sigD1: "1.ª deriv. (+) Señal compra",
      sigCross: "Cruce precio SMA 50S",
      btnSub: "Suscribirse",
      msgInvalid: "Introduce un correo válido.",
      msgSending: "Enviando...",
      msgOk: "¡Suscripción confirmada!",
      msgNotReady: "El servidor de correo está en preparación (tus preferencias se guardaron en el navegador).",
      msgErr: "Error al enviar. Inténtalo de nuevo."
    }
  };
  var T = I18N[lang] || I18N.ko;

  var DATA = null;
  var LIVE_USD = null;

  function $(id) { return document.getElementById(id); }

  function backtestCross(dates, prices, sma50, startIdx, confirmWeeks) {
    var state = "CASH", cash = 10000, btc = 0, trades = [], entryP = 0;
    for (var i = Math.max(52, startIdx); i < prices.length; i++) {
      var above = true, below = true;
      for (var k = 0; k < confirmWeeks; k++) {
        if (!(prices[i - k] > sma50[i - k])) above = false;
        if (!(prices[i - k] < sma50[i - k])) below = false;
      }
      if (state === "CASH" && above && prices[i - confirmWeeks] <= sma50[i - confirmWeeks]) {
        btc = cash / prices[i]; cash = 0; state = "BTC"; entryP = prices[i];
      } else if (state === "BTC" && below && prices[i - confirmWeeks] >= sma50[i - confirmWeeks]) {
        cash = btc * prices[i];
        trades.push((prices[i] / entryP - 1) * 100);
        btc = 0; state = "CASH";
      }
    }
    var finalVal = cash + btc * prices[prices.length - 1];
    if (state === "BTC") trades.push((prices[prices.length - 1] / entryP - 1) * 100);
    var wins = trades.filter(function (r) { return r > 0; }).length;
    return { finalVal: finalVal, ret: (finalVal / 10000 - 1) * 100, wins: wins, total: trades.length, state: state };
  }

  function backtestDeriv(dates, prices, d1, startIdx) {
    var state = "CASH", cash = 10000, btc = 0, trades = [], entryP = 0;
    for (var i = Math.max(52, startIdx); i < prices.length; i++) {
      if (state === "CASH" && d1[i] > 0 && d1[i - 1] > 0 && d1[i - 2] <= 0) {
        btc = cash / prices[i]; cash = 0; state = "BTC"; entryP = prices[i];
      } else if (state === "BTC" && d1[i] < 0 && d1[i - 1] < 0 && d1[i - 2] >= 0) {
        cash = btc * prices[i];
        trades.push((prices[i] / entryP - 1) * 100);
        btc = 0; state = "CASH";
      }
    }
    var finalVal = cash + btc * prices[prices.length - 1];
    if (state === "BTC") trades.push((prices[prices.length - 1] / entryP - 1) * 100);
    var wins = trades.filter(function (r) { return r > 0; }).length;
    return { finalVal: finalVal, ret: (finalVal / 10000 - 1) * 100, wins: wins, total: trades.length, state: state };
  }

  function compute(livePrice) {
    if (!DATA || !DATA.series) return null;
    var dates = DATA.series.d.slice();
    var prices = DATA.series.p.slice();
    if (livePrice && livePrice > 0) prices[prices.length - 1] = livePrice;
    var n = prices.length;
    var sma50 = new Array(n), d1 = new Array(n), d1s = new Array(n), d2 = new Array(n);
    var i;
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
    for (i = 0; i < n; i++) { if (dates[i] >= "2012-01-01") { btStart = i; break; } }
    var cross1 = backtestCross(dates, prices, sma50, btStart, 1);
    var cross2 = backtestCross(dates, prices, sma50, btStart, 2);
    var deriv2 = backtestDeriv(dates, prices, d1, btStart);
    var holdVal = 10000 * (prices[n - 1] / prices[btStart]);
    var hold = { finalVal: holdVal, ret: (holdVal / 10000 - 1) * 100, wins: 1, total: 1, state: "BTC" };

    return {
      dates: dates, prices: prices, sma50: sma50, d1: d1, d2: d2,
      state: state, signals: signals,
      lastPrice: prices[n - 1], lastSma: sma50[n - 1], lastD1: d1[n - 1], lastD2: d2[n - 1],
      bt: { cross1: cross1, cross2: cross2, deriv2: deriv2, hold: hold }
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

  function fmtMoneyM(v) {
    if (v >= 1e6) return "$" + (v / 1e6).toFixed(1) + "M";
    if (v >= 1e3) return "$" + Math.round(v / 1e3).toLocaleString("en-US") + "K";
    return "$" + Math.round(v).toLocaleString("en-US");
  }

  function renderVerifyAndAlert(res) {
    var sec = $("sma50-deriv");
    if (!sec) return;
    var wrap = sec.querySelector(".wrap");
    if (!wrap) return;

    var verifyBox = $("sma50VerifyBox");
    if (!verifyBox) {
      verifyBox = document.createElement("div");
      verifyBox.id = "sma50VerifyBox";
      verifyBox.className = "card";
      verifyBox.style.marginTop = "18px";
      wrap.appendChild(verifyBox);
    }
    var rows = [
      { label: T.sCross1, d: res.bt.cross1, hl: true },
      { label: T.sCross2, d: res.bt.cross2 },
      { label: T.sDeriv2, d: res.bt.deriv2 },
      { label: T.sHold, d: res.bt.hold }
    ];
    var tblHtml = '<h3 style="margin:0 0 6px;">' + C.esc(T.verifyTitle) + '</h3>' +
      '<p class="small muted" style="margin:0 0 12px;">' + C.esc(T.verifySub) + '</p>' +
      '<div style="overflow-x:auto;"><table style="width:100%;border-collapse:collapse;font-size:0.9rem;">' +
      '<thead><tr style="border-bottom:1px solid #1e293b;color:#94a3b8;text-align:left;">' +
      '<th style="padding:8px 6px;">' + C.esc(T.colStrat) + '</th>' +
      '<th style="padding:8px 6px;text-align:right;">' + C.esc(T.colFinal) + '</th>' +
      '<th style="padding:8px 6px;text-align:right;">' + C.esc(T.colRet) + '</th>' +
      '<th style="padding:8px 6px;text-align:right;">' + C.esc(T.colWin) + '</th>' +
      '<th style="padding:8px 6px;text-align:right;">' + C.esc(T.colPos) + '</th>' +
      '</tr></thead><tbody>';
    rows.forEach(function (r) {
      var stTxt = r.d.state === "BTC" ? T.posBtc : T.posCash;
      var winTxt = r.d.total === 1 ? "—" : Math.round((r.d.wins / r.d.total) * 100) + "% (" + r.d.wins + "/" + r.d.total + ")";
      tblHtml += '<tr style="border-bottom:1px solid #162032;' + (r.hl ? "background:rgba(56,189,248,0.06);" : "") + '">' +
        '<td style="padding:9px 6px;font-weight:600;">' + C.esc(r.label) + '</td>' +
        '<td style="padding:9px 6px;text-align:right;font-family:monospace;">' + fmtMoneyM(r.d.finalVal) + '</td>' +
        '<td style="padding:9px 6px;text-align:right;font-family:monospace;color:#22c55e;">+' + Math.round(r.d.ret).toLocaleString("en-US") + '%</td>' +
        '<td style="padding:9px 6px;text-align:right;">' + C.esc(winTxt) + '</td>' +
        '<td style="padding:9px 6px;text-align:right;">' + C.esc(stTxt) + '</td>' +
        '</tr>';
    });
    tblHtml += '</tbody></table></div><p class="small muted mb-0" style="margin-top:10px;">' + C.esc(T.verifyInsight) + '</p>';
    verifyBox.innerHTML = tblHtml;

    if (!$("sma50AlertBox")) {
      var alertBox = document.createElement("div");
      alertBox.id = "sma50AlertBox";
      alertBox.className = "card";
      alertBox.style.marginTop = "18px";
      alertBox.innerHTML =
        '<h3 style="margin:0 0 6px;">' + C.esc(T.alertTitle) + '</h3>' +
        '<p class="small muted" style="margin:0 0 12px;">' + C.esc(T.alertDesc) + '</p>' +
        '<form id="sma50AlertForm" style="display:flex;flex-direction:column;gap:10px;">' +
        '<div style="display:flex;flex-wrap:wrap;gap:12px;font-size:0.88rem;">' +
        '<label style="display:inline-flex;align-items:center;gap:6px;cursor:pointer;"><input type="checkbox" name="sig" value="d2_plus" checked><span>' + C.esc(T.sigD2) + '</span></label>' +
        '<label style="display:inline-flex;align-items:center;gap:6px;cursor:pointer;"><input type="checkbox" name="sig" value="d1_plus" checked><span>' + C.esc(T.sigD1) + '</span></label>' +
        '<label style="display:inline-flex;align-items:center;gap:6px;cursor:pointer;"><input type="checkbox" name="sig" value="cross50" checked><span>' + C.esc(T.sigCross) + '</span></label>' +
        '</div>' +
        '<div style="display:flex;flex-wrap:wrap;gap:8px;">' +
        '<input id="sma50AlertEmail" type="email" required placeholder="' + C.esc(T.emailPh) + '" style="flex:1;min-width:220px;padding:10px 12px;border-radius:8px;border:1px solid #334155;background:#0f172a;color:#f8fafc;font-size:0.95rem;">' +
        '<button type="submit" class="btn btn-primary" style="padding:10px 18px;">' + C.esc(T.btnSub) + '</button>' +
        '</div>' +
        '<p id="sma50AlertMsg" class="small muted mb-0" style="min-height:1.2em;"></p>' +
        '</form>';
      wrap.appendChild(alertBox);

      var form = $("sma50AlertForm");
      if (form) {
        form.addEventListener("submit", function (e) {
          e.preventDefault();
          var emailEl = $("sma50AlertEmail");
          var msgEl = $("sma50AlertMsg");
          var email = emailEl ? emailEl.value.trim() : "";
          if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
            if (msgEl) { msgEl.textContent = T.msgInvalid; msgEl.style.color = "#ef4444"; }
            return;
          }
          var sigs = [];
          form.querySelectorAll('input[name="sig"]:checked').forEach(function (cb) { sigs.push(cb.value); });
          try { localStorage.setItem("bc_sma50_alert", JSON.stringify({ email: email, signals: sigs })); } catch (err) {}
          if (msgEl) { msgEl.textContent = T.msgSending; msgEl.style.color = "#94a3b8"; }
          fetch("/api/subscribe", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email: email, signals: sigs, lang: lang })
          }).then(function (r) { return r.json().then(function (j) { return { status: r.status, body: j }; }); })
            .then(function (resObj) {
              if (resObj.body && resObj.body.ok) {
                if (msgEl) { msgEl.textContent = T.msgOk; msgEl.style.color = "#22c55e"; }
              } else if (resObj.body && resObj.body.reason === "not_configured") {
                if (msgEl) { msgEl.textContent = T.msgNotReady; msgEl.style.color = "#f59e0b"; }
              } else {
                if (msgEl) { msgEl.textContent = T.msgErr; msgEl.style.color = "#ef4444"; }
              }
            }).catch(function () {
              if (msgEl) { msgEl.textContent = T.msgErr; msgEl.style.color = "#ef4444"; }
            });
        });
      }
    }
  }

  function renderChart(host, W) {
    var res = compute(LIVE_USD);
    if (!res) return;
    updateKPIs(res);
    renderVerifyAndAlert(res);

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
