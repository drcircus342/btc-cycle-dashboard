NUM = "08"
SLUG = "fear-greed-index.html"
KO = "fear-greed-index.html"
CATEGORY = "Technical analysis &amp; sentiment"
BADGE = "Sentiment"
DATE = "2026-12-08"
MINUTES = 9
TITLE = "Crypto Fear and Greed Index: Historical Backtest | BT Cycle"
H1 = "The Crypto Fear &amp; Greed Index: how to read it, and its limits"
OG = "The Crypto Fear &amp; Greed Index: how to read it, and its limits"
DESC = "What the Crypto Fear and Greed Index measures, every yearly extreme since 2018, why both tops printed 75, and what a historical backtest supports."
BLURB = "Every yearly extreme since 2018, why both cycle tops printed 75 and 71, and what a historical backtest can support."

BODY = """
          <p>
            The Crypto Fear &amp; Greed Index turns the market's mood into <strong>one number between 0 and 100</strong>,
            once a day. Near 0 is extreme fear, near 100 extreme greed. Its fit with contrarian strategies made it
            popular, but the record shows it is usable <strong>in one direction only</strong>. This guide shows why, with
            the numbers.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#bottom-score">See today's reading →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Open the overheat score →</a>
          </div>

          <h2 id="what">1. What the index measures</h2>
          <p>
            It does not measure price itself but <em>the reaction to price</em>: volatility (how hard price has swung
            lately), market momentum and volume (how strongly it has moved against its average), social media mentions,
            bitcoin dominance and search volume are combined into a single number. It is not an indicator of money that
            actually moved, like on-chain data or exchange flows; it measures <strong>how participants feel right
            now</strong>.
          </p>
          <p>
            The series starts on 1 February 2018. Cycles before that cannot be read with it, and that matters more than
            it sounds: the manias of 2013 and 2017 are not in this index.
          </p>

          <h2 id="bands">2. Reading the bands</h2>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Fear and Greed Index bands</caption>
              <thead>
                <tr><th scope="col">Band</th><th scope="col">Meaning</th><th scope="col">Common misreading</th></tr>
              </thead>
              <tbody>
                <tr><td>0–25</td><td>Extreme fear</td><td>Not "a bottom" but "fear is extreme"</td></tr>
                <tr><td>26–46</td><td>Fear</td><td>Lingers for a long time in a downtrend</td></tr>
                <tr><td>47–53</td><td>Neutral</td><td>The band with the least information</td></tr>
                <tr><td>54–74</td><td>Greed</td><td>Close to the default state of a bull market</td></tr>
                <tr><td>75–100</td><td>Extreme greed</td><td>Used only as a top signal, it misses often</td></tr>
              </tbody>
            </table>
            <div class="table-note">Band edges follow the provider (alternative.me); other sites draw them slightly differently.</div>
          </div>
          <p>
            A single day is noisy. The index can cross from fear to greed and back within weeks, so in practice watch
            <strong>how many days in a row it stays in one band</strong> rather than the daily print.
          </p>

          <h2 id="history">3. Extreme readings since 2018</h2>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Yearly lows and highs of the Fear and Greed Index</caption>
              <thead>
                <tr><th scope="col">Year</th><th scope="col">Low</th><th scope="col">High</th><th scope="col">Character of the year</th></tr>
              </thead>
              <tbody>
                <tr><td>2018</td><td>8 (6 Feb)</td><td>74 (17 Feb)</td><td>Fear dominated</td></tr>
                <tr><td>2019</td><td>5 (22 Aug)</td><td>95 (26 Jun)</td><td>Neutral</td></tr>
                <tr><td>2020</td><td>8 (14 Mar)</td><td>95 (1 Dec)</td><td>Neutral</td></tr>
                <tr><td>2021</td><td>10 (24 May)</td><td>95 (6 Jan)</td><td>Neutral</td></tr>
                <tr><td>2022</td><td>6 (18 Jun)</td><td>60 (28 Mar)</td><td>Fear dominated</td></tr>
                <tr><td>2023</td><td>25 (7 Jan)</td><td>75 (5 Dec)</td><td>Neutral</td></tr>
                <tr><td>2024</td><td>17 (6 Aug)</td><td>94 (22 Nov)</td><td>Greed dominated</td></tr>
                <tr><td>2025</td><td>10 (27 Feb)</td><td>84 (22 Jan)</td><td>Neutral</td></tr>
                <tr><td>2026</td><td>5 (12 Feb)</td><td>78 (22 Sep)</td><td>Fear dominated</td></tr>
              </tbody>
            </table>
            <div class="table-note">Compiled from alternative.me public records. 2026 figures are year-to-date and can change.</div>
          </div>
          <p>
            What stands out is that <strong>extreme fear appears far more often, and far deeper</strong>. Single-digit
            readings have come several times, while 95 and above cluster in 2019 and 2020–2021. In 2026 single digits
            returned, including 5 on 12 February; on 8 December the index sits at 7, in extreme fear.
          </p>

          <h2 id="tops">4. The tops never printed extreme greed</h2>
          <div class="callout callout-accent">
            <h3>Two peaks, two ordinary numbers</h3>
            <p>
              On 10 November 2021, when bitcoin set its record high, the index read <strong>75</strong>.
              At the 6 October 2025 peak it read <strong>71</strong>. Greed, both times, but not extreme.
              A "sell above 90" rule would have sold at neither top.
            </p>
          </div>
          <p>
            Why? Near a peak price has already risen for a long time, so volatility actually settles down. As the
            volatility and momentum components drift back to neutral, price sits at its high while the index stays in the
            seventies. The index measures not "how high price is" but "how violent the moves are".
          </p>
          <p>
            Near a bottom the reverse happens: sharp falls and sharp rallies keep volatility high, fear floods social
            media and search, and the index drops to single digits. That is the <strong>structural reason for the
            asymmetry</strong>.
          </p>

          <h2 id="backtest">5. What a simple historical backtest shows</h2>
          <p>
            Read the daily series as a set of hypothetical rules and the asymmetry becomes concrete.
          </p>
          <ul>
            <li><strong>"Buy at extreme fear"</strong> — single-digit readings have mostly clustered within months of past lows, and buying them and holding has usually ended higher. The catch is timing: 2026 is an example of single-digit fear lasting for months, so the first trigger was far from the final low.</li>
            <li><strong>"Sell at extreme greed"</strong> — the 90-plus readings clustered in 2019 and 2020–2021. Both cycle tops came in at 75 and 71, so this rule would have exited long before the peak, or not at all.</li>
            <li><strong>"Buy fear and sell greed"</strong> — the buy leg does most of the work. The sell leg adds little and can cut a bull market short.</li>
          </ul>
          <p>
            Treat those as descriptions of a short sample, not as test results. Nine years, two full cycles and
            overlapping daily observations do not add up to statistical proof, and the provider's weights have changed
            without notice. The honest conclusion is narrow: <strong>the index is more informative at the fear end than
            at the greed end.</strong>
          </p>

          <h2 id="how-to-use">6. Four practical rules</h2>
          <h3>① Use fear to mark a buying zone, not a buy</h3>
          <p>
            Extreme fear does not mean buy at once; it means this is the zone in which to run your staged buying plan.
            Some years, 2026 among them, keep single-digit fear going for months.
          </p>
          <h3>② Use greed to confirm, not to sell</h3>
          <p>
            Above 75, check whether the <a href="/en/guides/mvrv-z-score.html">MVRV Z-Score</a> and
            <a href="/en/guides/btc-dominance.html">dominance</a> point to overheating too. On its own the index
            clearly missed both recent tops.
          </p>
          <h3>③ Count consecutive days</h3>
          <p>
            A single 6 and thirty straight days below 20 are different events, psychologically and statistically. The
            longer the streak, the more likely the fear is already priced in.
          </p>
          <h3>④ Always add a price condition</h3>
          <p>
            "Index at 10 or below, drawdown beyond 50% and price under the 200-week line" produces fewer signals of
            better quality than the index alone.
          </p>

          <h2 id="limits">7. Limits of trusting it</h2>
          <ul>
            <li><strong>Not every component is disclosed.</strong> The provider sets the inputs and weights and can change them without notice.</li>
            <li><strong>No data before 2018.</strong> We cannot know what the index would have shown at the 2013 or 2017 tops.</li>
            <li><strong>Sentiment persists.</strong> Extreme bands can last months, which makes it a poor timing signal.</li>
            <li><strong>Volume and search data can be distorted.</strong> Social inputs are exposed to bots and manipulation.</li>
            <li><strong>It contains no future.</strong> Extreme fear does not mean price cannot fall further.</li>
          </ul>

          <h2 id="checklist">8. What to check now</h2>
          <p>
            Fourteen months after the October 2025 peak the index is stuck in extreme fear. Check ① how many days it has
            held this band, ② the drawdown from the high (the <a href="/en/#mdd">MDD calculator</a> gives it
            directly), and ③ whether the on-chain indicators are at bottom levels at the same time. Consider staged
            buying only when all three line up; until then, keep to the plan.
          </p>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only and not a recommendation to buy or
            sell any asset. The index changes daily and the figures here are reference values from public records.
            Crypto assets can lose their entire value; every decision is yours.
          </div>
"""

RELATED = [
    ("GUIDE 06", "/en/guides/mvrv-z-score.html", "MVRV Z-Score: how it is calculated, and how to read it"),
    ("GUIDE 12", "/en/guides/btc-dominance.html", "Bitcoin dominance: how to read rotation with BTC.D"),
    ("TOOL", "/en/#checklist-section", "Check it alongside the other bottom indicators"),
]

ASIDE = """<div class="cta-box">
          <strong>Sentiment plus numbers</strong>
          <p class="small muted mt-1 mb-0">The index sits beside drawdown, MVRV and the 200-week line in one checklist.</p>
          <p class="mt-1 mb-0"><a href="/en/#checklist-section">Open the checklist →</a></p>
        </div>"""
