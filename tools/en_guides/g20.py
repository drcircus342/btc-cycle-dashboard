NUM = "20"
SLUG = "dca-vs-dip-buying.html"
KO = "dca-vs-dip-buying.html"
CATEGORY = "Cycle analysis &amp; strategy"
BADGE = "Strategy"
DATE = "2026-12-08"
MINUTES = 12
TITLE = "Bitcoin DCA vs Buying the Crash: 624 Weeks of Data | BT Cycle"
H1 = "DCA vs buying the crash: 624 weeks of Bitcoin data"
OG = "DCA vs buying the crash: 624 weeks of Bitcoin data"
DESC = "Every week from 2015 to 2026, $100 a week: plain DCA returned +2,574% from 2015, yet crash buying won from every cycle top. Why, and a hybrid rule."
BLURB = "624 weeks, $100 a week: DCA returned +2,574% from 2015, yet waiting for -50% won from every cycle top. Why, and a hybrid rule."

BODY = """
          <p>
            Arguing whether "a little every month" beats "wait for the crash and buy in one go" never settles anything.
            So this site calculated it: <strong>Bitstamp BTC/USD weekly closes, January 2015 to December 2026, 624
            weeks</strong>. The result flipped completely depending on the starting point. This guide explains why and
            sets out a rule you can actually follow.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/strategies.html#backtest">Run the strategy backtester yourself →</a>
            <a class="btn btn-sm btn-ghost" href="/en/#bottom-score">Open the bottom similarity score →</a>
          </div>

          <h2 id="method">1. How it was calculated</h2>
          <ul>
            <li><strong>DCA</strong> — buy $100 every week at that week's close. $62,400 invested over 624 weeks.</li>
            <li><strong>Waiting for a crash</strong> — accumulate the same $100 in cash and, in any week where the drawdown from the previous high is -50% or deeper, buy with all the cash accumulated. Then start accumulating again.</li>
            <li><strong>Lump sum at the start</strong> — buy the whole planned amount in the first week.</li>
            <li>Fees, taxes, slippage and FX are set to zero. Valuation is at the 8 December 2026 close ($47,537).</li>
          </ul>
          <p class="small muted">
            Data: <span class="mono">assets/data/btc-history.json</span> (Bitstamp public API daily candles → weekly
            closes). The figures below are calculated from that data and differ slightly with other providers.
          </p>

          <h2 id="case2015">2. Starting in 2015: DCA wins decisively</h2>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">$100 a week from January 2015 to December 2026</caption>
              <thead>
                <tr><th scope="col">Method</th><th scope="col">Invested</th><th scope="col">Final value</th><th scope="col">Return</th><th scope="col">Weeks bought</th></tr>
              </thead>
              <tbody>
                <tr><td>Weekly DCA</td><td>$62,400</td><td><strong>$1,668,855</strong></td><td>+2,574%</td><td>All 624</td></tr>
                <tr><td>Wait for -50%</td><td>$62,400</td><td>$230,212</td><td>+269%</td><td>185</td></tr>
                <tr><td>All in at the first -50%</td><td>$62,400</td><td>$362,142</td><td>+480%</td><td>Once (Feb 2018)</td></tr>
              </tbody>
            </table>
            <div class="table-note">Start 4 January 2015. The waiting plan bought only in weeks where the drawdown exceeded -50%, such as February 2018 and June 2022.</div>
          </div>
          <p>
            The gap is more than sevenfold. The reason is simple: bitcoin traded at $200–700 in 2015–2016, and the coins
            bought then produced most of the final value. The crash-waiting plan <strong>spent the cheapest period in
            cash</strong>. It is the classic result: "I waited to buy cheap and missed the cheaper period."
          </p>

          <h2 id="casepeak">3. Starting at a peak: waiting edges ahead</h2>
          <p>
            Move the start to a cycle high and the result changes. Below, $100 a week from just after each peak.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">DCA and crash buying started after each cycle peak</caption>
              <thead>
                <tr><th scope="col">Start</th><th scope="col">Weeks</th><th scope="col">Invested</th><th scope="col">DCA</th><th scope="col">Wait for -50%</th><th scope="col">All in at start</th></tr>
              </thead>
              <tbody>
                <tr><td>17 Dec 2017 peak</td><td>470</td><td>$47,000</td><td>$135,993 (+189%)</td><td><strong>$140,837 (+200%)</strong></td><td>$117,883 (+151%)</td></tr>
                <tr><td>14 Nov 2021 peak</td><td>266</td><td>$26,600</td><td>$29,352 (+10%)</td><td><strong>$32,574 (+22%)</strong></td><td>$19,302 (−27%)</td></tr>
                <tr><td>5 Oct 2025 peak</td><td>63</td><td>$6,300</td><td>$3,989 (−37%)</td><td><strong>$5,031 (−20%)</strong></td><td>$2,425 (−62%)</td></tr>
              </tbody>
            </table>
            <div class="table-note">Brackets show the return on money invested. The waiting plan holds more cash the longer the wait.</div>
          </div>
          <p>
            Waiting won all three, but narrowly. Eight years after the 2017 peak it is +189% against +200% — eleven
            points. Starting in 2015 produced a sevenfold gap.
          </p>
          <p>
            In other words <strong>the waiting plan's result depends almost entirely on how expensive the starting point
            was</strong>. Start at a peak and waiting wins; start near a low and DCA crushes it. The problem is that we do
            not choose our starting point.
          </p>

          <h2 id="why">4. Why the difference appears</h2>
          <ul>
            <li><strong>The cost of cash</strong> — waiting means no exposure, so the rally is missed. Bitcoin's gains arrive short and fast, which makes that cost large.</li>
            <li><strong>The drawdown trap</strong> — -50% is measured from the previous high. As price rises, the same -50% is a far higher absolute price: the 2022 -50% was $34,000, the 2018 one $9,800.</li>
            <li><strong>How often the chance comes</strong> — 185 of the 624 weeks, 30%, were deeper than -50%. The other 70% were spent in cash.</li>
            <li><strong>Whether you can keep it up</strong> — a waiting plan faces constant pressure in a bull market ("why didn't I buy?"). Giving up late and buying at the top produces the worst outcome of all.</li>
          </ul>

          <h2 id="hybrid">5. A rule that actually works</h2>
          <p>
            The practical answer is to combine them: <strong>invest most of it automatically and keep a slice for
            crashes</strong>.
          </p>
          <ol>
            <li><strong>70% core</strong> — a fixed amount on a fixed day each week or month, executed regardless of price.</li>
            <li><strong>30% dry powder</strong> — held in cash and deployed at -30% from the high (10%), -50% (10%) and -70% (10%).</li>
            <li><strong>Reload rule</strong> — once deployed, refill only after price recovers the old high. No further buying before then.</li>
            <li><strong>Time limit</strong> — dry powder unused after 24 months goes into the core. Cash waiting forever is not a strategy but avoidance.</li>
          </ol>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">An example 70/30 core and dry-powder rule</caption>
              <thead>
                <tr><th scope="col">Tranche</th><th scope="col">Weight</th><th scope="col">Condition</th></tr>
              </thead>
              <tbody>
                <tr><td>Core</td><td>70%</td><td>Buy on a fixed day each month</td></tr>
                <tr><td>First add</td><td>10%</td><td>-30% from the all-time high</td></tr>
                <tr><td>Second add</td><td>10%</td><td>-50% from the all-time high</td></tr>
                <tr><td>Third add</td><td>10%</td><td>-70% from the all-time high</td></tr>
              </tbody>
            </table>
            <div class="table-note">As of December 2026 this cycle's drawdown is in the mid -60s, past the first two tranches and near the third.</div>
          </div>
          <p>
            The advantage is <strong>less regret in a bull market and cash left in a bear market</strong>. The
            disadvantage is that it produces the best result in neither. What it does do is lower the chance of giving up —
            and in investing, lasting often matters more than the return.
          </p>

          <h2 id="amount">6. How much, how often</h2>
          <p>
            DCA's outcome is decided by <strong>the total invested</strong> and <strong>the period</strong>; the interval
            matters less than people think. In the calculation above, switching from $100 a week to $433 a month leaves the
            result within a few percent once the total and average cost are similar. What matters is whether you can keep
            the amount up.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">How amount and period change the result</caption>
              <thead>
                <tr><th scope="col">Setting</th><th scope="col">Effect on average cost</th><th scope="col">Watch out for</th></tr>
              </thead>
              <tbody>
                <tr><td>Same amount weekly</td><td>Maximum spreading</td><td>More trades, more fees and records</td></tr>
                <tr><td>Same amount monthly</td><td>Almost the same as weekly</td><td>Easier to automate</td></tr>
                <tr><td>Buy more when price is low</td><td>Lowers average cost</td><td>Cash runs out sooner</td></tr>
                <tr><td>Buy less when price is high</td><td>Risks a higher average</td><td>Feels like missing out in a rally</td></tr>
              </tbody>
            </table>
            <div class="table-note">With the same total invested, the period matters more than the interval.</div>
          </div>
          <p>
            When setting the amount, avoid "I'll add when I have spare cash". Spare cash rarely appears, and when it does
            the market is usually good. <strong>Fix the date</strong> — the day after payday, say — and let it leave your
            account automatically.
          </p>

          <h2 id="check">7. Four things to settle before starting</h2>
          <ul>
            <li><strong>Total amount</strong> — the total you can put in over 12–24 months, not what you could put in at once.</li>
            <li><strong>Period</strong> — if you use a waiting plan, set the maximum wait. Waiting indefinitely is not a strategy.</li>
            <li><strong>Drawdown reference</strong> — from the all-time high, or against the 200-week line? The two signal at different times.</li>
            <li><strong>Fees and tax</strong> — frequent buying adds fees and affects tax when you sell. Korea's crypto tax is scheduled for 2029 (not yet promulgated).</li>
          </ul>

          <h2 id="limits">8. Limits of this comparison</h2>
          <ul>
            <li><strong>Start-point dependence</strong> — 2015 and 2021 give opposite answers. Neither should be quoted as "the answer".</li>
            <li><strong>The sample is short.</strong> Eleven years, roughly three cycles.</li>
            <li><strong>Costs are set to zero.</strong> In practice fees, taxes and FX change the result.</li>
            <li><strong>Weekly closes only.</strong> Intraday crashes are not captured.</li>
            <li><strong>No guarantee for the future.</strong> A rule that worked may not work next cycle.</li>
          </ul>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only, not a recommendation to buy or sell
            any asset or investment advice. The figures apply simple rules to past prices; they are not actual returns and
            exclude fees and taxes. Crypto assets can lose their entire value; every decision is yours.
          </div>
"""

RELATED = [
    ("GUIDE 14", "/en/guides/dca-vs-lump-sum.html", "DCA vs lump sum: which wins in a Bitcoin bear market?"),
    ("GUIDE 19", "/en/guides/profit-taking-playbook.html", "Taking profit in three stages: a manual for Bitcoin"),
    ("TOOL", "/en/strategies.html", "Backtester — run it on the 624-week series yourself"),
]

ASIDE = """<div class="cta-box">
          <strong>Change the starting point yourself</strong>
          <p class="small muted mt-1 mb-0">The backtester runs DCA, risk bands and crash buying on every cycle window.</p>
          <p class="mt-1 mb-0"><a href="/en/strategies.html#backtest">Open the backtester →</a></p>
        </div>"""
