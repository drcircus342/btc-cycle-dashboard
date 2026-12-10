# ₿ 비트사이클 (BTCYCLE) — 비트코인 저점·사이클 대시보드

비트코인의 **현재가·가격 흐름 그래프·MDD(최대 낙폭)·역대 저점과 겹쳐 보는 낙폭 차트·피보나치 목표가**를
한 화면에서 제공하는 무료 정적 웹사이트입니다. 반감기 페이지에는 −500~+500일 사이클 겹치기 차트와
구간별(전 500일 → 반감기 / → 후 500일) 상승 배수 카드,
고점 예측 페이지에는 예측 배수에 따라 장면이 바뀌는 **만화 공유 이미지**가 있습니다. 서버·DB·빌드 도구가 필요 없습니다.

- 기술 구성: HTML5 + 순수 CSS + Vanilla JS (프레임워크·번들러 없음)
- 시세: CoinGecko 공개 API (브라우저에서 직접 호출, 실패 시 캐시 → 내장 기준값 순으로 대체)
- 언어: 한국어 + 영어(/en/, USD 기본). 영문 페이지는 `tools/build-en-js.py`가 한국어 스크립트에서 생성합니다.
- 배포: Vercel 또는 Cloudflare Pages에 폴더째 올리면 끝

---

## 1. 폴더 구조

