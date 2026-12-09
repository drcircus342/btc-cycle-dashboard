NUM = "13"
SLUG = "exchange-reserve-lth.html"
KO = "exchange-reserve-lth.html"
CATEGORY = "On-chain"
BADGE = "On-chain flows"
DATE = "2026-12-08"
MINUTES = 9
TITLE = "Exchange Reserves and Long-Term Holder Supply | BT Cycle"
H1 = "Exchange reserves and long-term holder supply, read properly"
OG = "Exchange reserves and long-term holder supply, read properly"
DESC = "Reserves fell from 3.5M to 2.4M BTC since 2020, much of it into ETF custody. What long-term holder supply shows, and where the supply shock breaks."
BLURB = "Reserves fell from 3.5M to 2.4M BTC — but into ETF custody, not private wallets. What LTH supply can and cannot tell you."

BODY = """
          <p>
            "Bitcoin on exchanges is at an all-time low; supply is drying up" appears in bear markets and bull markets
            alike. Exchange reserves have indeed fallen since 2020, but reading that drop only as
            <strong>long-term private holding</strong> is wrong: a large part of it moved into ETF custody. This guide sets
            out what each of the two indicators actually tells you.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#bottom-score">See the current on-chain readings →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/spot-etf-flows.html">Read the ETF flows guide →</a>
          </div>

          <h2 id="what">1. Definitions</h2>
          <p>
            <strong>Exchange reserve</strong> is the bitcoin left in wallets controlled by exchanges. It is supply that
            can be sold immediately — the most liquid part. A falling reserve is read as falling immediate selling
            pressure.
          </p>
          <p>
            <strong>Long-term holder supply</strong> is the number of coins that have not moved for a set period,
            usually 155 days. Coins that have stayed put are assumed not to be for short-term trading and are classed as
            unlikely to sell. Coins younger than 155 days are short-term holder (STH) supply.
          </p>

          <h2 id="numbers">2. The actual numbers</h2>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Exchange reserves and long-term holder supply at key dates</caption>
              <thead>
                <tr><th scope="col">Metric</th><th scope="col">Date</th><th scope="col">Value</th><th scope="col">Note</th></tr>
              </thead>
              <tbody>
                <tr><td>Exchange reserve</td><td>2020</td><td>About 3.5M BTC</td><td>Around 16% of supply</td></tr>
                <tr><td>Exchange reserve</td><td>July 2024</td><td>About 3.1M BTC</td><td>Decline continuing</td></tr>
                <tr><td>Exchange reserve</td><td>January 2025</td><td>About 2.7M BTC</td><td>Peak ETF creation period</td></tr>
                <tr><td>Exchange reserve</td><td>October 2025</td><td>About 2.4M BTC</td><td>Around 11% of supply</td></tr>
                <tr><td>Long-term holder supply</td><td>December 2023</td><td>About 14.3M BTC</td><td>All-time high</td></tr>
                <tr><td>LTH → STH migration</td><td>Dec 2023 – Jan 2025</td><td>About 1.2M BTC</td><td>Profit taking in the bull market</td></tr>
              </tbody>
            </table>
            <div class="table-note">Address labelling and entity adjustment differ by provider, which can shift these by several hundred thousand BTC.</div>
          </div>
          <p>
            On the face of it exchange reserves fell more than 30% in five years, from 16% of supply to 11%. That is a
            genuine structural change. The question is <em>why</em>.
          </p>

          <h2 id="supply-shock">3. The hole in the supply-shock story</h2>
          <div class="callout callout-accent">
            <h3>The coins moved; they did not disappear</h3>
            <p>
              After spot ETFs launched in January 2024, most US-listed funds chose Coinbase custody. When an ETF buys
              bitcoin, the coin goes into an <strong>institutional custody wallet</strong>, not an exchange's customer
              wallets. If a data provider removes those wallets from its exchange tally, the reserve falls while the
              supply available to the market does not.
            </p>
            <p>
              Indeed, exchange reserves plus ETF holdings have barely moved from about <strong>3 million BTC</strong> since
              2024 — roughly what exchanges held in January 2024. Nothing shrank; its <em>character</em> changed.
            </p>
          </div>
          <p>
            The distinction matters because it changes the trade. A real supply shock would mean less sellable supply and
            a price that pops. Custody migration means that when an ETF sees redemptions, those coins come back to the
            market: the large ETF outflows of November 2026 are the example. Redeemed coins leave custody and become
            liquid again.
          </p>

          <h2 id="lth">4. How to read long-term holder supply</h2>
          <p>
            Long-term holder supply is used to locate the cycle's <strong>position</strong>.
          </p>
          <ul>
            <li><strong>Supply rising</strong> — old coins are staying put, so selling pressure is low. Common in the late stages of a decline or a sideways market.</li>
            <li><strong>Supply falling</strong> — long-term holders are taking profit. Concentrated in the middle and late parts of a bull market.</li>
            <li><strong>The ratio (LTH ÷ STH)</strong> — the relative size of the two groups. Rising means long-term holding dominates; falling means short-term trading does.</li>
          </ul>
          <p>
            After peaking at 14.3M BTC in December 2023, about 1.2M BTC moved from long-term to short-term holders by
            January 2025 — a distribution similar in size to late 2017 and early 2021. In both of those cases demand was
            then exhausted and price went sideways or down.
          </p>

          <h2 id="how-to-use">5. How to use them</h2>
          <h3>① Watch share and direction, not the absolute number</h3>
          <p>
            Total supply grows over time, so 2.4M BTC means something different in 2020 and in 2026. Look at the share of
            supply and the direction over the past three months.
          </p>
          <h3>② Add exchange and ETF holdings together</h3>
          <p>
            When you see a headline that exchange reserves fell, check how much ETF holdings rose over the same period. If
            the two move by similar amounts, liquidity is unchanged.
          </p>
          <h3>③ Watch for the LTH reversal</h3>
          <p>
            In a decline, long-term holder supply turning back up reads as selling being exhausted. That reversal has often
            appeared months before the low.
          </p>

          <h2 id="this-cycle">6. In this cycle</h2>
          <p>
            Through the decline after the October 2025 peak, long-term holder supply turned back up. The large ETF
            outflows of November 2026 came alongside short-term holder capitulation. That combination resembles late 2018
            and late 2022 — except that this time there is a new channel, ETFs, which may delay the point at which outflows
            stop.
          </p>

          <h2 id="limits">7. Cautions and limits</h2>
          <ul>
            <li><strong>Address labels are estimates.</strong> Exchange wallets are inferred, and new wallets can be missed.</li>
            <li><strong>Self-custody is invisible.</strong> An individual moving to a hardware wallet and an institution moving to custody look the same.</li>
            <li><strong>Derivatives are excluded.</strong> Perpetual futures and options positions do not appear in on-chain quantities.</li>
            <li><strong>155 days is a convention.</strong> Some providers use 150 days or six months.</li>
            <li><strong>The indicators do not give causes.</strong> Whether a fall in reserves is accumulation or relocation needs cross-checking.</li>
          </ul>

          <h2 id="checklist">8. What to check now</h2>
          <p>
            The order: ① is the sum of exchange plus ETF holdings falling, ② has long-term holder supply turned to a
            rising trend, ③ are <a href="/en/guides/spot-etf-flows.html">ETF net outflows</a> stopping, ④ is the
            <a href="/en/guides/mvrv-z-score.html">MVRV Z-Score</a> at bottom levels. Treat it as a meaningful signal
            only when at least three of the four point the same way.
          </p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only and not a recommendation to buy or
            sell any asset. On-chain figures depend on address labelling and aggregation; the values here are reference
            values from public sources. Crypto assets can lose their entire value; every decision is yours.
          </div>
"""

RELATED = [
    ("GUIDE 09", "/en/guides/spot-etf-flows.html", "How to read Bitcoin spot ETF flows"),
    ("GUIDE 06", "/en/guides/mvrv-z-score.html", "MVRV Z-Score: how it is calculated, and how to read it"),
    ("GUIDE 03", "/en/guides/puell-multiple.html", "The Puell Multiple: miner revenue and the capitulation zone"),
]

ASIDE = """<div class="cta-box">
          <strong>Supply is only half the story</strong>
          <p class="small muted mt-1 mb-0">Pair it with demand: ETF flows, stablecoin supply and the fear gauge.</p>
          <p class="mt-1 mb-0"><a href="/en/guides/spot-etf-flows.html">Read the ETF flows guide →</a></p>
        </div>"""
