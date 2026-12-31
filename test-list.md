# COT TEST LIST — FROZEN (written before any market outcome was aligned)

Frozen: Dec 30, 2026, after the weekly series was built and BEFORE
run_tests.py joined any S&P 500 outcome. Thresholds below are the values
computed from the position series alone (full-span deciles).

## Question
Do the big categories' own futures positions walk in front of the market?
(Bahar's Idea B — "the few's futures book.")

## Data (see DATA-NOTES.md)
- CFTC Traders in Financial Futures (TFF), futures-only, S&P 500
  Consolidated, contract code 13874+ (CFTC's own aggregation of the
  full-size 138741 and E-mini 13874A contracts).
- 864 weekly reports, 2010-06-15 → 2026-12-21.
- Categories: dealer (Dealer/Intermediary), asset_mgr
  (Asset Manager/Institutional), lev_funds (Leveraged Funds),
  other_rept (Other Reportables).
- Signal variable: net position (long − short) as % of open interest.

## Timing discipline (binding)
- Positions are as of Tuesday's close; the CFTC publishes the report on
  Friday (report date + 3 calendar days = release date).
- PREDICTIVE family: base day = first trading day strictly AFTER the
  release date. Forward returns are measured from that base day's close.
  Nothing in this family uses information before it was public.
- CONTEMPORANEOUS family: return over the 5 trading days ending on the
  report date (the week during which the positions were built). Labeled
  CONTEMPORANEOUS everywhere; never described as predictive.

## Signals (per category; decile thresholds, % of open interest)
| category | NET_HI ≥ | NET_LO ≤ | DABS_HI ≥ | DNET_HI ≥ | DNET_LO ≤ |
|---|---|---|---|---|---|
| dealer | 1.9132 | −33.4968 | 4.0641 | 2.6617 | −2.4737 |
| asset_mgr | 44.4780 | 12.7295 | 4.5686 | 2.4819 | −2.7326 |
| lev_funds | −3.6740 | −18.1148 | 3.3377 | 2.3605 | −2.4520 |
| other_rept | 1.3282 | −7.9145 | 1.4364 | 1.0727 | −0.8682 |

NET_HI/NET_LO = net position in its top/bottom decile.
DABS_HI = |weekly change in net %OI| in its top decile.
DNET_HI/DNET_LO = weekly change in net %OI in its top/bottom decile.

## Battery
- PREDICTIVE: 4 categories × 5 signals × 2 horizons (next 5 trading days,
  next 20 trading days from base close) × 2 outcomes (return = direction;
  |return| = move size) = **80 tests**. Bonferroni bar: 0.05/80 = 0.000625.
- CONTEMPORANEOUS: 4 categories × 5 signals × 1 window (5 trading days
  ending on report date) × 2 outcomes = **40 tests**.
  Bonferroni bar: 0.05/40 = 0.00125.

## Statistic and verdicts
- Statistic: conditional mean outcome on signal weeks − mean outcome on
  all weeks (base rate printed beside every conditional rate; share of
  positive returns printed for direction tests).
- P-values: year-matched permutation (signal flags shuffled within each
  calendar year, 5,000 draws, two-sided on the difference). Predictive
  family is matched on the base day's year; contemporaneous on the
  report year.
- CONFIRMED: permutation p ≤ family Bonferroni bar.
  SUGGESTIVE: permutation p < 0.05 but above the bar. Else NULL.
- Era split at 2017 (pre = base/report year ≤ 2016; post = ≥ 2017)
  reported for every suggestive-or-better cell. A confirmed cell whose
  effect reverses sign across the split is flagged, not celebrated.