```
btc-cycle-dashboard/
├── index.html                      메인 대시보드 (가격 흐름 차트·저점 비교 차트·MDD·피보나치)
├── about.html                      소개·데이터 출처·면책 고지
├── privacy.html                    개인정보처리방침 (AdSense 쿠키 안내 포함)
├── contact.html                    문의 안내
├── 404.html                        오류 페이지
├── cashflow.html                   월배당 현금흐름 목표 계산기 (역산·시뮬레이터)
├── peak.html                       고점 예측 대시보드 (과열 점수·배수·피보나치 확장·분할 익절)
├── halving.html                    반감기 카운트다운·4년 사이클·사이클 백테스트
├── altcoins.html                   알트코인 시총 TOP 30·최근 10일 수익률·투자 주의
├── guides/
│   ├── index.html                  가이드 목록 (23편)
│   ├── bitcoin-mdd-bear-market.html    역대 약세장 MDD 분석
│   ├── fibonacci-retracement.html      피보나치 되돌림 계산법
│   ├── puell-multiple.html             퓨엘 멀티플·채굴자 항복
│   ├── pi-cycle-bottom.html            파이 사이클 바텀 원리와 한계
│   ├── halving-cycle-etf.html          반감기 사이클과 ETF 시대
│   ├── mvrv-z-score.html               MVRV Z-Score 읽는 법
│   ├── 200-week-moving-average.html    200주 이동평균선
│   ├── fear-greed-index.html           공포·탐욕 지수 활용법
│   ├── spot-etf-flows.html             현물 ETF 자금 흐름
│   ├── dxy-bitcoin.html                달러 인덱스와 비트코인
│   ├── fomc-cpi-bitcoin.html           FOMC·CPI 발표와 시장 반응
│   ├── btc-dominance.html              비트코인 도미넌스
│   ├── exchange-reserve-lth.html       거래소 보유량·장기 보유자
│   ├── dca-vs-lump-sum.html            분할 매수 vs 일시 매수
│   ├── cycle-return-multiple.html      사이클별 상승 배수
│   ├── btc-etf-vs-spot.html            현물 직접 보유 vs 미국 현물 ETF
│   ├── dividend-tax-isa.html           배당소득세·종합과세·ISA 절세
│   ├── halving-cycle-timing.html       반감기 12~18개월 사이클과 전환 신호
│   ├── profit-taking-playbook.html     고점 분할 익절 3단계 매뉴얼
│   └── dca-vs-dip-buying.html          적립식 vs 폭락장 거치식 (실데이터)
├── en/                             영문 버전 (index·peak·cashflow·strategies·halving·altcoins)
│   ├── index.html                  Bitcoin Cycle Bottom Dashboard
│   ├── peak.html                   Peak Predictor (7지표 과열 점수)
│   ├── cashflow.html               Cashflow Goal Calculator (USD, 세율 조정)
│   ├── strategies.html             Strategies + 624주 백테스터 (USD)
│   ├── halving.html                Halving countdown & 4-year cycle backtest
│   ├── altcoins.html               Altcoin top 30 & 10-day returns
│   ├── guides/                     영문 가이드 23편 + 허브 (tools/build-en-guides.py 산출물)
│   └── assets/js/                  영문 스크립트 (빌드 산출물)
├── assets/
│   ├── css/style.css               전체 스타일 (다크 테마, 반응형)
│   ├── data/btc-history.json       백테스트용 비트코인 주봉 종가 + 파생 지표 (2015.01~)
│   ├── data/altcoins-snapshot.json 알트코인 30+6개 시총·가격·10일 전 종가 (빌드 시 생성)
│   ├── data/btc-dominance.json     비트코인 도미넌스 주간 표본 2013.04~ (빌드 시 생성)
│   ├── js/fx.js                    원/달러 환율 공유 캐시 (localStorage 10분 TTL, 모든 페이지 동일 값)
│   ├── js/analytics.js             GA4 이벤트 공통 연결 (tool_open·calculator_submit·guide_click 등, PII 없음)
│   ├── js/btc-data.js              시세 로더 + 포맷터 (fallback/cache 처리, 데이터 상태 문구)
│   ├── js/dashboard.js             계산기 로직 (MDD·피보나치·사이클 표)
│   ├── js/cashflow.js              현금흐름 계산기 로직 (역산·시뮬레이션·SVG 차트)
│   ├── js/peak.js                  고점 예측 로직 (과열 점수·자동 조회·배수·피보나치·분할 익절)
│   ├── js/backtest.js              전략 백테스팅 시뮬레이터 (주봉 규칙·TWR 수익률·SVG 차트)
│   ├── js/halving.js               반감기 카운트다운·사이클 시계·정규화 차트
│   ├── js/altcoins.js              알트코인 TOP 30 (실시간 1회 호출 + 스냅샷 기준가)
│   ├── js/common.js                공통 UI + 천단위 콤마 입력(BCNum) + 차트 도우미(BCChart)
│   ├── js/price-chart.js           대시보드 상단 '가격 흐름 위의 지금 위치' 차트 (이번 사이클/전체 11년)
│   ├── js/bottom-chart.js          역대 고점 이후 낙폭 궤적을 겹친 차트 (2014–15·2017–18·2021–22·지금)
│   ├── js/dominance-chart.js       알트코인 페이지 비트코인 도미넌스 추이 차트 (주간 표본 + 실시간 연결)
│   ├── js/halving-window.js        반감기 −500~+500일 겹치기 차트 (500일 전=1.0배 · 구간 상승 배수 카드)
│   ├── js/peak-comic.js            고점 예측 만화 공유 이미지 (4구간 장면 · 1080/1200 PNG · 공유 버튼)
│   ├── js/gold-btc.js              금 × 비트코인 고점 예측 (BTC/Gold 비율·금 시총 점유율 시뮬레이터, PAX Gold 시세)
│   └── img/ favicon.svg, og-cover.png
├── tools/build-btc-history.py      btc-history.json 재생성 스크립트 (Bitstamp·ECB 환율)
├── tools/build-en-js.py            영문 스크립트 생성 (한국어 원본 + 문자열 매핑)
├── tools/build-en-guides.py        영문 가이드·/en/guides/ 허브 생성 (공통 head·footer·목차·관련 글)
├── tools/en_guides/                영문 가이드 본문 모음 — 번역 1편당 모듈 1개(g03.py~g23.py)
├── tools/build-altcoins-snapshot.py  알트코인 스냅샷·10일 전 종가 갱신
├── tools/build-btc-dominance.py    btc-dominance.json 재생성 (CoinMarketCap 주간 표본)
├── tools/add-altcoins-nav.py       알트코인 내비·푸터 링크 일괄 연결 (1회 실행)
├── qa/check_pages.py               콘솔·가로 넘침·기능 점검 (헤드리스 Chromium)
├── qa/check_comic_2026_12_10.py    이번 개편 점검 (ko/en/차트/만화/콤마 입력, 샘플 PNG는 qa/comic/)
├── qa/check_en_guides.py           영문 가이드·API 실패 문구·광고 자리 숨김 점검
├── qa/check_en_full.py             영문 23편·도구 페이지 1440/390px 넘침·JS·링크·현금흐름 프리셋 점검
├── qa/check_2026_12_10.py          낙폭 기준·공통 환율·고점 경고·세금 안내·GA4·작성자/방침 점검 (ko/en/checks 3그룹)
├── qa/check_2026_12_10_guides.py   46편 날짜·1줄 고지·본문 분량·FAQ 스키마 일치·sitemap·CLS 점검 (static/cls)
├── qa/apply_ko_guides.py           한국어 23편에 화면 날짜·고지를 넣고 핵심 5편 본문 교체 (멱등)
├── qa/sync_faq_schema.py           한국어 가이드 FAQPage JSON-LD를 본문 .faq-item과 글자 단위로 일치
├── qa/apply_en_guides.py           영문 손글 4편 본문·PAGES 날짜/FAQ 교체 (1회 실행 후 삭제 가능)
├── qa/cls_probe.py                 외부 API를 늦춰 CLS(레이아웃 이동)를 재는 실측 도구
├── qa/check_nav_live.py            내비 768/900px·실시간 시세 경로 점검
├── qa/check_gold_btc_2026_12_10.py 금 × 비트코인 섹션 점검 (레이아웃·실시간 금값·콤마 입력·계산, 샘플 PNG는 qa/gold-btc/)
├── qa/check_altcoins.py            알트코인 페이지 데이터·렌더·상호작용 점검
├── qa/check_bottom_compare.py      저점 비교 차트 360~410일 띠·배지·위기 사건 마커 점검 (1440/390 샘플 PNG는 qa/bottom-compare/)
├── sitemap.xml / robots.txt / ads.txt
└── README.md
```

