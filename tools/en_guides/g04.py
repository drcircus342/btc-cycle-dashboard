NUM = "04"
SLUG = "pi-cycle-bottom.html"
KO = "pi-cycle-bottom.html"
CATEGORY = "On-chain"
BADGE = "Cycle indicator"
DATE = "2026-12-08"
MINUTES = 7
TITLE = "Pi Cycle Bottom Indicator: 150-Day EMA and 471-Day SMA | BT Cycle"
H1 = "The Pi Cycle Bottom: how it is calculated, and where it fails"
OG = "The Pi Cycle Bottom: how it is calculated, and where it fails"
DESC = "The Pi Cycle Bottom fires when the 150-day EMA falls below 0.745 of the 471-day SMA - the three past signals, and the overfitting and lag behind it."
BLURB = "The 150-day EMA crossing 0.745 × the 471-day SMA, the three past signals, and the overfitting problem behind the name."

BODY = """
          <p>
            The Pi Cycle Bottom treats a <strong>150-day EMA falling below 0.745 × the 471-day SMA</strong> as a bottom
            signal. The name comes from 471 ÷ 150 ≈ 3.14; the 0.745 multiplier was back-solved so the line touched past
            lows. This guide sets out exactly what the indicator calculates — and what it does not.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#bottom-score">Check it on the bottom similarity score →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/puell-multiple.html">Read the Puell Multiple guide →</a>
          </div>

          <h2 id="origin">1. From the Pi Cycle Top to the bottom</h2>
          <p>
            In 2019 the analyst Philip Swift published the <strong>Pi Cycle Top</strong> as a way to catch bitcoin's
            peaks. The structure is this.
          </p>
          <ul>
            <li>When the 111-day SMA rises above <strong>2×</strong> the 350-day SMA, it is a top signal</li>
            <li>350 ÷ 111 = 3.153 — close to π, which is where the "Pi Cycle" name comes from</li>
          </ul>
          <p>
            In June 2021 the trader Dončić applied the same idea to <strong>bottoms</strong> and published the
            <strong>Pi Cycle Bottom</strong>. The first attempt simply inverted the 350/111 pair, but at the 2015 and
            2018 lows the two lines did not cross at all — they caught up late. So the short side became 150 days and
            the long side π × 150 ≈ 471 days.
          </p>
          <div class="table-wrap">
            <table class="data">
              <caption class="visually-hidden">Pi Cycle Top and Pi Cycle Bottom compared</caption>
              <thead>
                <tr><th scope="col">Indicator</th><th scope="col">Short average</th><th scope="col">Long average</th><th scope="col">Signal</th></tr>
              </thead>
              <tbody>
                <tr><td>Pi Cycle Top</td><td>111-day SMA</td><td>350-day SMA × 2</td><td>Short line &gt; long line (top)</td></tr>
                <tr><td>Pi Cycle Bottom</td><td>150-day EMA</td><td>471-day SMA × 0.745</td><td>Short line &lt; long line (bottom)</td></tr>
              </tbody>
            </table>
            <div class="table-note">The 0.745 in the bottom indicator is not a theoretical constant; it was back-solved to fit past lows.</div>
          </div>

          <h2 id="how">2. Why a cross of these two lines means a bottom</h2>
          <p>
            The long average (471 days) is the mean of about fifteen months of prices, so it descends slowly even in a
            long decline. The 150-day EMA weights recent prices more heavily and reacts quickly to a sharp fall.
          </p>
          <p>
            When a decline is long and deep, the fast line cuts below the slow one. That is the signal. Because the slow
            line is multiplied by 0.745 — lowered to about three quarters of its value — the cross only happens
            <strong>after a fairly deep decline</strong>. The indicator is a mathematical way of capturing "price has
            been well below its long average for more than a year".
          </p>

          <h2 id="history">3. What the past signals looked like</h2>
          <p>
            According to public data, crosses since late 2011 — when the indicator first became calculable — are
            <strong>rare enough to count on one hand</strong>. One public tally finds three crosses, with the two lines
            inverted on roughly 12% of all days.
          </p>
          <ul>
            <li><strong>January 2015</strong> — a cross near the low of the 2013–2015 bear market, the most accurate case in the original design.</li>
            <li><strong>December 2018</strong> — a cross near the 2017–2018 low, which formed within days.</li>
            <li><strong>2022</strong> — the cross came, but the gap to the actual low was wide, denting its "three-day accuracy" reputation.</li>
          </ul>
          <p>
            What matters is that <strong>the sample is three events</strong>. Three outcomes are far too few to say "this
            indicator catches bottoms". The indicator's author has acknowledged the point since 2022.
          </p>

          <h2 id="limits">4. Four limits you must know</h2>
          <h3>① The parameters were fitted to the past (overfitting)</h3>
          <p>
            471 days and 0.745 are not natural constants; they were adjusted so the line met the 2015 and 2018 lows.
            Parameters chosen to fit old data fit that data well and carry no guarantee for a new cycle.
          </p>
          <h3>② The signal is late</h3>
          <p>
            Both lines are averages of hundreds of days. By the time they cross, much of the decline is behind you.
            It is more accurate to read this as an indicator that <strong>confirms a deep decline happened</strong> than
            one that predicts a bottom.
          </p>
          <h3>③ The signal can arrive too late to act on</h3>
          <p>
            Price sometimes keeps falling after the cross. Treating it as a mechanical buy signal can deepen a loss
            during the further decline that follows.
          </p>
          <h3>④ Moving averages in the ETF era</h3>
          <p>
            Spot ETFs and institutional money have changed the structure of volatility. A moving average is only the
            arithmetic mean of past prices and cannot reflect that the participants changed. If the four-year cycle has
            weakened, the premise of this indicator weakens with it.
          </p>

          <div class="callout">
            <h3>Do not be fooled by the name</h3>
            <p>
              "Pi" is a ratio chosen for convenience (471 ÷ 150 ≈ 3.14). It does not mean the circle constant governs
              markets. The name's symbolism tends to inflate this indicator beyond what has actually been tested.
            </p>
          </div>

          <h2 id="where">5. Where to check it</h2>
          <ul>
            <li><strong>TradingView</strong> — the public "Pi Cycle Bottom Indicator" script can be added to a chart directly.</li>
            <li><strong>Bitbo, CryptoKeyhole</strong> and similar — free pages showing both lines and the cross history.</li>
            <li>By hand — take daily closes, compute the 150-day EMA and the 471-day SMA, multiply the latter by 0.745 and compare. A spreadsheet is enough.</li>
          </ul>

          <h2 id="summary">6. Summary: how to use it</h2>
          <p>
            The Pi Cycle Bottom has the virtue of a <strong>simple, transparent calculation</strong>, and it shows a
            deep, long decline in one picture. Use it knowing three limits: a sample of three, parameters fitted to the
            past, and lag.
          </p>
          <p>
            In practice, do not use it alone — check whether it fires <strong>at the same time</strong> as
            <a href="/en/guides/bitcoin-mdd-bear-market.html">MDD</a>,
            <a href="/en/guides/puell-multiple.html">the Puell Multiple</a>, the 200-week moving average and the fear
            and greed index. All of them sit in the dashboard's
            <a href="/en/#bottom-score">bottom similarity score</a>; write down the date the signal fired and the price
            at the time, and you will have good material for the next cycle.
          </p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is for information only and is not investment advice.
            Past hits do not guarantee future results. Every decision and its consequences are yours.
          </div>
"""

RELATED = [
    ("GUIDE 03", "/en/guides/puell-multiple.html", "The Puell Multiple: miner revenue and the capitulation zone"),
    ("GUIDE 05", "/en/guides/halving-cycle-etf.html", "Does the four-year halving cycle still hold in the ETF era?"),
    ("TOOL", "/en/#bottom-score", "Check it alongside the other bottom indicators"),
]

ASIDE = """<div class="cta-box">
          <strong>Every bottom indicator on one screen</strong>
          <p class="small muted mt-1 mb-0">Drawdown, Puell, Pi Cycle and the 200-week line in one checklist.</p>
          <p class="mt-1 mb-0"><a href="/en/#bottom-score">Open the similarity score →</a></p>
        </div>"""
