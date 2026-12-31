# COT TEST — DATA NOTES

## Source
CFTC Commitments of Traders, **Traders in Financial Futures (TFF)** report,
**futures-only**, historical compressed archives downloaded Dec 30, 2026
from https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalCompressed/index.htm

Files used (in `cot/raw/`):
- `fin_fut_txt_2006_2016.zip` → `F_TFF_2006_2016.txt` (2006–2016 bundle)
- `fut_fin_txt_YYYY.zip` → `FinFutYY.txt`, YYYY = 2017…2026 (annual files)

**Naming note (a real trap, documented):** the assignment named the
categories Dealer/Intermediary, Asset Manager/Institutional, Leveraged
Funds, Other Reportables. Those are the **TFF** categories, not the
Disaggregated report's (Producer/Merchant, Swap Dealers, Managed Money).
The Disaggregated futures-only archives (`fut_disagg_txt_*.zip`) were
downloaded first, inspected, and set aside (kept in `cot/raw/txt/`)
because they do not carry the assigned categories. For a financial
future like the S&P 500, TFF is also the report designed for it. TFF
history begins September 2009 per the CFTC page; the S&P 500
Consolidated series (below) starts 2010-06-15.

## Contract
- **S&P 500 Consolidated — Chicago Mercantile Exchange, CFTC contract
  code `13874+`.** This is the CFTC's own published aggregation of the
  full-size S&P 500 contract (`138741`, $250 multiplier; delisted
  September 2021) and the E-mini S&P 500 (`13874A`, $50 multiplier).
- Choice documented per the frozen design's either/or: rather than
  hand-converting the full-size contract at 5:1 and adding it to the
  E-mini (a conversion I would have had to invent details for around
  the 2021 delisting), the battery uses the CFTC's own consolidated
  series, which is exactly that aggregation done by the publisher.
  Net positions are expressed as % of open interest, so contract-size
  units cancel in any case.
- Span obtained: **864 weekly reports, 2010-06-15 → 2026-12-21.**
  Report dates are Tuesdays (853), with 10 Mondays and 1 Wednesday
  (holiday-shifted as-of dates, used as published).

## Categories (TFF definitions, futures-only, "All" maturity bucket)
- `dealer` — Dealer/Intermediary: sell-side intermediaries; in index
  futures largely the counterparty side of customer flow.
- `asset_mgr` — Asset Manager/Institutional: pension funds, endowments,
  insurance companies, and their advisors.
- `lev_funds` — Leveraged Funds: hedge funds and other leveraged
  traders (column prefix `Lev_Money_` in the raw files).
- `other_rept` — Other Reportables: reportable traders not in the
  three groups above.
- Net position = long − short (spreading excluded), as % of open
  interest. Structural levels over the span (deciles in test-list.md):
  dealers net short (median ≈ −20% of OI), asset managers net long,
  leveraged funds net short, other reportables near flat.

## Timing
Positions are as of Tuesday's close. The CFTC publishes Friday
afternoon; release date is modeled as report date + 3 calendar days.
Predictive alignment: base day = first trading day strictly after the
release date; forward windows are 5 and 20 trading days from that
base close. Contemporaneous window: the 5 trading days ending on the
report date. (Holiday-shifted Friday releases are not individually
modeled; the +3-day rule is stated here and applied uniformly.)

## Market outcomes
Project on-disk S&P 500 daily closes (`data/spx_daily.csv`,
1966-01-03 → 2026-12-28). Reports whose forward windows run past the
last market date are dropped from those horizons.

## Files
- `cot_weekly.csv` — the weekly series: report/release dates, open
  interest, net %OI and weekly Δ per category, and the frozen signal
  flags (built by `build_series.py` before any outcome was joined).
- `cot-results.csv` — all 120 tests (`run_tests.py`).
- `test-list.md` — the frozen battery, thresholds included.