영문 페이지를 수정할 때는 `assets/js/`의 한국어 원본을 고친 뒤 `python3 tools/build-en-js.py`로
`en/assets/js/`를 다시 생성합니다. 다만 **`en/assets/js/cashflow.js`는 이 스크립트가 덮어쓰지 않습니다**
(미국 계좌·세금 프리셋이 들어 있어 영문 파일을 직접 관리). HTML 문구는 `en/*.html`에서 직접 관리합니다.

영문 가이드는 두 갈래로 관리합니다. 번역 18편은 `tools/en_guides/gNN.py` 모듈 하나에
제목·설명·본문(`BODY`)·관련 글·사이드바를 담고, 원래 손으로 쓴 5편은 `tools/build-en-guides.py`의
본문 상수를 그대로 씁니다. 어느 쪽이든 파일을 고친 뒤

```bash
python3 tools/build-en-guides.py     # en/guides/ 23편 + 허브 재생성
python3 tools/build-en-js.py         # 영문 스크립트 재생성 (cashflow.js 제외)
LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu python3 qa/check_en_full.py
```

를 실행합니다. 새 번역을 추가하려면 `tools/en_guides/gNN.py`를 하나 더 만들면 허브 카드까지 자동으로 붙습니다
(`NUM`이 정렬 순서, `CATEGORY`가 허브 묶음).

### 기준 저점 $40,832(2026.12.05) 일괄 반영 (2026-12-10)

- 이번 사이클 기준 저점을 `$46,159 (2026.12.08)`에서 장중 최저 **`$40,832 (2026.12.05)`**로 바꾸고 파생
  숫자를 모두 다시 계산했습니다: MDD `-67.6%`, 고점 회복 `+208.8%`, 파동 폭 `$85,248`, 고점→저점 `425일`,
  피보나치 0.382 `$73,397` · 0.618 `$93,515` · 1.618 확장 `$178,763`, 3배 목표 `$122,496`.
- 값이 사는 곳: `CYCLE`(dashboard.js) · `CYCLE_LOW`(peak.js) · `HALVINGS`(halving.js), index·peak·halving
  한/영 페이지, 가이드 8편 + 생성 소스(`tools/build-en-guides.py`, `tools/en_guides/g05·g08·g15·g23`,
  `qa/build/ko-*.html`).
- `bottom-chart.js`의 주봉 **종가** 기준 값(`지금 -63.2%`)은 그대로 둡니다. 장중 저점 기준과 다른 잣대라
  각주에 이미 종가 기준이라고 적혀 있습니다.
- 재생성: `tools/build-en-js.py` · `tools/build-en-guides.py` · `qa/apply_ko_guides.py`.

### 반감기 −500일 기준 상승 배수 (2026-12-10)

- `halving.html` 02-2 · Halving Window를 **반감기 500일 전 주봉 종가 = 1.0배** 기준으로 바꿨습니다.
  세로값이 곧 '500일 전 대비 배수'라, 선이 반감기 지점에서 닿는 값이 **전 500일 → 반감기**,
  오른쪽 끝 값이 **전 500일 → 후 500일 전체** 배수입니다.
