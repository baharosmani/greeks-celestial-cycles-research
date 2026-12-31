# Coverage Audit — Market Data for the Greeks–Cycles Study (1966–2026)
*Built Dec 29, 2026, per Spec Section 4 (coverage audit) and the frozen definitions. Cash indices only in the primary series; futures are never spliced with cash.*

## Deliverables built
| File | Series | First date | Last date | Trading days |
|---|---|---|---|---|
| `data/spx_daily.csv` | S&P 500 cash (^GSPC) | 1966-01-03 (92.18) | 2026-12-28 (7418.97) | 15,348 |
| `data/dow_daily.csv` | Dow Jones Industrial Average cash | 1966-01-03 (968.54) | 2026-12-28 (50481.92) | 15,348 |

**The 1966 start is fully covered for both primary indices.** Recommended frozen study end: **2026-12-28** (the last completed trading day when this was built; Dec 25 was the Christmas holiday, Dec 29 was in progress). This closes the spec's open item on the final trading day, unless Bahar extends it later.

## Sources used
- **S&P 500:** Yahoo Finance chart API, symbol ^GSPC, daily closes, pulled 2026-12-29. Single source for the whole 1966–2026 span — no join needed.
- **Dow:** two sources of the *same cash index*, joined at a validated boundary:
  - 1966-01-03 → 1991-12-31: MeasuringWorth Dow Jones Average dataset (the academic series maintained from Dow Jones records), via the GitHub mirror `fja05680/dow-sp500-100-years` (file `DJA.csv`, close column). Needed because Yahoo's ^DJI daily history only begins 1992-01-02.
  - 1992-01-02 → 2026-12-28: Yahoo Finance chart API, symbol ^DJI.
  - The join is clean: MeasuringWorth's last value (1991-12-31: 3168.83) and Yahoo's first (1992-01-02: 3172.40) are consecutive sessions with no level jump.
- **Validators:** CBOE official history files already in this project (`data/spx.csv`, reaching back to 1975-01-02; `data/vix.csv`, from 1990-01-02).

## Sources that did not work (honest record)
- **Stooq:** blocked by a JavaScript browser-verification wall (same failure the pilot hit). No data obtained.
- **WSJ historical-price download:** captcha-walled. No data obtained.
- **Nasdaq API (DJI historical):** no response within 60 s. No data obtained.
- **CBOE SPX file:** works, but reaches back only to **1975-01-02** — it cannot supply 1966–1974. Used as a validator only.

## Validation results

### S&P 500 (Yahoo ^GSPC) vs CBOE file, 1975–2026 overlap
- 13,105 common trading days; **99.15% agree to within 0.011.** 112 days (0.85%) differ by more; only 14 days (0.09%) differ by more than 1 index point.
- The disagreements are isolated single-day prints, and **both sources own some of them**:
  - CBOE errors found: on 2000-12-22, 2019-02-28, and 1997-06-04 the CBOE file repeats the previous day's close (a stale row); Yahoo's values fit the surrounding sequence and the historical record.
  - Yahoo errors found: 2008-09-29 reads 1106.42 vs. the canonical 1106.39 (CBOE correct); 2021-08-11 reads 4442.41 vs. CBOE's 4447.70 (the widely reported record close that day).
- Spot checks on the built series — all match canonical values: 1987-10-19 = 224.84; 2009-03-09 = 676.53; 2020-03-23 = 2237.40; 2000-03-24 = 1527.46; 2007-10-09 = 1565.15. One recorded exception: **2008-09-29 = 1106.42 in Yahoo (canonical 1106.39, a 0.03 difference)** — immaterial for returns/volatility, noted for the record.
- Calendar sanity: 252–254 trading days in normal years; **1968 has 226** — correct, because the NYSE closed on Wednesdays in the second half of 1968 (paperwork crisis); the series shows Wednesdays present in early 1968 and absent later, exactly as history says. Only four gaps longer than 4 calendar days in 61 years, all documented exchange closures: Jul 1968 (holiday + Wednesday closure), Sep 11–14 2001, Jan 2 2007 (national day of mourning for President Ford), Oct 29–30 2012 (Hurricane Sandy). No duplicated dates; dates strictly increasing.

