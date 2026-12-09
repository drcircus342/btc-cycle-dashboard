NUM = "09"
SLUG = "spot-etf-flows.html"
KO = "spot-etf-flows.html"
CATEGORY = "Flows &amp; macro"
BADGE = "Flows"
DATE = "2026-12-08"
MINUTES = 9
TITLE = "Bitcoin Spot ETF Flows: Creations and Redemptions | BT Cycle"
H1 = "How to read Bitcoin spot ETF flows"
OG = "How to read Bitcoin spot ETF flows"
DESC = "Creations and redemptions explained, the records since 2024, why price often leads ETF flows rather than the reverse, and four ways to read them."
BLURB = "Creations versus redemptions, the records since 2024, and why price usually leads ETF flows rather than the reverse."

BODY = """
          <p>
            Since US spot bitcoin ETFs launched in January 2024, bitcoin's demand can be checked in <strong>a number
            published every day</strong>: the money created into and redeemed out of the funds is tallied each business
            day. That is far more direct than an on-chain or sentiment indicator — but direct is not the same as
            predictive. This guide covers how flows reach price, the actual record, and which of the two comes first.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/altcoins.html">See the altcoin market tape →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/exchange-reserve-lth.html">Read the exchange-reserve guide →</a>
          </div>

          <h2 id="mechanism">1. How the ETF numbers are made</h2>
          <p>
            A spot ETF is a fund that holds bitcoin directly. When an investor buys the ETF, the issuer creates new
            shares through an authorised participant (AP) and buys the corresponding bitcoin into custody. That is a
            <strong>creation</strong>. When an investor sells, shares are redeemed and the bitcoin held is released to the
            market. That is a <strong>redemption</strong>.
          </p>
          <p>
            A day's <strong>net inflow</strong> is creations minus redemptions — roughly the value of bitcoin the ETF
            complex <em>bought</em> in the market that day. Management fees and some cash settlement are mixed in, but
            for the big picture the difference is negligible.
          </p>
          <div class="callout">
            <h3>The number is a day late</h3>
            <p>
              Issuers report after the close, so flows are usually <strong>compiled the next business day</strong>, and
              tallies are sometimes revised. What is labelled "today's ETF flow" is generally yesterday's trading.
              In practice that one-day lag is decisive.
            </p>
          </div>

          <h2 id="records">2. The record since 2024</h2>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Key records for US spot bitcoin ETFs</caption>
              <thead>
                <tr><th scope="col">Item</th><th scope="col">Value</th><th scope="col">When</th></tr>
              </thead>
              <tbody>
                <tr><td>Cumulative net inflow</td><td>About +$49.5 billion</td><td>11 Jan 2024 – 4 Dec 2026</td></tr>
                <tr><td>Total net assets</td><td>About $56 billion</td><td>4 December 2026</td></tr>
                <tr><td>Largest daily inflow</td><td>About +$1.4 billion</td><td>7 November 2024</td></tr>
                <tr><td>Largest daily outflow</td><td>About −$1.1 billion</td><td>25 February 2025</td></tr>
                <tr><td>Largest monthly inflow</td><td>About +$6.5 billion</td><td>November 2024</td></tr>
                <tr><td>Largest monthly outflow</td><td>About −$6.2 billion</td><td>November 2026</td></tr>
                <tr><td>Largest weekly outflow</td><td>About −$1.8 billion</td><td>Week to 4 December 2026</td></tr>
              </tbody>
            </table>
            <div class="table-note">All twelve US-listed spot ETFs combined. Tallies differ by a few hundred million dollars between providers.</div>
          </div>
          <p>Three structural features stand out.</p>
          <ul>
            <li><strong>Flows are not one-way.</strong> Since launch about 60% of business days have been net inflow days — which means 40% were outflow days. "ETF money keeps coming in" is half wrong.</li>
            <li><strong>It is heavily concentrated.</strong> BlackRock's IBIT has taken about $59.9 billion net, more than every other fund combined, while Grayscale's GBTC has seen over $28 billion net leave. The total is the netting of those two forces.</li>
            <li><strong>Outflows arrive short and violent.</strong> The largest outflow day is about 80% of the largest inflow day, but a month like November 2026 can lose $6.2 billion.</li>
          </ul>

          <h2 id="causality">3. Do flows lead price, or price lead flows?</h2>
          <p>
            ETF inflows are genuine buying. Causation, though, is less simple than it looks. In November 2026, bitcoin
            fell more than 20% in a month while $6.2 billion left the ETFs. Both are more likely
            <strong>reactions to the same cause</strong>: when rates or risk appetite shift, price moves first and the
            investors who see that move redeem. Outflows are often the result of a decline rather than its cause.
          </p>
          <p>
            The other direction exists too. Redemptions force the issuer to sell actual bitcoin, which adds selling
            pressure; a $500 million redemption day at a fund the size of IBIT moves the order book on its own.
            In short, <strong>it runs both ways, but in a deep decline price → flows is the stronger direction.</strong>
          </p>
          <div class="callout callout-accent">
            <h3>Which makes flows a confirmation, not a forecast</h3>
            <p>
              Some claim ETF flows lead price by a few days. There are stretches where that looks true, but two
              variables responding to one cause produce lags that appear by accident and vanish. It is safer to use flows
              to <strong>check whether real money accompanied a price move</strong> than as a prediction.
            </p>
          </div>

          <h2 id="how-to-use">4. Four ways to use them</h2>
          <h3>① Read weekly totals, not daily</h3>
          <p>
            Daily figures wobble with revisions and settlement dates. Monday-to-Friday totals are closer to a trend.
          </p>
          <h3>② Separate streaks from reversals</h3>
          <p>
            Three outflow days can be noise, but the first inflow day after two weeks of outflows is a hint of a turn.
            Do not call a trend from one inflow day.
          </p>
          <h3>③ Look for divergence from price</h3>
          <p>
            Price rising while ETF money leaves means the buying is not coming from ETFs. Price flat while large inflows
            continue means bids are building.
          </p>
          <h3>④ Watch IBIT first</h3>
          <p>
            One fund accounts for about 80% of net inflows, so the total's direction is usually IBIT's direction. That
            concentration is itself a risk: one fund's redemptions can distort the aggregate.
          </p>

          <h2 id="limits">5. What these numbers miss</h2>
          <ul>
            <li><strong>US-listed spot ETFs only.</strong> Futures ETFs, funds listed in Canada, Europe or Hong Kong, corporate treasuries and direct retail buying are all excluded.</li>
            <li><strong>Over-the-counter trades are invisible.</strong> A large buyer using OTC never appears in ETF flows.</li>
            <li><strong>Price effects and flow effects are mixed.</strong> A fall in net assets can come from redemptions or from the price; you have to separate them.</li>
            <li><strong>Reporting is late and revised.</strong> Final figures arrive days later and can change.</li>
            <li><strong>The history is short.</strong> Any rule built on roughly three years of data since 2024 has not seen two cycles.</li>
          </ul>

          <h2 id="checklist">6. What to check now</h2>
          <p>
            In the first week of December 2026 about $1.8 billion left the ETFs, after November's record $6.2 billion
            outflow. Bitcoin meanwhile sits more than 60% below its high. The things to check in this phase are
            ① whether weekly outflows are shrinking, ② whether inflows follow a price rebound, and ③ whether long-term
            holder supply is rising (covered in
            <a href="/en/guides/exchange-reserve-lth.html">exchange reserves and long-term holder supply</a>).
          </p>
          <p>
            Flows are not a cause but <strong>evidence that participation actually happened</strong>. Put that evidence
            next to price, <a href="/en/#mdd">drawdown</a> and on-chain indicators, and the quality of your judgement
            improves.
          </p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only and not a recommendation to buy or
            sell any asset or financial product. ETF flow figures vary by provider and revision date, and the values here
            are reference figures compiled from public sources. Crypto assets can lose their entire value; every decision
            is yours.
          </div>
"""

RELATED = [
    ("GUIDE 05", "/en/guides/halving-cycle-etf.html", "Does the four-year halving cycle still hold in the ETF era?"),
    ("GUIDE 13", "/en/guides/exchange-reserve-lth.html", "Exchange reserves and long-term holder supply"),
    ("GUIDE 11", "/en/guides/fomc-cpi-bitcoin.html", "FOMC and CPI days: what they do to crypto markets"),
]

ASIDE = """<div class="cta-box">
          <strong>Flows next to the price</strong>
          <p class="small muted mt-1 mb-0">The dashboard keeps drawdown and the cycle clock beside the flow data.</p>
          <p class="mt-1 mb-0"><a href="/en/#cycles">Compare past bear markets →</a></p>
        </div>"""