- 사이클별 값(주봉 종가): 2차 `$236.5(2015.02.22) → $658.3 → $8,017(2017.11.19)` = `×2.78` · `×12.18` · 전체 `×33.9`,
  3차 `$3,836 → $8,731 → $43,205(2021.09.26)` = `×2.28` · `×4.95` · 전체 `×11.26`,
  4차 `$17,114 → $65,749 → $108,269(2025.08.31)` = `×3.84` · `×1.65` · 전체 `×6.33`.
  500일 전·후 값은 그날에 가장 가까운 주봉(최대 4일 차), 반감기 값은 위 사이클 표와 같은 반감기 직전 주봉입니다.
- 차트 아래에 사이클별 요약 카드(`#hwSums`, `assets/css/style.css`의 `.hw-sum*`)를 붙였고,
  1차는 공개 주봉이 없어 범례 문구(반감기 $12.35 → 고점 $1,163, 94배)로만 남겼습니다.
- 검증: `qa/check_halving_window.py`(값 독립 재계산 + 라벨 겹침·가로 넘침 0) · `qa/check_comic_2026_12_10.py` · `qa/check_halving.py`.

### 그래프·만화 공유·콤마 입력 (2026-12-10)

- **가격 흐름 차트** — 대시보드 히어로와 저점 유사도 점수판 아래에 SVG 차트 두 개를 붙였습니다.
  오른쪽 위 탭으로 *이번 사이클 / 전체 11년*을 바꾸며, 현재가는 파란 점선·마커·라벨로 강조합니다.
  저점 비교 차트는 역대 고점 이후 낙폭 궤적을 겹쳐 그려 지금 위치를 과거 저점과 비교합니다.
- **반감기** — 5차 반감기의 남은 블록 수 표시를 없애고 **D-day·예상 날짜·진행률**만 남겼습니다.
  예상 날짜는 mempool.space 블록 높이와 평균 블록 시간으로 보정하며, 조회가 막히면 10분 블록 가정값을
  쓰고 그 사실을 표시합니다. 같은 페이지에 **−500일~+500일 사이클 겹치기 차트**를 추가했습니다.
- **알트코인** — 도미넌스 추이 차트(`assets/data/btc-dominance.json`, CoinMarketCap 주간 표본 2013.04~)를
  추가하고 60% 이상(비트코인 독주)·45% 이하(알트 순환매) 구간을 띠로 표시했습니다. 페이지의 실시간
  도미넌스는 CoinGecko/CoinPaprika라 산정 대상 차이가 있어 2~3%p 다를 수 있다고 문구에 적었습니다.
- **고점 예측 만화** — `#multiple`의 예측 배수에 따라 4가지 장면(차분·로켓 헬멧·불꽃 로켓·우주복)과
  말풍선이 바뀌는 만화를 Canvas로 그립니다. 1080×1080(인스타·스레드)과 1200×630(페북·링크) PNG로
  저장하거나 OS 공유 시트로 바로 보낼 수 있고, 한국어·영어 말풍선을 각각 지원합니다.
- **천단위 콤마** — `common.js`의 `BCNum`이 `input[type=number]`를 `text`로 바꿔 정수부에 콤마를 찍습니다
  (소수점·커서 위치 유지). 계산은 모두 `BCNum.parse()`/콤마 제거 파서를 거칩니다.
- **저점 체크리스트 폐지** — `#checklist-section`과 관련 스크립트·앵커를 지우고, 가이드에서 그 앵커를
  가리키던 링크는 `/#bottom-score`로 바꿨습니다.
- 점검: `LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu python3 qa/check_comic_2026_12_10.py`
  (`ko`·`en`·`comic` 그룹, 만화 샘플은 `qa/comic/`에 저장).

### 저점 비교 차트 360~410일 강조·위기 사건 마커 (2026-12-10)

- **역대 저점 360~410일 띠** — 기존 저점 비교 차트의 흐린 표시를 에메랄드 음영(투명도 0.18)과
  좌우 점선 경계로 바꾸고, 띠 바로 위에 **굵은 배지**를 올렸습니다(한 `역대 저점 360~410일`,
  영 `Historic bottoms: 360–410d`). 배지는 띠 가운데를 따라가되 차트 폭을 넘지 않게 잘라 그리므로
  390px에서도 글자가 잘리지 않습니다.
