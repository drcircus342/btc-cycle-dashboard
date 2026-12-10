NUM = "03"
SLUG = "puell-multiple.html"
KO = "puell-multiple.html"
CATEGORY = "On-chain"
BADGE = "On-chain indicator"
DATE = "2026-12-08"
MINUTES = 8
TITLE = "Puell Multiple: Miner Revenue and Capitulation Chart | BT Cycle"
H1 = "The Puell Multiple: miner revenue and the capitulation zone"
OG = "The Puell Multiple: miner revenue and the capitulation zone"
DESC = "How the Puell Multiple is calculated, what 0.5 capitulation and 4.0 overheat have meant, and why halvings and ETFs blur the Bitcoin miner signal."
BLURB = "Why miner revenue divided by its one-year average marks capitulation, and how halvings and ETF flows blur the 0.5 and 4.0 lines."

BODY = """
          <p>
            The Puell Multiple is <strong>a miner's daily revenue divided by its own one-year moving average</strong>.
            Above 1 the miners are earning more than usual; below 0.5 the least efficient of them can no longer cover
            their electricity, which is the capitulation zone. Miners are the first participants to feel a falling
            price, so this indicator turns the market's selling pressure into a single number.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#bottom-score">See this cycle's on-chain readings →</a>
            <a class="btn btn-sm btn-ghost" href="/en/#bottom-score">Open the bottom similarity score →</a>
          </div>

          <h2 id="what">1. What the Puell Multiple measures</h2>
          <p>
            The Puell Multiple shows <strong>how today's miner revenue compares with the past year's average</strong>.
          </p>
          <blockquote>
            <p>Puell Multiple = (daily new issuance × price) ÷ 365-day moving average of that value</p>
          </blockquote>
          <p>
            The numerator — daily issuance × price — is miner <em>revenue</em>: the bitcoin paid in block rewards and
            fees, valued at that day's price. When revenue equals its one-year average the multiple is 1.0; when it
            doubles, 2.0.
          </p>
          <p>
            Timothy Puell, who built the indicator, started from a simple observation:
            <strong>miners are a structurally selling part of the market</strong>, so the moment their profitability
            collapses is the moment the market's sell-side pressure peaks.
          </p>

          <h2 id="reading">2. How to read the number</h2>
          <div class="table-wrap">
            <table class="data">
              <caption class="visually-hidden">Reading the Puell Multiple bands</caption>
              <thead>
                <tr><th scope="col">Band</th><th scope="col">Reading</th><th scope="col">What it looked like before</th></tr>
              </thead>
              <tbody>
                <tr><td>4.0 and above</td><td>Miner revenue at 4× the one-year average — overheated</td><td>Seen repeatedly near cycle peaks</td></tr>
                <tr><td>1.0 – 2.0</td><td>Around average — neutral</td><td>Mid-bull, sideways stretches</td></tr>
                <tr><td>0.5 – 1.0</td><td>Profitability deteriorating — miners under pressure</td><td>Middle of a decline</td></tr>
                <tr><td><strong>0.5 and below</strong></td><td><strong>Capitulation — revenue below half its one-year average</strong></td><td>Around the 2015, 2018, 2020 and 2022 lows</td></tr>
              </tbody>
            </table>
            <div class="table-note">Figures differ slightly by provider and calculation method. Compare several sites on the same day.</div>
          </div>
          <p>
            At past bottoms the multiple has generally fallen to <strong>somewhere between 0.3 and 0.5</strong>. The exact
            low differs by provider, but the shared behaviour is a move below 0.5 that stays there for weeks.
          </p>
          <p>
            Readings above 4 are often quoted as a cycle-top signal. The value <strong>lags the price rise</strong>,
            though, so it confirms overheating more reliably than it forecasts a peak.
          </p>

          <h2 id="miner">3. Why miners are always selling</h2>
          <p>
            Miners pay electricity, equipment depreciation and wages in fiat while producing bitcoin. A higher price
            makes them want to hold, but they are businesses that need cash flow, so a steady share of output reaches
            the market. That structure is why miners are classed as <strong>a fixed seller regardless of price</strong>.
          </p>
          <p>When the price falls below their cost, they act in this order.</p>
          <ol>
            <li>Sell more of the bitcoin they hold (selling pressure rises)</li>
            <li>Switch off inefficient machines (hashrate falls)</li>
            <li>Restructure debt, or sell or wind up the company (capitulation)</li>
          </ol>
          <p>
            By the third stage some miners have nothing left to sell and the flow of forced selling dries up. That is
            where the "rally after capitulation" narrative comes from.
          </p>

          <h2 id="halving">4. Halvings, ETFs and why the signal drifts</h2>
          <p>
            The indicator's main weakness is that <strong>its numerator halves at every halving</strong>. After the April
            2024 halving, daily issuance fell from about 450 BTC to about 225 BTC. Issuance halves at once while the
            365-day average catches up over a year, and in between the multiple prints <strong>low values that have
            nothing to do with real profitability</strong>.
          </p>
          <p>
            Second, <strong>transaction fees</strong> have grown as a share of miner revenue since 2024. Fees move
            independently of price, so the numerator is no longer simply "issuance × price" — one reason values from
            different providers disagree.
          </p>
          <p>
            Third, spot ETFs and institutional money have <strong>shrunk miners' relative share of supply</strong>.
            New issuance used to be a large part of market supply; today ETF creations and redemptions are far bigger.
            That is why some analysts doubt miner capitulation still works as a bottom signal with its old strength.
          </p>

          <div class="callout callout-accent">
            <h3>What to watch in this cycle</h3>
            <p>
              In November 2026 US spot bitcoin ETFs saw more than $6 billion of net outflows in a single month — a size
              that dwarfs anything miners sell. This cycle it may matter more to watch whether the Puell Multiple is
              below 0.5 <strong>and whether ETF flows turn back to net inflows</strong> at the same time.
            </p>
          </div>

          <h2 id="where">5. Where to check it</h2>
          <ul>
            <li><strong>Glassnode</strong> — the original provider; some metrics free, deeper ones paid</li>
            <li><strong>Bitcoin Magazine Pro</strong> — free on-chain charts including the Puell Multiple</li>
            <li><strong>Newhedge, Checkonchain</strong> — free public charts</li>
            <li><strong>TradingView</strong> — community-written indicator scripts</li>
          </ul>
          <p class="small muted">
            Free charts can update late or disappear. When you quote a value, note the date and the source.
          </p>

          <h2 id="limits">6. Limits and cautions</h2>
          <ul>
            <li><strong>It lags.</strong> Miner revenue only deteriorates after the price has fallen. It does not call a bottom in advance.</li>
            <li><strong>It stays below 0.5 for a long time.</strong> Price has fallen another 30–40% after the signal before.</li>
            <li><strong>Values right after a halving are unreliable.</strong> The change in issuance distorts the metric for months.</li>
            <li><strong>The miners changed.</strong> Large listed miners now dominate, so individual corporate finance decisions show up in the indicator.</li>
          </ul>

          <h2 id="summary">7. Summary</h2>
          <p>
            The Puell Multiple is one of the few indicators that shows <strong>where miners cannot hold on</strong>.
            Its value is that it reads the situation of a seller you cannot see on a price chart.
            But after two structural changes — halvings and ETFs — the old reference lines (0.5 and 4.0) cannot be
            applied unchanged. Check the Puell Multiple alongside the other indicators in the
            <a href="/en/#bottom-score">bottom similarity score</a> and note the value and its source: you build your own
            reference points cycle by cycle.
          </p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is for information only and is not investment advice.
            On-chain indicators are reference values calculated from past data and do not guarantee future prices.
            Every decision and its consequences are yours.
          </div>
"""

RELATED = [
    ("GUIDE 04", "/en/guides/pi-cycle-bottom.html", "Pi Cycle Bottom: the calculation and its limits"),
    ("GUIDE 01", "/en/guides/bitcoin-mdd-bear-market.html", "Bitcoin MDD — drawdown from the high and what recovery takes"),
    ("GUIDE 05", "/en/guides/halving-cycle-etf.html", "Does the four-year halving cycle still hold in the ETF era?"),
]

ASIDE = """<div class="cta-box">
          <strong>Check it with the other bottom indicators</strong>
          <p class="small muted mt-1 mb-0">Drawdown, fear and greed and the 200-week line on one screen.</p>
          <p class="mt-1 mb-0"><a href="/en/#bottom-score">Open the bottom similarity score →</a></p>
        </div>"""
