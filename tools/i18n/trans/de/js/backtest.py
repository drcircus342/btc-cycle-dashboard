# -*- coding: utf-8 -*-
"""backtest.js — Textbausteine (Deutsch)."""

LIT = {
    "vs cycle low": "vs. Zyklustief",
    ": show on chart": ": im Chart zeigen",
    "buy every month": "jeden Monat kaufen",
    "buy at -": "Kauf bei -",
    "% or deeper from the ATH": "% oder tiefer vom ATH",
    "buy at or below ": "Kauf bei ",
    "no selling": "kein Verkauf",
    "sell 20% each month after +": "20 % pro Monat verkaufen ab +",
    "% total return": "% Gesamtrendite",
    "sell 25% each month at ": "25 % pro Monat verkaufen bei ",
    "× the 200-week MA or above": "× des 200-Wochen-MA oder mehr",
    "sell everything at -": "alles verkaufen bei -",
    "% from the position high": "% vom Positionshoch",
    " weeks": " Wochen",
    "Buys all cash only at -": "Kauft das gesamte Bargeld nur bei -",
    "% or deeper from the all-time high.": "% oder tiefer vom Allzeithoch.",
    "Buys all cash only at or below ": "Kauft das gesamte Bargeld nur bei ",
    "× the 200-week MA.": "× des 200-Wochen-MA oder darunter.",
    "Sells 20% of the position each month once total return passes +":
        "Verkauft monatlich 20 % der Position, sobald die Gesamtrendite +",
    "Sells 25% of the position each month at ": "Verkauft monatlich 25 % der Position bei ",
    "Sells everything at -": "Verkauft alles bei -",
    "% from the position high, then re-enters when the buy rule is met again.":
        "% vom Positionshoch und steigt wieder ein, wenn die Kaufregel erneut erfüllt ist.",
    r"Applied the backtest rules for \u2018": "Die Backtest-Regeln für \\u2018",
    r"\u2019. Change the buy or sell rule and the result recalculates immediately.":
        "\\u2019 wurden angewendet. Ändern Sie die Kauf- oder Verkaufsregel, und das Ergebnis wird sofort neu berechnet.",

    "My strategy": "Meine Strategie",
    "Plain DCA & hold": "Einfacher DCA & Halten",
    "Benchmark": "Referenz",
    "Buys the full monthly contribution at that week's close and never sells.":
        "Kauft den vollen Monatsbeitrag zum Wochenschluss und verkauft nie.",
    "Saylor-style accumulation": "Ansammeln im Saylor-Stil",
    "No selling": "Kein Verkauf",
    "Buys only 70% of the monthly amount in normal weeks and keeps the rest in cash; raises buying to 150% at -30% from the all-time high and 200% at -50%. Never sells.":
        "Kauft in normalen Wochen nur 70 % des Monatsbetrags und hält den Rest als Bargeld; erhöht den Kauf auf 150 % bei -30 % vom Allzeithoch und 200 % bei -50 %. Verkauft nie.",
    "Cowen-style risk bands": "Risikobänder im Cowen-Stil",
    "200W MA · drawdown": "200W-MA · Drawdown",
    "Buys all cash at or below the 200-week MA or at -50% from the all-time high; sells 30% of the position each month at 2.5× the 200-week MA or above.":
        "Kauft das gesamte Bargeld am oder unter dem 200-Wochen-MA oder bei -50 % vom Allzeithoch; verkauft bei 2,5× des 200-Wochen-MA oder mehr monatlich 30 % der Position.",
    "PlanB-style floor and ceiling": "Boden und Decke im PlanB-Stil",
    "200W MA · halving": "200W-MA · Halving",
    "Buys all cash below the 200-week MA; from one year after the halving, sells 25% of the position each month at 2.2× the 200-week MA or above.":
        "Kauft das gesamte Bargeld unter dem 200-Wochen-MA; verkauft ab einem Jahr nach dem Halving bei 2,2× des 200-Wochen-MA oder mehr monatlich 25 % der Position.",
    "Brandt-style trend and stop": "Trend und Stop im Brandt-Stil",
    "50W MA breakout": "Ausbruch über den 50W-MA",
    "Enters with 60% of cash on a break above the 50-week MA; sells everything at -20% from the position high and waits for the next breakout.":
        "Steigt mit 60 % des Bargelds bei einem Ausbruch über den 50-Wochen-MA ein; verkauft alles bei -20 % vom Positionshoch und wartet auf den nächsten Ausbruch.",
    "Hayes/Pal-style momentum": "Momentum im Hayes/Pal-Stil",
    "Cycle momentum": "Zyklus-Momentum",
    "Buys all cash above the 50-week MA; below it, keeps only 30% of equity value invested and holds 70% in cash.":
        "Kauft oberhalb des 50-Wochen-MA das gesamte Bargeld; darunter bleiben nur 30 % des Portfoliowerts investiert und 70 % in Bargeld.",
    "Custom": "Eigene Regel",
    "% or deeper from the ATH": "% oder tiefer vom ATH",
    "× the 200-week MA": "× des 200-Wochen-MA",
    "sell 20% each month after +": "20 % pro Monat verkaufen ab +",
    "× the 200-week MA or above": "× des 200-Wochen-MA oder mehr",
    "Best return": "Beste Rendite",
    "Total return over the period": "Gesamtrendite über den Zeitraum",
    "Compound annual growth rate": "Jährliche Wachstumsrate (CAGR)",
    "Max drawdown of unit value (removes contribution timing)":
        "Maximaler Drawdown des Anteilswerts (ohne Effekt des Einzahlungszeitpunkts)",
    "Final cash weight": "Bargeldanteil am Ende",
    "Buys / sells": "Käufe / Verkäufe",
    "Period ": "Zeitraum ",
    " months · Bitcoin ": " Monate · Bitcoin ",
    " · Strategy MDD is measured on unit value, so contribution timing is removed (unlike account-value drawdown). Fees and taxes assumed at 0.":
        " · Der Strategie-MDD wird auf den Anteilswert gemessen, der Zeitpunkt der Einzahlungen entfällt also (anders als beim Drawdown des Kontowerts). Gebühren und Steuern mit 0 angenommen.",
    " months · total invested ": " Monate · insgesamt investiert ",
    "Turn on at least one strategy to draw the chart.":
        "Schalten Sie mindestens eine Strategie ein, um den Chart zu zeichnen.",
    "Line chart of cumulative return by strategy": "Liniendiagramm der kumulierten Rendite je Strategie",
    "Close on the date": "Schlusskurs am Datum",
    "From ATH": "Vom ATH",
    "200-week MA": "200-Wochen-MA",
    "vs 200-week MA": "ggü. 200-Wochen-MA",
    "Weekly close of ": "Wochenschluss von ",
    " · ATH = highest weekly close in the data, cycle low = lowest weekly close after that high":
        " · ATH = höchster Wochenschluss in den Daten, Zyklustief = niedrigster Wochenschluss nach diesem Hoch",
    "Real data ": "Echte Daten ",
    "Buys the whole monthly contribution every month.": "Kauft jeden Monat den vollen Monatsbeitrag.",
    "Buys and holds without selling.": "Kauft und hält, ohne zu verkaufen.",
    "Sells everything at -": "Verkauft alles bei -",
    "This browser cannot run the simulator": "Dieser Browser kann den Simulator nicht ausführen",
    "Could not load the price data": "Die Kurstdaten konnten nicht geladen werden",
    "Could not load the historical price data (": "Die historischen Kurstdaten konnten nicht geladen werden (",
    "). Refresh the page or try again in a moment.": "). Laden Sie die Seite neu oder versuchen Sie es gleich noch einmal.",
}

REPLACE = [
    (r'''els.customNote.textContent = "Applied the backtest rules for \u2018" + (state.custom.name || "My strategy") + "\u2019. Change the buy or sell rule and the result recalculates immediately.";''',
     '''els.customNote.textContent = "Die Backtest-Regeln für „" + (state.custom.name || "Meine Strategie") + "“ wurden angewendet. Ändern Sie die Kauf- oder Verkaufsregel, und das Ergebnis wird sofort neu berechnet.";'''),
]