- **위기 사건 마커** — 점수 모델(8종)은 그대로 두고, 그래프 위에 역대 바닥을 만든 사건과
  지금 사이클 진행 중 사건을 세로 점선 + 번호 핀으로 표시합니다: ① 2014.02 마운트곡스 파산,
  ② 2018.11 BCH 해시전쟁(코인체크 2018.01 포함), ③ 2022.05 루나·11월 FTX 파산,
  ④ 2026.12 AI·양자 암호 공포(NSA 양자내성암호 조기 전환 권고 + 빅테크 8사 공동성명·AI 암호 해독
  루머로 사흘간 30% 넘게 급락, 12/05 저점 약 $40,906). ①②③은 각 사이클 색, ④는 진행 중
  사이클과 같은 주황색(#f7931a)입니다. 핀 번호와 같은 색·번호의 칩을 차트 아래(`#bcEvents`)에 두어
  **발생 시점(고점 후 +OO일)**과 **그 사이클의 최종 저점일(저점 OOO일)**을 구분해 읽을 수 있습니다
  (예: ① `2014.02 파산 신청(고점 후 +82일) · 이후 저점 410일`, ④ `2026.12 NSA 경고(고점 후 +423일) · 진행 중`).
  일수는 `EVENTS[].date`에서 계산해 `{d}`(사건)·`{b}`(저점) 자리에 넣으므로 날짜를 고치면 문구도 따라갑니다.
- **겹침 처리** — `지금 -63.2%` 저점 라벨은 사건 점선·핀보다 나중에(맨 위에) 그려 글자가 점선에 가리지 않고,
  저점 점에서 왼쪽으로 12px 비켜 둡니다. ④ 핀(+423일)은 360~410일 띠 오른쪽에 찍힙니다.
- 문구는 `bottom-chart.js`의 `@@BC-TX@@` 블록 하나에 모아 두었으므로, 영문은 `python3 tools/build-en-js.py`로
  다시 만들면 됩니다.
- 점검: `LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu python3 qa/check_bottom_compare.py`
  (1440/390 콘솔·넘침, 띠·경계선·배지·핀 4개·칩 4개, 배지↔핀↔현재가 라벨↔핀 번호 겹침,
  칩의 발생일·저점일 구분, ④ 핀이 띠 오른쪽인지, 글자 잘림, 스크린샷 `qa/bottom-compare/`).

### 금 × 비트코인 고점 예측 (2026-12-10)

고점 예측 페이지의 **고점 과열 체크리스트(`#checklist`)를 폐지**하고, 그 자리에 `#gold-btc` 섹션을 넣었습니다
(한국어·영문 동일 구성, 계산 로직은 `assets/js/gold-btc.js` 하나).

- **① BTC/Gold 비율** — 비트코인 1개로 바꿀 수 있는 금의 온스 수. 금 1온스 가격을 CoinGecko의
  `pax-gold`(실패 시 `tether-gold`)로 불러오고, 실패하면 최근 확인값($3,752, 2026-12-10)으로 계산하며
  배지로 *실시간 연동 / 기준 데이터 / 직접 입력*을 구분합니다. 금 가격은 직접 고칠 수 있습니다(천단위 콤마).
  사이클 고점 비율은 2017.12 **15.6 oz**, 2021.11 **36.3 oz**, 2025.10 **31.8 oz**(BTC $126,080 ÷ 금 $3,961)이고,
  지금 비율은 실시간 시세로 매번 다시 계산합니다. 목표 비율(30·36·45·50 oz 또는 직접 입력)을 고르면
  현재 금 가격 기준 예상 고점 가격이 바로 나옵니다.
- **② 금 시가총액 대비 점유율** — 지상의 금 216,000톤(69.4억 트로이온스) 가치와 비트코인 시가총액
  (유통량 약 2,012만 개)을 비교합니다. 10·15·25·50·100% 프리셋과 직접 입력으로 예상 가격과 현재가 대비
  배수를 보여 주고, 표에서 다섯 구간을 한눈에 비교할 수 있습니다.
- **③ 선행·후행 타임라인** — 금 신고가 → 안전자산·유동성 수요 → 위험선호 회복 → 비트코인 랠리 흐름과
  2019·2020·2024~25·2025.10 이후 사례를 카드로 정리했습니다. 과거 비율·시가총액 비교가 참고용
  시나리오일 뿐이라는 1줄 고지를 붙였습니다.
- 같은 페이지의 JSON-LD 설명·featureList와 히어로 요약 칩에서 체크리스트 문구를 새 섹션으로 바꿨고,
  `peak.js`·`en/assets/js/peak.js`·`tools/build-en-js.py`에서 체크리스트 코드와 번역 항목을 지웠습니다.
  `privacy.html`·`en/privacy.html`의 로컬 저장소 설명도 체크리스트 대신 계산기 입력값 기준으로 고쳤습니다.
- 점검: `LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu python3 qa/check_gold_btc_2026_12_10.py`
  (1440/390 넘침·콘솔, 금값 실시간/기준값 경로, 콤마 입력, 목표 비율·점유율 계산, 섹션 스크린샷 `qa/gold-btc/`).

### 가이드 날짜·고지·FAQ (2026-12-10)

모든 가이드(한 23편·영 23편)는 byline 아래와 본문 끝에 **최종 업데이트 날짜**(`YYYY-MM-DD`)를 보여 주고,
같은 자리에서 **1줄 고지**("이 글은 정보 제공·교육 목적이며 특정 자산의 매수·매도 권유가 아닙니다." /
"Educational reference only — not financial or investment advice.")를 반복합니다. 날짜는 JSON-LD
`dateModified`와 같아야 하며, 글을 고치면 세 곳(화면 두 곳·스키마)을 함께 갱신합니다.

- 한국어: `python3 qa/apply_ko_guides.py`로 날짜·고지를 일괄 삽입한 뒤, 본문을 고쳤으면
  `python3 qa/sync_faq_schema.py`로 FAQ 구조화데이터를 화면 문장과 다시 맞춥니다.
- 영문: 모듈(`tools/en_guides/gNN.py`)은 `DATE`(발행)·`MODDATE`(수정)를 쓰고, FAQPage는 본문의
  `.faq-item` 블록에서 자동 생성됩니다. 그래서 화면 질문과 스키마 질문이 어긋날 수 없습니다.
- 핵심 5편(MDD·200주선·공포탐욕·반감기 시점·분할 익절)은 2026-12-10에 본문을 1,500~2,500단어로
  보강했고 `dateModified`·`sitemap.xml` `lastmod`를 같은 날짜로 올렸습니다.

### 레이아웃 이동(CLS) 확인

```bash
LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu python3 qa/cls_probe.py
LD_LIBRARY_PATH=/workspace/.qa-libs/ext/usr/lib/x86_64-linux-gnu python3 qa/check_2026_12_10_guides.py cls
```

외부 API 응답을 3초 늦춘 상태에서 CLS를 재고, 숫자 자리(`.stat-value`, `.bs-ind-val`, `.hv-big`,
`.alt-kpi .v` 등)가 비어 있는 동안에도 높이가 잡혀 있는지 확인합니다. 목표는 0.1 미만이며,
현재 전 페이지 0.04 이하입니다.

## 2. 로컬에서 보기

```bash
cd btc-cycle-dashboard
python3 -m http.server 8080
# 브라우저에서 http://localhost:8080 접속
```

`index.html`을 파일로 바로 열어도 대부분 동작하지만, 시세 API 호출과 상대 경로 확인을 위해
로컬 서버 사용을 권합니다.

## 3. 배포 (Vercel 기준, 무료)

1. https://vercel.com → **Add New → Project → Import Git Repository**
2. `btc-cycle-dashboard` 저장소 선택
3. 설정 그대로 두기 (Framework Preset: **Other**, Build Command: 비움, Output Directory: `.`)
4. **Deploy** → `https://<프로젝트명>.vercel.app` 주소 발급

Cloudflare Pages도 동일합니다. (Build command 없음, 출력 디렉터리 `/`)

### 도메인 주소

이 저장소는 운영 도메인 `https://bitcyclelab.com` 기준으로 작성되어 있습니다.
도메인이 바뀌면 아래 한 줄로 전부 바꿀 수 있습니다.

```bash
grep -rl "bitcyclelab.com" . \
  | xargs sed -i 's|https://bitcyclelab\.com|https://새도메인.com|g'
```

바꿔야 하는 곳: 모든 페이지의 `canonical`, `og:url`, `og:image`, JSON-LD, `sitemap.xml`, `robots.txt`.

## 4. 애드센스 적용 순서

1. 사이트 배포 및 도메인 연결 (HTTPS 필수)
2. 애드센스 가입 → 사이트 추가 → 소유권 확인
3. **`ads.txt`의 `pub-0000000000000000`을 실제 게시자 ID로 교체**
   ```
   google.com, pub-실제ID, DIRECT, f08c47fec0942fa0
   ```
4. 각 페이지 `<head>`에 애드센스 스크립트 삽입
   ```html
   <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-실제ID" crossorigin="anonymous"></script>
   ```
5. `index.html`, `guides/*.html`의 `.ad-slot` 자리(주석에 예시 있음)를 실제 광고 단위로 교체
6. 심사 신청 → 승인 후 광고 게재

> 광고는 콘텐츠를 가리지 않는 위치(본문 위 1개, 하단 1개, 사이드 1개)에만 배치했습니다.
> 승인 전에는 점선 자리표시자가 보이므로, 심사 제출 전 `<div class="ad-slot">` 블록을 지우거나
> `display:none` 처리해도 됩니다.

## 5. 데이터 갱신 지점

| 파일 | 상수 | 설명 |
|---|---|---|
| `assets/js/btc-data.js` | `FALLBACK` | API 연결 실패 시 보여 줄 기준값. 주기적으로 갱신 권장 |
| `assets/js/btc-data.js` | `CG_DEMO_KEY` | (선택) CoinGecko Demo API 키. 넣으면 호출 제한이 완화됩니다 |
| `assets/js/dashboard.js` | `CYCLE` | 현재 사이클 저점(`lowUsd`, `lowDate`). 더 낮은 저점이 나오면 갱신 |
| `index.html` | 역대 사이클 표 | 과거 사이클 수치는 정적 데이터. 필요 시 수정 |
| `sitemap.xml` | `lastmod` | 글 수정 시 날짜 갱신 |
| `assets/data/btc-history.json` | 전체 | 백테스트용 주봉 데이터. 아래 명령으로 재생성 |

### 백테스트 데이터 재생성

`strategies.html`의 백테스트 시뮬레이터는 `assets/data/btc-history.json`만 읽습니다.
가격이 더 쌓이면 아래처럼 파일을 다시 만들고 커밋하세요 (외부 라이브러리 불필요, 파이썬 3 표준 라이브러리만 사용).

```bash
python3 tools/build-btc-history.py assets/data/btc-history.json
```

- 가격: Bitstamp BTC/USD 일봉 공개 API → 주봉(월~일, UTC) 종가
- 환율: ECB 기준환율 USD/KRW (Frankfurter API)를 주 단위로 적용
- 함께 계산해 저장하는 값: 전고점, 전고점 대비 낙폭(%), 50주선, 200주선, 사이클 저점
- 마지막 주는 진행 중인 주이므로 종가가 계속 바뀝니다.

### CoinGecko 호출 제한(선택 사항)

무료 공개 API는 IP당 호출 수가 제한되어 있어, 방문이 몰리면 일시적으로 시세를 못 받아올 수 있습니다.
이때 사이트는 **마지막으로 받은 값을 표시하고 그 사실을 화면에 명시**하며, 1분 뒤 자동으로 재시도합니다.

제한을 완화하려면 [CoinGecko Demo 플랜](https://www.coingecko.com/en/api/pricing)에서 무료 키를 발급받아
`assets/js/btc-data.js`의 `var CG_DEMO_KEY = "";` 안에 붙여넣으세요. (브라우저에 노출되는 공개 키입니다.)

## 6. 새 글 추가하는 법

1. `guides/` 폴더에 기존 글을 복사해 파일명 변경
2. `<title>`, `meta description`, `canonical`, JSON-LD `Article`, 본문 교체
3. `guides/index.html` 카드와 `index.html`의 가이드 카드에 링크 추가
4. `sitemap.xml`에 URL 추가
5. 본문 맨 아래 면책 문구(`.disclaimer-box`)는 삭제하지 말 것

## 7. 라이선스·고지

- 사이트 코드: 자유롭게 수정·배포 가능 (개인 프로젝트)
- 시세 데이터: [CoinGecko](https://www.coingecko.com/) 공개 API 이용 약관을 따릅니다.
- 과거 사이클 수치: 공개 보도를 정리한 참고값이며, 거래소·데이터 제공처에 따라 다를 수 있습니다.
- 본 사이트의 모든 콘텐츠는 정보 제공 목적이며 투자 권유가 아닙니다.
