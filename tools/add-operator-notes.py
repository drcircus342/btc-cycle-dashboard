#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add short operator observation blocks to five key guides (KO/EN)."""
import io, os

KO_MDD = """<div class="card card-quiet" style="margin-top:18px">
            <h3>운영자 메모 — 직접 계산해 본 것</h3>
            <p class="small muted mb-0">
              이 사이트는 장중 고점·저점 기준으로 낙폭을 계산합니다. 2026년 12월 5일 저점 $40,832를 넣으면 -67.6%가 되고,
              12월 11일 현재가 $47,010으로 다시 계산하면 -62.7%입니다. 같은 구간을 일봉 종가로 계산하면 낙폭이 1~2%p 작게 나옵니다
              (11월 22일 종가 기준 -53%대, 장중 기준 -56.3%). 표에 적힌 숫자를 다른 사이트와 비교할 때 이 차이를 먼저 확인하세요.
            </p>
          </div>

          """
EN_MDD = """<div class="card card-quiet" style="margin-top:18px">
            <h3>Operator note — what we calculated ourselves</h3>
            <p class="small muted mb-0">
              This site measures drawdowns on intraday highs and lows. With the 5 December 2026 low of $40,832 the drawdown is
              -67.6%; recomputed with the 11 December price of $47,010 it is -62.7%. Measured on daily closes over the same window,
              the drawdown comes out 1–2 percentage points smaller (about -53% on 22 November closes versus -56.3% intraday).
              Check that difference before comparing our figures with another site.
            </p>
          </div>

          """

KO_200 = """<div class="card card-quiet" style="margin-top:18px">
            <h3>운영자 메모 — 직접 계산해 본 것</h3>
            <p class="small muted mb-0">
              CoinMetrics 일별 가격으로 1,400일 단순이동평균을 직접 계산하면 2026년 12월 10일 선은 <strong>$68,544</strong>였습니다.
              외부 차트에서 흔히 보이는 약 $65,000보다 5% 높은데, 계산 창(200주 vs 1,400일)과 주봉 마감 시각 차이입니다.
              같은 날 가격 $47,010으로 배수는 0.69배, 12월 5일 저점 $40,832로는 0.60배였습니다.
            </p>
          </div>

          """
EN_200 = """<div class="card card-quiet" style="margin-top:18px">
            <h3>Operator note — what we calculated ourselves</h3>
            <p class="small muted mb-0">
              Computing the 1,400-day simple moving average from daily CoinMetrics prices gives <strong>$68,544</strong> on
              10 December 2026, about 5% above the ~$65,000 often quoted on other charts — a difference of window
              (200 weeks vs 1,400 days) and weekly close timing. With the same-day price of $47,010 the multiple is 0.69×;
              at the 5 December low of $40,832 it was 0.60×.
            </p>
          </div>

          """

KO_FNG = """<div class="card card-quiet" style="margin-top:18px">
            <h3>운영자 메모 — 직접 확인한 것</h3>
            <p class="small muted mb-0">
              공포·탐욕지수는 하루 한 번 갱신되고, 주말에는 값이 비는 경우가 있습니다. 이 사이트는 값을 받지 못하면
              마지막 확인값과 그 시각을 함께 표시합니다. 2026년 12월 11일 조회에서 지수는 5(극단적 공포)였고,
              같은 날 MVRV Z는 -0.14였습니다. 두 지표가 같은 방향(저평가)을 가리키는지 확인하는 용도로 씁니다.
            </p>
          </div>

          """
EN_FNG = """<div class="card card-quiet" style="margin-top:18px">
            <h3>Operator note — what we checked ourselves</h3>
            <p class="small muted mb-0">
              The Fear &amp; Greed Index updates once a day and can be blank at weekends. When a value cannot be fetched, this site
              shows the last confirmed value with the time it was confirmed. On 11 December 2026 the index read 5 (extreme fear)
              and MVRV Z read -0.14; we use them to check whether two indicators point the same way (undervalued).
            </p>
          </div>

          """

KO_HALV = """<div class="card card-quiet" style="margin-top:18px">
            <h3>운영자 메모 — 백테스트에서 확인한 것</h3>
            <p class="small muted mb-0">
              “고점 후 12개월이면 바닥” 규칙을 2025년 사이클에 그대로 넣으면 신호는 2026년 10월 6일에 나옵니다.
              실제 이번 저점은 12월 5일이었으니 신호 뒤 60일을 더 기다려야 했습니다. 역대 세 번의 저점은 고점 후 363~406일이었지만
              이번은 425일이었고, 이 사이트 백테스트에서 그 60일 차이가 최종 수익률을 1~2%p 바꿨습니다.
            </p>
          </div>

          """
EN_HALV = """<div class="card card-quiet" style="margin-top:18px">
            <h3>Operator note — what the backtest shows</h3>
            <p class="small muted mb-0">
              Applying a “bottom 12 months after the peak” rule to the 2025 cycle fires on 6 October 2026.
              The actual low came on 5 December, so the rule needed 60 more days. Past lows came 363–406 days after the peak;
              this one took 425, and in our backtest that 60-day gap changed the final return by 1–2 percentage points.
            </p>
          </div>

          """

KO_PT = """<div class="card card-quiet" style="margin-top:18px">
            <h3>운영자 메모 — 모델로 다시 계산한 것</h3>
            <p class="small muted mb-0">
              이 사이트의 과열 점수 모델로 2025년 10월 고점을 다시 계산하면 65점(7종 모두 반영)입니다. 2017년 100점,
              2021년 92점과 비교하면 “고점”이라 부르기 어려운 수준이라, 분할 익절 규칙은 점수 하나가 아니라
              가격·시간 조건과 함께 쓰도록 만들었습니다. 2026년 12월 11일 현재 점수는 2/7 지표만 반영돼 참고값으로 표시하지 않습니다.
            </p>
          </div>

          """
EN_PT = """<div class="card card-quiet" style="margin-top:18px">
            <h3>Operator note — rerun on our model</h3>
            <p class="small muted mb-0">
              Scored again on this site’s model, the October 2025 peak is 65 (all seven indicators). Against 100 in 2017 and 92 in
              2021 that is hard to call a top, which is why the staged-selling rule combines price and time conditions with the score.
              As of 11 December 2026 only 2/7 indicators are filled, so the score is not shown as a reference number.
            </p>
          </div>

          """

BLOCKS = {
    'bitcoin-mdd-bear-market': (KO_MDD, EN_MDD),
    '200-week-moving-average': (KO_200, EN_200),
    'fear-greed-index': (KO_FNG, EN_FNG),
    'halving-cycle-timing': (KO_HALV, EN_HALV),
    'profit-taking-playbook': (KO_PT, EN_PT),
}

for slug, (ko, en) in BLOCKS.items():
    for lang, block in (('ko', ko), ('en', en)):
        p = ('en/guides/' if lang == 'en' else 'guides/') + slug + '.html'
        with io.open(p, encoding='utf-8') as fh:
            s = fh.read()
        anchor = '<p class="article-foot-meta">'
        assert anchor in s, p
        s = s.replace(anchor, block + anchor, 1)
        s = s.replace('<span class="upd">최종 업데이트: 2026-12-08</span>',
                      '<span class="upd">최종 업데이트: 2026-12-11</span>')
        s = s.replace('<p class="article-updated">Last updated: 2026-12-08</p>',
                      '<p class="article-updated">Last updated: 2026-12-11</p>')
        s = s.replace('"dateModified": "2026-12-08"', '"dateModified": "2026-12-11"')
        with io.open(p, 'w', encoding='utf-8') as fh:
            fh.write(s)
        print('note added', p)
