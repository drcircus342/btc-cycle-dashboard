NUM = "21"
SLUG = "dividend-etf-monthly-income.html"
KO = "dividend-etf-monthly-income.html"
CATEGORY = "Tax &amp; accounts"
BADGE = "Dividend &amp; cashflow"
DATE = "2026-12-09"
MINUTES = 12
TITLE = "$3,000 a Month from Dividend ETFs, After Tax | BT Cycle"
H1 = "$3,000 a month from dividend ETFs, after tax"
OG = "$3,000 a month from dividend ETFs, after tax"
DESC = "The capital SCHD or JEPI needs to pay $3,000 a month after tax, the table by yield, and why JEPI's 8% is not the same money as SCHD's 3%."
BLURB = "The capital needed for $3,000 a month after tax at 3–8% yields, why JEPI's 8% is not SCHD's 3%, and where tax bites."

BODY = """
          <p>
            "Three thousand dollars a month from dividends" is a good target. The catch is that the $3,000 is
            <strong>after tax</strong>. The dividend arrives already taxed, and a US-listed ETF has tax withheld before it
            even leaves the fund. Using SCHD and JEPI yields as of 8 December 2026, this guide calculates the capital
            needed and the tax structure behind it.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/cashflow.html?preset=dividend">Open the cashflow calculator →</a>
            <a class="btn btn-sm btn-ghost" href="/en/guides/dividend-tax-isa.html">Dividend tax and the ISA →</a>
          </div>

          <h2 id="calc">1. What principal does $3,000 a month need?</h2>
          <p>
            Three steps: <strong>gross up the after-tax target</strong>, then divide by the yield. At a 15% tax rate,
            $3,000 a month is $36,000 a year net, and $36,000 ÷ 0.85 = <strong>$42,353 of gross annual dividends</strong>.
          </p>
          <div class="callout callout-accent">
            <h3>The formula</h3>
            <p class="mb-0">
              Capital needed = (target monthly after tax × 12) ÷ (1 − tax rate) ÷ dividend yield<br>
              $3,000 a month · 3.0% yield → $36,000 ÷ 0.85 ÷ 0.03 ≈ <strong>$1,411,765</strong>
            </p>
          </div>
          <p>
            One point on the yield moves the answer by tens of thousands of dollars, so "what yield do I assume" is the
            central variable. Broad dividend ETFs typically yield 2–4%; covered-call strategies 7–9%.
          </p>

          <h2 id="table">2. Capital needed by yield, and what a fixed principal pays</h2>
          <p>
            For <strong>$3,000 a month after tax</strong>, at yields of 3.0%, 3.5%, 5.0% and 8.0%. The after-tax income is
            the same in every row; only the capital changes.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Capital needed for $3,000 a month after a 15% tax rate</caption>
              <thead>
                <tr>
                  <th scope="col">Yield</th>
                  <th scope="col">Capital needed</th>
                  <th scope="col">Annual gross dividend</th>
                  <th scope="col">Annual after tax</th>
                  <th scope="col">Monthly after tax</th>
                </tr>
              </thead>
              <tbody>
                <tr><td><strong>3.0%</strong> <span class="tiny muted">near SCHD</span></td><td><strong>$1,411,765</strong></td><td>$42,353</td><td>$36,000</td><td>$3,000</td></tr>
                <tr><td><strong>3.5%</strong></td><td><strong>$1,210,084</strong></td><td>$42,353</td><td>$36,000</td><td>$3,000</td></tr>
                <tr><td><strong>5.0%</strong></td><td><strong>$847,059</strong></td><td>$42,353</td><td>$36,000</td><td>$3,000</td></tr>
                <tr><td><strong>8.0%</strong> <span class="tiny muted">near JEPI</span></td><td><strong>$529,412</strong></td><td>$42,353</td><td>$36,000</td><td>$3,000</td></tr>
              </tbody>
            </table>
            <div class="table-note">A taxable account at a 15% rate. The yield is set by the purchase price and the payout; if the dividend is cut, the same capital pays less.</div>
          </div>
          <p>
            Read the other way, here is what <strong>$500,000</strong> pays at each yield.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">After-tax income on $500,000 by yield</caption>
              <thead>
                <tr><th scope="col">Yield</th><th scope="col">Annual gross</th><th scope="col">Annual after tax</th><th scope="col">Monthly after tax</th></tr>
              </thead>
              <tbody>
                <tr><td>3.0%</td><td>$15,000</td><td>$12,750</td><td>$1,062</td></tr>
                <tr><td>3.5%</td><td>$17,500</td><td>$14,875</td><td>$1,240</td></tr>
                <tr><td>5.0%</td><td>$25,000</td><td>$21,250</td><td>$1,771</td></tr>
                <tr><td>8.0%</td><td>$40,000</td><td>$34,000</td><td>$2,833</td></tr>
              </tbody>
            </table>
            <div class="table-note">At a 4% yield $500,000 produces exactly $20,000 of gross dividends — the point at which Korea's comprehensive-taxation threshold begins.</div>
          </div>

          <h2 id="wh">3. Where the tax is taken</h2>
          <p>
            A US-listed ETF's distribution is taxed where you live, at the rate your account and income dictate. The
            default in this calculator is 15%, roughly the middle of the 0/15/20% qualified-dividend range. Three things
            decide what you actually pay.
          </p>
          <ul>
            <li><strong>The account</strong> — inside an IRA or 401(k), no tax leaves as the dividend arrives; in a Roth, the withdrawal is tax-free. In a taxable account, tax is due for the year.</li>
            <li><strong>Qualified or ordinary</strong> — ordinary, "qualified" dividends are taxed at 0/15/20% depending on bracket, provided the holding period is met. Payouts from option income and interest-like sources are taxed at your marginal rate instead.</li>
            <li><strong>Surtaxes and thresholds</strong> — the 3.8% net investment income tax applies above certain income levels, and state tax may come on top.</li>
          </ul>
          <p>
            A 15% assumption is therefore a planning number, not a promise. In a Roth IRA the rate is 0% and the capital
            needed for the same $3,000 falls to $1.2 million at a 3% yield.
          </p>
          <div class="callout">
            <h3>If you file in South Korea</h3>
            <p>
              Korean residents face 15.4% withholding (14% income tax plus local). US-listed ETF distributions are
              withheld at 15% in the US under the treaty, and because that exceeds Korea's 14% income-tax rate, no further
              Korean withholding applies below the ₩20 million financial-income threshold. Above it, comprehensive
              taxation adds the excess to other income and settles the difference in the May return.
            </p>
          </div>

          <h2 id="yield">4. SCHD and JEPI do not pay the same kind of dividend</h2>
          <p>
            As of 8 December 2026 the two funds look like this. JEPI's yield is more than twice SCHD's, and where that
            difference comes from is the point.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">SCHD and JEPI compared on yield, fee and total return</caption>
              <thead>
                <tr><th scope="col">Item</th><th scope="col">SCHD</th><th scope="col">JEPI</th></tr>
              </thead>
              <tbody>
                <tr><td>Trailing 12-month yield</td><td><strong>2.97%</strong></td><td><strong>8.16%</strong> (distribution rate 8.70%)</td></tr>
                <tr><td>Distribution frequency</td><td>Quarterly</td><td>Monthly</td></tr>
                <tr><td>Expense ratio</td><td>0.06%</td><td>0.35%</td></tr>
                <tr><td>Trailing 1-year total return</td><td>+33.49%</td><td>+6.93%</td></tr>
                <tr><td>Source of distribution</td><td>Company dividends</td><td>Dividends + option premium (may include return of capital)</td></tr>
              </tbody>
            </table>
            <div class="table-note">Close on 8 December 2026: SCHD $35.57, JEPI $56.40. Yield and distribution rate move monthly with price and payout, and differ slightly by provider.</div>
          </div>
          <p>
            JEPI's 8% is not <strong>profit the companies earned and shared out</strong>: it mixes premium from selling
            S&amp;P 500 call options with some return of capital. In a rising market the upside sold away never returns, so
            total return is lower — indeed SCHD returned 33.49% over the past year against JEPI's 6.93%.
            <strong>A high distribution rate is not the same as earning a lot.</strong>
          </p>
          <p>
            Applying 8% to the $3,000 target cuts the required capital to $529,412. But you are accepting that the capital
            itself may erode, through <strong>distribution cuts and price declines</strong>. A 3% dividend-growth ETF needs
            $1.41 million, yet holds companies that raise their dividends each year, so the income itself grows over time.
          </p>

          <h2 id="limit">5. The tax threshold changes the arithmetic</h2>
          <p>
            $42,353 of gross dividends is well above the income level at which surtaxes and higher brackets begin for most
            filers. Filling the whole target from dividends therefore <strong>always crosses a threshold</strong>, whichever
            yield you assume — and the calculation changes again at that point.
          </p>
          <ul>
            <li><strong>Below the threshold</strong> the 15% default is a fair estimate; <strong>above it</strong>, part of the income meets a higher marginal rate, or the 3.8% surtax.</li>
            <li>Tax already withheld is a prepayment, so only the <strong>difference</strong> is settled when you file.</li>
            <li>In Korea the line is ₩20 million of financial income; at a 4% yield that is ₩500 million of capital, and it turns the 15.4% rate into 20–40%.</li>
            <li>Because an IRA or Roth removes the annual tax entirely, the account decision often matters more than the fund choice.</li>
          </ul>
          <p>
            For anyone living on dividends, crossing the threshold means "the rate goes up". With salary alongside, the
            dividend is taxed at your <strong>marginal</strong> rate, so the real burden differs greatly by person. The
            tables here apply one rate; above the threshold actual income will be lower than they show.
          </p>

          <h2 id="account">6. Putting it in the right account</h2>
          <p>
            A tax-advantaged account reduces or defers the tax on the same dividend. Which account can hold the fund is the
            constraint.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Account types and how their dividend tax works</caption>
              <thead>
                <tr><th scope="col">Account</th><th scope="col">Tax on the dividend</th><th scope="col">Access</th></tr>
              </thead>
              <tbody>
                <tr><td>Taxable brokerage</td><td>Annual tax at your qualified or ordinary rate</td><td>Any time</td></tr>
                <tr><td>Traditional IRA / 401(k)</td><td>Deferred; taxed as ordinary income on withdrawal</td><td>Penalty before 59½ except in specific cases</td></tr>
                <tr><td>Roth IRA</td><td><strong>None</strong> on qualified withdrawals</td><td>Contributions accessible; earnings after 59½</td></tr>
                <tr><td>Korea pension savings / ISA</td><td>Deferred, or 9.9% separate taxation above a tax-free allowance</td><td>ISA three years; pension to age 55</td></tr>
              </tbody>
            </table>
            <div class="table-note">Plan menus differ: many 401(k) plans do not offer these funds, while a self-directed IRA usually can.</div>
          </div>
          <p>
            The practical split is to hold the highest-yielding, most tax-inefficient payouts inside the tax-advantaged
            account and the broad, low-turnover dividend fund in the taxable one. Both need money you will not spend
            immediately.
          </p>

          <h2 id="risk">7. Four risks in dividend ETFs</h2>
          <ul>
            <li><strong>Distribution cuts</strong> — lower profits mean a lower dividend, and covered-call payouts swing more. JEPI's monthly distribution rose to $0.62 a share in 2022 and later fell back to $0.34–0.45.</li>
            <li><strong>The exchange rate</strong> — a 5% move in your currency changes the income you receive by 5%, and in some years FX matters more than the yield.</li>
            <li><strong>Price moves</strong> — a 3% dividend with a 10% price fall is a negative total return. A dividend does not protect capital.</li>
            <li><strong>Return of capital</strong> — when part of a distribution is classified as ROC, tax is lower but the invested principal is smaller. An 8% distribution rate is not automatically an 8% return.</li>
          </ul>

          <h2 id="order">8. The order to do it in</h2>
          <ol>
            <li><strong>Write the target after tax.</strong> If $3,000 is your living cost, it is $3,000 after tax — and that alone moves the capital figure by roughly 20%.</li>
            <li><strong>Assume the yield conservatively.</strong> At a SCHD-like 3% you need $1.41 million; at 8% about $530,000. The higher the assumed yield, the smaller the capital looks and the larger the risk.</li>
            <li><strong>Work out the threshold first.</strong> Know the income level at which your rate jumps, and what capital produces it.</li>
            <li><strong>Fill the tax-advantaged accounts before the taxable one</strong> — and in Korea, pension savings then ISA then the ordinary account.</li>
            <li><strong>Recompute the dividend.</strong> Yield and capital change every year; change the numbers in the calculator below.</li>
          </ol>

          <h2 id="limits">9. Limits of this article</h2>
          <ul>
            <li><strong>Yields are not fixed.</strong> The 2.97% and 8.16% are trailing twelve-month figures as of 8 December 2026 and will change.</li>
            <li><strong>One tax rate is not the whole story.</strong> Above the thresholds the real burden depends on your other income, and qualified-versus-ordinary treatment decides a lot.</li>
            <li><strong>Fees and FX are excluded.</strong> Real receipts are lower by the conversion spread and the expense ratio.</li>
            <li><strong>Tax law changes.</strong> Rates, thresholds and account rules move with legislation; check before you subscribe.</li>
          </ul>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is for information only and is not investment or tax advice. The ETFs
            and figures mentioned are reference values from public sources and may differ from live prices. Dividends are
            not guaranteed and capital can be lost. Tax depends on individual circumstances, so check the tax authority's
            guidance or a qualified accountant before filing. Every investment decision and its outcome is yours.
          </div>
"""

RELATED = [
    ("GUIDE 17", "/en/guides/dividend-tax-isa.html", "South Korea's 15.4% dividend tax, the ₩20m threshold, and ISA relief"),
    ("GUIDE 23", "/en/guides/pension-isa-sp500-vs-btc-etf.html", "Pension and ISA: S&amp;P 500 vs a bitcoin spot ETF, after tax"),
    ("TOOL", "/en/cashflow.html", "Monthly dividend cashflow goal calculator"),
]

ASIDE = """<div class="cta-box">
          <strong>Change the target and the yield</strong>
          <p class="small muted mt-1 mb-0">The cashflow calculator adds contributions, DRIP and a year-by-year table.</p>
          <p class="mt-1 mb-0"><a href="/en/cashflow.html?preset=dividend">Open the calculator →</a></p>
        </div>"""
