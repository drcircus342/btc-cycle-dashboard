NUM = "16"
SLUG = "btc-etf-vs-spot.html"
KO = "btc-etf-vs-spot.html"
CATEGORY = "Tax &amp; accounts"
BADGE = "Product comparison"
DATE = "2026-12-08"
MINUTES = 11
TITLE = "Bitcoin Spot vs US Spot ETF: Fees, Tax, Custody | BT Cycle"
H1 = "Bitcoin spot vs a US spot ETF: fees, tax and custody"
OG = "Bitcoin spot vs a US spot ETF: fees, tax and custody"
DESC = "Fees from 0.14% to 1.50%, custody risk, and how a Korean resident's tax separates direct bitcoin from a US-listed ETF, with a US note."
BLURB = "Expense ratios from 0.14% to 1.50%, custody risk, and how South Korea taxes direct bitcoin versus a US-listed ETF."

BODY = """
          <p>
            Buying the same bitcoin <strong>directly on an exchange and moving it to a wallet</strong> and
            <strong>buying a US-listed spot ETF in a brokerage account</strong> have completely different cost
            structures. An ETF charges 0.14–0.25% a year but carries no private-key burden; holding directly costs no fee
            but brings capital-gains tax and the duty of custody. This guide compares the two on one basis and sets out who
            each suits.
          </p>
          <p class="small muted">
            Written from the position of an investor resident in <strong>South Korea</strong>: the tax section describes
            Korean rules, and a note at the end covers how the same choice looks in a US taxable account.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/cashflow.html">After-tax cashflow calculator →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/spot-etf-flows.html">Read the ETF flows guide →</a>
          </div>

          <h2 id="definition">1. Exactly what is being compared</h2>
          <ul>
            <li><strong>Direct spot holding</strong> — buy BTC on an exchange, keep it there or move it to your own wallet and manage the private key. Trades 24 hours a day in small minimum sizes.</li>
            <li><strong>US spot ETF</strong> — funds listed on US exchanges: IBIT (BlackRock), FBTC (Fidelity), BITB (Bitwise), ARKB (ARK/21Shares), GBTC (Grayscale) and others. The fund holds real bitcoin with a custodian and the investor buys shares.</li>
            <li><strong>A Korea-listed spot ETF</strong> — as of December 2026, <strong>there is none</strong>. Korean capital-market law does not admit crypto assets as underlying assets, and an amendment to allow it is under review in the National Assembly with no confirmed date.</li>
          </ul>
          <p>
            So for a Korean resident the only ETF route today is <strong>buying a US-listed ETF through an overseas-stock
            account</strong>, with trading limited to US market hours — late night to early morning in Seoul.
          </p>

          <h2 id="cost">2. Fees: the ETF charges every year, spot charges when you trade</h2>
          <p>
            An ETF expense ratio drips out of the assets for as long as you hold. Based on issuers' disclosures and SEC
            filings in November 2026, US spot bitcoin ETF expense ratios range from <strong>0.14% to 1.50%</strong> a year.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Annual expense ratios of major US spot bitcoin ETFs</caption>
              <thead>
                <tr><th scope="col">Ticker</th><th scope="col">Issuer</th><th scope="col">Annual fee</th><th scope="col">Note</th></tr>
              </thead>
              <tbody>
                <tr><td>MSBT</td><td>Morgan Stanley</td><td>0.14%</td><td>Listed April 2026, the lowest</td></tr>
                <tr><td>BTC</td><td>Grayscale Mini</td><td>0.15%</td><td>The cheap version of GBTC</td></tr>
                <tr><td>EZBC</td><td>Franklin</td><td>0.19%</td><td>—</td></tr>
                <tr><td>BITB · HODL</td><td>Bitwise · VanEck</td><td>0.20%</td><td>—</td></tr>
                <tr><td>ARKB</td><td>ARK · 21Shares</td><td>0.21%</td><td>—</td></tr>
                <tr><td>IBIT · FBTC</td><td>BlackRock · Fidelity</td><td>0.25%</td><td>Largest by volume and net assets</td></tr>
                <tr><td>GBTC</td><td>Grayscale</td><td>1.50%</td><td>A converted trust; the most expensive</td></tr>
              </tbody>
            </table>
            <div class="table-note">Per issuer disclosures, November 2026. Fees can change by notice, and most launch-period waivers have ended.</div>
          </div>
          <p>
            Small numbers compound. On $10,000 held for ten years a 0.25% fee takes about $247, 0.14% about $139 and
            1.50% about $1,390 — more as the price rises. Spot trading instead incurs exchange fees when you buy and sell
            (typically 0.04–0.25% at Korean won exchanges) plus the spread, and nothing while you hold.
          </p>
          <div class="callout">
            <h3>On cost alone</h3>
            <p>
              For a <strong>ten-year-plus hold</strong> the ETF fee matters more; for <strong>frequent or small
              trades</strong> the spot fee does. But the real gap between the two is in tax and custody, not fees.
            </p>
          </div>

          <h2 id="tax">3. Tax: two different regimes</h2>
          <p>
            For a Korean resident the two sit under different tax codes. As of December 2026:
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Tax treatment of direct bitcoin and a US spot ETF in South Korea</caption>
              <thead>
                <tr><th scope="col">Item</th><th scope="col">Direct spot holding</th><th scope="col">US spot ETF</th></tr>
              </thead>
              <tbody>
                <tr><td>Gains on sale</td><td>Crypto-asset income tax, <strong>scheduled for 1 January 2029</strong> after a postponement vote (2 Dec 2026), not yet promulgated</td><td>Overseas-stock capital gains tax, <strong>22%</strong> including local tax</td></tr>
                <tr><td>Annual deduction</td><td>₩2.5 million</td><td>₩2.5 million, shared with other overseas stocks and funds</td></tr>
                <tr><td>Loss offsetting</td><td>Within the same year; three-year loss carry-forward planned</td><td>Within overseas assets in the same year; no carry-forward</td></tr>
                <tr><td>Filing</td><td>Self-assessed by May of the following year</td><td>Self-assessed by May of the following year</td></tr>
                <tr><td>Distributions</td><td>None</td><td>Spot ETFs are mostly non-distributing (no dividend)</td></tr>
              </tbody>
            </table>
            <div class="table-note">
              The income-tax amendment postponing crypto taxation to 2029 passed the National Assembly on 2 December 2026 and awaits promulgation.
              Until it is promulgated, the statute's effective date remains 1 January 2027, so check again at the moment you sell.
            </div>
          </div>
          <p>
            One difference matters most: <strong>spot taxation keeps being deferred while the ETF is already taxed</strong>.
            Sell an ETF at a profit today and you report and pay 22% the following May. Sell spot bitcoin before the tax
            starts and the gain is outside the regime. The postponement to January 2029 has passed the Assembly but is not
            yet promulgated, so it has to be read together with the 2027 date in the current statute. When the tax starts,
            a deemed acquisition value (currently planned as the market price on 31 December 2028) will apply, so check how
            coins bought earlier are valued.
          </p>

          <h3>When ₩10 million becomes ₩20 million</h3>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Cost comparison assuming a doubling over five years</caption>
              <thead>
                <tr><th scope="col">Item</th><th scope="col">Direct spot holding</th><th scope="col">US ETF (0.25% fee)</th></tr>
              </thead>
              <tbody>
                <tr><td>Value</td><td>₩20,000,000</td><td>₩20,000,000</td></tr>
                <tr><td>Fees and trading costs</td><td>About ₩15,000 (0.1% round trip)</td><td>About ₩125,000 (five years cumulative)</td></tr>
                <tr><td>Capital gains tax</td><td>₩1.65 million if sold after 2029</td><td>₩1.65 million</td></tr>
                <tr><td>Net proceeds</td><td>About ₩18.33 million</td><td>About ₩18.22 million</td></tr>
              </tbody>
            </table>
            <div class="table-note">Simple calculation with the ₩2.5 million deduction. FX, fee differences and distributions are excluded.</div>
          </div>
          <p>
            Once the tax rates coincide the difference is about ₩100,000. But because the <strong>timing of taxation
            differs</strong>, whether you sell this year or hold a few more changes the real burden substantially. Do not
            decide from the rate alone: decide first <strong>when you will sell</strong>.
          </p>

          <h2 id="custody">4. Custody: who holds the private key</h2>
          <p>
            The biggest risk of holding spot bitcoin is not price but custody. Left on an exchange you carry exchange
            failure, hacking and withdrawal-suspension risk; moved to your own wallet you carry key loss and phishing risk.
            You cannot avoid both; you choose which to carry.
          </p>
          <p>
            An ETF has no private key. A custodian holds the coin (Coinbase Custody for IBIT, Fidelity Digital Assets for
            FBTC, and so on) and the issuer publishes holdings daily. In exchange you carry
            <strong>the credit risk of the issuer and the custodian</strong>. As a regulated product there is a supervisory
            route if something goes wrong, but no principal guarantee.
          </p>
          <ul>
            <li><strong>On an exchange</strong> — convenient, exposed to exchange risk. Korean won exchanges are subject to real-name account rules and investor-protection law.</li>
            <li><strong>Own wallet (cold storage)</strong> — you hold the key, and losing it is effectively permanent. A procedure such as splitting the seed phrase across two locations is part of the job.</li>
            <li><strong>ETF</strong> — held in a brokerage account, under the same protection framework as other securities accounts if the broker fails, but the fund's own price still moves.</li>
          </ul>

          <h2 id="access">5. Access and convenience</h2>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Convenience of holding spot versus an ETF</caption>
              <thead>
                <tr><th scope="col">Item</th><th scope="col">Direct spot holding</th><th scope="col">US spot ETF</th></tr>
              </thead>
              <tbody>
                <tr><td>Trading hours</td><td>24 hours, every day</td><td>US market hours (night in Seoul)</td></tr>
                <tr><td>Minimum size</td><td>A few thousand won</td><td>One share (hundreds of thousands of won)</td></tr>
                <tr><td>Automatic saving</td><td>Exchange auto-buy plans</td><td>Broker savings plans (limited)</td></tr>
                <tr><td>Pension or ISA account</td><td>Not allowed</td><td>Not allowed, because no Korea-listed ETF exists</td></tr>
                <tr><td>Price tracking</td><td>Prices differ by exchange (the "kimchi premium")</td><td>Premium or discount to NAV</td></tr>
                <tr><td>Currency</td><td>Trade directly in won</td><td>Requires USD, so FX exposure</td></tr>
              </tbody>
            </table>
            <div class="table-note">A Korea-listed spot bitcoin ETF would change what pension and ISA accounts can hold, but as of December 2026 that is still under discussion.</div>
          </div>
          <p>
            An ETF is <strong>bought and sold in dollars, so the exchange rate adds to the return.</strong> If bitcoin rises
            10% and the won rises 5%, the won return shrinks to about 5%; if the dollar rises, the won value grows even
            with bitcoin flat. Spot bought via a stablecoin has the same exposure, while won-denominated trading removes
            that variable.
          </p>

          <h2 id="choose">6. Who should choose which</h2>
          <div class="grid grid-2">
            <div class="card card-quiet">
              <h3>The ETF fits if you…</h3>
              <ul class="small">
                <li>want bitcoin at <strong>5–10% of total assets</strong> and rebalance</li>
                <li>worry more about key-management mistakes (loss, phishing)</li>
                <li>save monthly but want <strong>all records in one brokerage account</strong></li>
                <li>prefer to settle tax once a year in May</li>
              </ul>
            </div>
            <div class="card card-quiet">
              <h3>Spot fits if you…</h3>
              <ul class="small">
                <li>need to trade at any hour</li>
                <li>buy small amounts often or use automatic saving</li>
                <li>want to use the untaxed window before the crypto tax starts (check the effective date)</li>
                <li>can manage exchange and wallet security procedures yourself</li>
              </ul>
            </div>
          </div>
          <p>
            The most common mistake is <strong>deciding on fees alone</strong>. A 0.1-point difference is about 1% over ten
            years. A difference in tax timing, the exchange rate or a custody accident changes the outcome by several to
            tens of percent in one go. Before deciding, write down ① your holding period, ② the tax law at the point of
            sale, ③ your ability to manage keys, ④ whether you accept FX exposure.
          </p>

          <div class="callout">
            <h3>If you invest from the United States</h3>
            <p>
              In a US taxable account, bitcoin held directly and a US-listed spot ETF are both taxed when you sell: gains
              on assets held over a year qualify for the 0/15/20% long-term rates, shorter holds are taxed as ordinary
              income. Holding either inside an IRA or 401(k) defers or removes that tax, but plan menus differ and many do
              not offer spot crypto funds. There is no Korean-style annual deduction, and your state may tax the gain
              separately.
            </p>
          </div>

          <h2 id="limits">7. Limits of this comparison</h2>
          <ul>
            <li><strong>Tax law changes.</strong> The crypto-tax start date and ETF treatment depend on legislation; this article reflects 8 December 2026.</li>
            <li><strong>ETF fees change.</strong> Launch waivers, cuts and issuer changes happen.</li>
            <li><strong>The return examples are simplified.</strong> Fees, FX, slippage and distributions are not all included.</li>
            <li><strong>Whether Korea will list a spot ETF is undecided.</strong> If it does, pension and ISA options change the comparison.</li>
            <li><strong>This is information, not advice.</strong> Take tax questions to a licensed accountant.</li>
          </ul>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is an information comparison, not a recommendation to buy or sell any
            product, investment or tax advice. Rules and fees change; check the issuer's disclosure and the tax
            authority's guidance before trading. Crypto assets can lose their entire value; every decision is yours.
          </div>
"""

RELATED = [
    ("GUIDE 17", "/en/guides/dividend-tax-isa.html", "Dividend tax and Korea's ISA and pension accounts"),
    ("GUIDE 09", "/en/guides/spot-etf-flows.html", "How to read Bitcoin spot ETF flows"),
    ("GUIDE 20", "/en/guides/dca-vs-dip-buying.html", "DCA vs buying the crash: 624 weeks of data"),
]

ASIDE = """<div class="cta-box">
          <strong>Tax changes the answer</strong>
          <p class="small muted mt-1 mb-0">Run the after-tax cashflow to see what actually reaches your account.</p>
          <p class="mt-1 mb-0"><a href="/en/cashflow.html">Open the cashflow calculator →</a></p>
        </div>"""