### Dow (MeasuringWorth + Yahoo ^DJI)
- Overlap check, 1992–2019 (7,028 common days): 93.95% exact to within 0.011; 4.71% differ by ≤0.10 (recording-rounding level); 1.34% differ by more than 0.10; **0.27% (19 days) differ by more than 10 points, and those differences are suspiciously round (exactly 100.00, 90.00, 40.00, 360.00…) with digit-transposition patterns (e.g., 7481.82 vs. 7841.82 on 2002-09-25) — transcription typos in the MeasuringWorth file**, not real index moves. Yahoo is treated as correct wherever the two disagree in the overlap.
- Pre-1992 segment landmark checks — **all 8 match** independently documented closes: 1970-05-26 = 631.16 (1970 bear low), 1974-12-06 = 577.60 (1974 bear low), 1982-08-12 = 776.92 (1982 bear low), 1972-11-14 = 1003.16 (first close above 1000), 1987-01-08 = 2002.25 (first close above 2000), 1987-08-25 = 2722.42 (1987 peak), 1987-10-19 = 1738.74 (Black Monday), 1987-10-20 = 1841.01, 1990-07-16 = 2999.75 (1990 peak).
- Calendar sanity identical to the S&P series (same exchange calendar): 1968 = 226 days with the Wednesday pattern present, same four long gaps, no duplicates.

### ⚠️ Data-quality warning (pre-1992 Dow)
The overlap comparison implies the MeasuringWorth segment likely contains a small number of single-day transcription typos (order ~0.3% of days with a gross error, based on the 1992–2019 overlap rate). Every famous-date check passes, and daily-return/volatility statistics over windows are insensitive to a handful of bad prints — **but any future finding that rests on one specific pre-1992 Dow day should be re-verified against a second source before it is believed.** This warning is part of the dataset, not a footnote to forget.

## Coverage audit table — every instrument in the spec
| Instrument | Earliest date usable daily data exists | How verified |
|---|---|---|
| S&P 500 cash | **1928 and earlier exist; 1966-01-03 obtained** — full study range in hand | Yahoo ^GSPC pull, 2026-12-29; cross-validated vs. CBOE file (1975→) |
| Dow Jones cash | **1966-01-03 obtained** — full study range in hand (index itself dates to 1896) | MeasuringWorth series (to 1991) + Yahoo ^DJI (1992→); landmark checks above |
| Nasdaq-100 cash | Index launched **1985-01-31**; Yahoo daily bars begin **1985-10-01** (112.14) — the index's first ~8 months have no daily bars in this source | Yahoo ^NDX pull, 2026-12-29 (first returned bar) |
| ES futures (E-mini S&P 500) | Contract launched **1997-09-09** (CME). Yahoo continuous ES=F daily data begins **2000-09-18** | CME Group product-anniversaries page; Yahoo ES=F pull |
| NQ futures (E-mini Nasdaq-100) | Contract launched **1999-06-21** (CME; first daily data late Jun–Jul 1999). Yahoo continuous NQ=F begins **2000-09-18** | CME/TradeStation/Norgate records; Yahoo NQ=F pull |
| YM futures (E-mini Dow) | Contract launched **2002-04-05** (CBOT). Yahoo YM=F first bar is the launch day itself, **2002-04-05** | Norgate data tables; Yahoo YM=F pull |
| VIX | **1990-01-02** (17.24) | CBOE official VIX history file in this project; Yahoo ^VIX first bar agrees exactly |

Notes on the futures rows: the often-quoted "1982" for S&P futures is the *full-size* SP contract (launched April 21, 1982, CME) — a different instrument from the E-mini ES named in the spec, so 1982 must not be used as ES's start. Per the frozen definitions, pre-1990 "fear" is realized volatility from the cash indices, never VIX; the cash series above supply everything that calculation needs from 1966 onward.

## Bottom line
- 1966–2026 daily closes for both primary cash indices: **complete, in hand, validated** — `data/spx_daily.csv` and `data/dow_daily.csv`, 15,348 trading days each.
- Nothing was spliced across instruments. The only join is Dow cash-to-cash at 1991/1992, validated in both directions.
- Known limitations, all documented above: ~14 isolated >1-point Yahoo/CBOE disagreements on the S&P (both sources at fault on different days; Yahoo retained as primary), Yahoo's 0.03 print on 2008-09-29, and a small single-day typo risk in the pre-1992 Dow segment.
