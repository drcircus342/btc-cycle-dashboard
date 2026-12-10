NUM = "08"
SLUG = "fear-greed-index.html"
KO = "fear-greed-index.html"
CATEGORY = "Technical analysis &amp; sentiment"
BADGE = "Sentiment"
DATE = "2026-12-08"
MODDATE = "2026-12-10"
MINUTES = 11
TITLE = "Crypto Fear and Greed Index: Historical Backtest | BT Cycle"
H1 = "The Crypto Fear &amp; Greed Index: how to read it, and its limits"
OG = "The Crypto Fear &amp; Greed Index: how to read it, and its limits"
DESC = "What the Crypto Fear and Greed Index measures, every yearly extreme since 2018, why both tops printed 75 and 71, and what a historical backtest supports."
BLURB = "Every yearly extreme since 2018, why both cycle tops printed 75 and 71, and what a historical backtest can support."

BODY = """
          <p>
            The Crypto Fear &amp; Greed Index turns the market's mood into <strong>one number between 0 and 100</strong>,
            once a day. Near 0 is extreme fear, near 100 extreme greed. Its fit with contrarian strategies made it
            popular, but the record shows it is usable <strong>in one direction only</strong>. This guide shows why, with
            the numbers from 2018 onward, works through a composite check you can reproduce, and sets out when the
            reading misleads.
          </p>

          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#bottom-score">See today's reading →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Open the overheat score →</a>
          </div>

          <h2 id="what">1. What the index measures</h2>
          <p>
            It does not measure price itself but <em>the reaction to price</em>: volatility (how hard price has swung
            lately), market momentum and volume (how strongly it has moved against its average), social media mentions,
            bitcoin dominance and search volume are combined into a single number. The provider's published description
            gives the largest weights to volatility and to momentum and volume. It is not an indicator of money that
            actually moved, like on-chain data or exchange flows; it measures <strong>how participants feel right
            now</strong>.
          </p>
          <p>
            The series starts on 1 February 2018. Cycles before that cannot be read with it, and that matters more than
            it sounds: the manias of 2013 and 2017 are not in this index.
          </p>
          <div class="callout">
            <h3>Why the weights don't matter much</h3>
            <p>
              The components and their weights are set by the provider and can be adjusted without notice. Building a
              calculation on "volatility is 25%" is therefore fragile. What you need from this index is the
              <strong>historical distribution</strong> and its <strong>relationship to price</strong>, not the recipe.
            </p>
          </div>

          <h2 id="bands">2. Reading the bands</h2>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Fear and Greed bands and common misreadings</caption>
              <thead>
                <tr><th scope="col">Band</th><th scope="col">Meaning</th><th scope="col">Common misreading</th></tr>
              </thead>
              <tbody>
                <tr><td>0–25</td><td>Extreme fear</td><td>Not "the bottom" but "fear is extreme"</td></tr>
                <tr><td>26–46</td><td>Fear</td><td>Persists for months in a downtrend</td></tr>
                <tr><td>47–53</td><td>Neutral</td><td>The least informative band</td></tr>
                <tr><td>54–74</td><td>Greed</td><td>Close to the default state of a bull market</td></tr>
                <tr><td>75–100</td><td>Extreme greed</td><td>Used alone as a top signal it usually misses</td></tr>
              </tbody>
            </table>
            <div class="table-note">Band edges follow the provider's labels; other sites draw them slightly differently.</div>
          </div>
          <p>
            One day's number is noisy. The index can move from fear to greed and back within a few weeks. A 25 and a 26
            differ by one point but sit in different bands, so what matters is <strong>how many days the same band has
            held</strong>. A single-digit reading that persists for weeks, as in February 2026, carries far more
            information than one day at 20.
          </p>

          <h2 id="history">3. Yearly extremes since 2018</h2>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Yearly low and high of the Crypto Fear and Greed Index</caption>
              <thead>
                <tr><th scope="col">Year</th><th scope="col">Low</th><th scope="col">High</th><th scope="col">Character</th></tr>
              </thead>
              <tbody>
                <tr><td>2018</td><td>8 (6 Feb)</td><td>74 (17 Feb)</td><td>Fear-dominated</td></tr>
                <tr><td>2019</td><td>5 (22 Aug)</td><td>95 (26 Jun)</td><td>Neutral</td></tr>
                <tr><td>2020</td><td>8 (14 Mar)</td><td>95 (1 Dec)</td><td>Neutral</td></tr>
                <tr><td>2021</td><td>10 (24 May)</td><td>95 (6 Jan)</td><td>Neutral</td></tr>
                <tr><td>2022</td><td>6 (18 Jun)</td><td>60 (28 Mar)</td><td>Fear-dominated</td></tr>
                <tr><td>2023</td><td>25 (7 Jan)</td><td>75 (5 Dec)</td><td>Neutral</td></tr>
                <tr><td>2024</td><td>17 (6 Aug)</td><td>94 (22 Nov)</td><td>Greed-dominated</td></tr>
                <tr><td>2025</td><td>10 (27 Feb)</td><td>84 (22 Jan)</td><td>Neutral</td></tr>
                <tr><td>2026</td><td>5 (12 Feb)</td><td>78 (22 Sep)</td><td>Fear-dominated</td></tr>
              </tbody>
            </table>
            <div class="table-note">Compiled from alternative.me's public history. 2026 figures are year-to-date and may change.</div>
          </div>
          <p>
            The pattern is <strong>asymmetric</strong>: extreme fear appears far more often and goes far deeper than
            extreme greed. Single digits print in five of the nine years (2018, 2019, 2020, 2022 and 2026), while readings above 90 cluster in 2019 and
            2020–2021. In 2026 the index returned to single digits in February and is still there in December.
          </p>
          <p>
            A caution about the table: a year's low and high do not describe the year. 2019 and 2020 both printed 5-and-95
            style ranges; averaging them to 50 says nothing useful. "Fear-dominated" only makes sense with the position
            and duration of the extremes attached.
          </p>
          <p>
            The series is also revised daily, so a "current 7" in last month's article may be 12 today. Always quote the
            <strong>time of reading</strong>; a bare "currently in extreme fear" misleads the reader. That is why this
            site's dashboard prints the timestamp and source beside the number.
          </p>

          <h2 id="tops">4. At the tops, the index never said "extreme"</h2>
          <div class="callout callout-accent">
            <h3>Two cycle tops, two ordinary numbers</h3>
            <p>
              When Bitcoin set its all-time high on 10 November 2021 the index read <strong>75</strong>. At the 6 October
              2025 top it read <strong>71</strong>. Both are greed, neither extreme. A rule of "sell above 90" sold
              nothing at either top; a rule of "start selling at 75" fired both times.
            </p>
          </div>
          <p>
            The reason is mechanical. Near a top price has already been rising for a long time, so volatility subsides
            and momentum flattens. Volatility and momentum return toward neutral while price is at its highest — because
            the index measures <em>the violence of the move</em>, not the height of the price.
          </p>
          <p>
            At bottoms the reverse happens: crashes and snap-backs raise volatility, and fear floods social media and
            search, pushing the index into single digits. Understanding this <strong>structural asymmetry</strong> stops
            you waiting for a symmetric 90 at the top, which history says does not arrive.
          </p>

          <h2 id="stats">5. What to check before quoting a backtest</h2>
          <p>
            You will see "after extreme fear, the next 12 months averaged X%". Check three things first.
          </p>
          <ul>
            <li><strong>Overlapping samples.</strong> If extreme fear lasts three months, that produces 90 daily observations of one event. Counting them as independent inflates confidence.</li>
            <li><strong>The denominator.</strong> A statistic that does not say what share of days were at 10 or below cannot be reproduced.</li>
            <li><strong>The horizon.</strong> 30-day and 365-day returns are different claims; short windows are noisy, long windows mix in other variables.</li>
          </ul>
          <p>
            More useful than an average is the <strong>distribution</strong>: how often price was lower three and six
            months after extreme fear. That turns "waiting has a cost" into a number you can plan around. An average hides
            it completely.
          </p>

          <h2 id="how-to-use">6. Four working rules</h2>
          <h3>① Fear marks a buying zone — nothing more</h3>
          <p>
            Extreme fear is where you execute a staged plan, not a trigger to buy everything. 2026 shows single-digit
            fear can persist for months. Attach a <strong>duration condition</strong>: "25 or below for ten days → one
            third of the planned size".
          </p>
          <h3>② Greed is for confirming, not for selling everything</h3>
          <p>
            Above 75, check whether <a href="/en/guides/mvrv-z-score.html">MVRV Z-Score</a> and
            <a href="/en/guides/btc-dominance.html">dominance</a> agree that the market is stretched. Used alone the index
            missed both recent tops; as a first-stage trigger at 75 it worked twice.
          </p>
          <h3>③ Count consecutive days</h3>
          <p>
            A single 6 and thirty consecutive days at 20 or below are different events. The longer the run, the more
            likely the fear is already priced in. A four-column log — date, value, band, run length — makes this visible.
          </p>
          <h3>④ Always attach price conditions</h3>
          <p>
            "Index at 10 or below, drawdown over 50%, price below the 200-week average" cuts the number of signals and
            raises their quality. In December 2026 all three hold: single-digit fear, a
            <a href="/en/guides/bitcoin-mdd-bear-market.html">-63% drawdown</a> and price under the long average. That is
            the zone in which a plan gets executed — and, for anyone without a plan, just a frightening day.
          </p>

          <h2 id="combo">7. A composite check you can reproduce</h2>
          <p>
            Splitting the decision into three columns with points is simple and repeatable. The example uses the readings
            of 10 December 2026.
          </p>
          <div class="table-wrap">
            <table class="data prose">
              <caption class="visually-hidden">Scoring sentiment, price and trend conditions</caption>
              <thead>
                <tr><th scope="col">Condition</th><th scope="col">Reading</th><th scope="col">Met</th><th scope="col">Points</th></tr>
              </thead>
              <tbody>
                <tr><td>Sentiment: Fear &amp; Greed 10 or below</td><td>Single digits</td><td>Yes</td><td>14 / 14</td></tr>
                <tr><td>Price: drawdown 60% or more</td><td>-67.6%</td><td>Yes</td><td>16 / 20</td></tr>
                <tr><td>Trend: below the 200-week average</td><td>0.63×</td><td>Yes</td><td>14 / 16</td></tr>
                <tr class="is-current"><td><strong>Total</strong></td><td>—</td><td>3 / 3</td><td><strong>44 / 50</strong></td></tr>
              </tbody>
            </table>
            <div class="table-note">Illustrative weights. The dashboard's <a href="/en/#bottom-score">bottom similarity score</a> adds eight indicators into a 0–100 total.</div>
          </div>
          <p>
            The point is not the total but <strong>how many columns are lit</strong>. Buying everything on one lit column
            is the common error, and even with three lit you buy in stages. Write down what happens when a condition
            unlights — a drawdown recovering to -55%, say — before it happens.
          </p>

          <h2 id="limits">8. When to be careful — limits and exceptions</h2>
          <ul>
            <li><strong>Extreme bands persist for months.</strong> In 2022 and 2026, single-digit fear lasted long enough to exhaust anyone buying on it. Spread the money over time.</li>
            <li><strong>No data before 2018.</strong> We cannot know what the index read at the 2013 and 2017 tops — three cycles of evidence for a fourth.</li>
            <li><strong>Some components and weights are undisclosed.</strong> A provider change breaks comparison with past values.</li>
            <li><strong>Social and search inputs can be gamed.</strong> Bots, campaigns and advertising distort short-term readings.</li>
            <li><strong>Since the ETFs, sentiment and flows have separated.</strong> Systematic institutional inflows can hold price up while sentiment is extreme.</li>
            <li><strong>Do not move it across assets.</strong> Altcoin indices exist and behave differently; this one is a BTC measure.</li>
          </ul>

          <h2 id="faq">9. Frequently asked questions</h2>
          <div class="faq-block">
            <div class="faq-item">
              <h3>Does a reading of 5 mean the bottom is in?</h3>
              <p>No. A 5 means fear is extreme, and on 12 February 2026 a 5 was followed by lower prices. The index does not locate a bottom; it only becomes evidence when read alongside drawdown, the 200-week line and on-chain measures.</p>
            </div>
            <div class="faq-item">
              <h3>Why does the index never reach 90 at a top?</h3>
              <p>Because it measures the violence of the move, not the level of price. Near a top, volatility falls and momentum flattens. The 2021 peak read 75 and the 2025 peak 71.</p>
            </div>
            <div class="faq-item">
              <h3>Should I use the daily value or a multi-day average?</h3>
              <p>Average for band judgements, daily for spotting shocks. A single day flips bands at boundaries like 25/26. Watching how many days a band has held, plus the direction of the 7-day average, avoids most noise.</p>
            </div>
            <div class="faq-item">
              <h3>Can I trade on the index alone?</h3>
              <p>Not advised. Neither recent cycle top produced an extreme-greed reading, and extreme fear can last months. It measures one dimension — sentiment — so pair it with at least one price measure and one on-chain measure.</p>
            </div>
          </div>

          <h2 id="checklist">10. What to check now</h2>
          <p>
            Fourteen months after the October 2025 peak the index is stuck in single-digit extreme fear. Check ① how many
            days it has held this band, ② the drawdown from the high (the <a href="/en/#mdd">MDD calculator</a> gives it
            directly), and ③ whether the on-chain indicators are at bottom levels at the same time. Consider staged
            buying only when all three line up; until then, keep to the plan.
          </p>
          <div class="guide-cta">
            <a class="btn btn-sm" href="/en/#bottom-score">Open the bottom similarity score →</a>
            <a class="btn btn-sm btn-ghost" href="/en/peak.html">Overheat score and staged selling →</a>
            <a class="btn btn-sm btn-ghost" href="/en/strategies.html">Compare eight strategies →</a>
          </div>

          <div class="disclaimer-box">
            <strong>Important</strong> — This article is analysis for information only and not a recommendation to buy or
            sell any asset. The index changes daily and the figures here are reference values from public records.
            Crypto assets can lose their entire value; every decision is yours.
          </div>
"""

RELATED = [
    ("GUIDE 06", "/en/guides/mvrv-z-score.html", "MVRV Z-Score: how it is calculated, and how to read it"),
    ("GUIDE 12", "/en/guides/btc-dominance.html", "Bitcoin dominance: how to read rotation with BTC.D"),
    ("GUIDE 07", "/en/guides/200-week-moving-average.html", "The 200-week moving average, read properly"),
    ("GUIDE 01", "/en/guides/bitcoin-mdd-bear-market.html", "Bitcoin MDD: drawdown and what recovery takes"),
    ("TOOL", "/en/#bottom-score", "Check it alongside the other bottom indicators"),
]


ASIDE = """<div class="cta-box">
          <strong>Sentiment plus numbers</strong>
          <p class="small muted mt-1 mb-0">The index sits beside drawdown, MVRV and the 200-week line in one checklist.</p>
          <p class="mt-1 mb-0"><a href="/en/#bottom-score">Open the similarity score →</a></p>
        </div>"""
