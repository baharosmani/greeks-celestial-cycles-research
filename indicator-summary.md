# INDICATOR VALIDATION — what happened

*Run Dec 30, 2026, exactly per the list frozen before any outcome was
computed: `indicator/test-list.md`. Script: `run_indicator.py`. Full
numbers: `indicator-results.csv` (all 45 forward tests, all 30
direction cells, and the control).*

**Labels, on everything below: SPY, not SPX. Gamma is our own
computation from real open interest** (published SqueezeMetrics sign
convention), not a vendor series. **Theta is the share of SPY open
interest expiring within 7 days.** The question, pre-registered: do
the machine's plumbing regimes precede **larger moves** — size, never
direction?

## THE VERDICT FIRST

**The pre-registered ship bar is MET. The indicator may be built.**

The bar was: at least one plumbing predictor confirmed at the
corrected bar (p < 0.00111, right direction, year-matched permutation
p < 0.05) in the full span, and not reversed in 2017–2025. **Two**
predictors clear it, on every outcome, in every period:

- **The gamma regime's SIGN.** On days when dealers were short gamma
  (the amplifying regime), the next day's move averaged **1.03%**;
  on long-gamma days (the dampening regime), **0.53%** — roughly
  double. Next-5-day average move: 1.00% vs 0.56%. Next-day trading
  range: 1.59% vs 0.88%. In 2017–2025 the gap did not shrink or flip
  — it held (1.05% vs 0.51% next-day). Every one of the 9 cells is
  confirmed, with p-values from 10⁻³¹ to 10⁻¹²⁷ and **zero of 2,000
  year-matched shuffles** reproducing the gap. This is not one era,
  and it is not calendar bunching: within the same year, short-gamma
  days are followed by bigger moves than long-gamma days.
- **Extreme VIX (≥ 23.34, the frozen top-quartile line).** Next-day
  moves averaged **1.53%** after extreme-VIX days vs **0.59%** after
  ordinary days; range 2.38% vs 0.94%. Confirmed in all 9 cells, both
  eras, permutation-clean.

What the indicator may claim is exactly the claim this test licenses
and no more: **"today the machine is in an amplifying state — moves
are likely to be larger than usual; protect yourself, size down, or
walk away."** It says nothing about which way. (Direction was
computed and is reported at the bottom, under "not claimed", per the
frozen design.)

## The positive control — the instrument check

Before believing any of this, the pipeline had to reproduce a known
real effect in this same data. It did: **the day before an exchange
closure was quiet in SPY too** — same-day moves averaged 0.64% vs
0.81% on ordinary days (one-sided p = 0.001), replicating the holiday
battery's confirmed cell. The instrument detects real effects in
this dataset when they exist. (The pre-closure quiet is a *same-day*
effect: as a forward predictor it is null on all 9 cells — the quiet
does not carry into the next day, and the indicator gets no forward
claim from it.)

## Predictor by predictor

- **P1 — Gamma regime (short vs long): CONFIRMED, the headline.**
  Numbers above. The sign of the dealers' gamma — amplifying vs
  dampening — is followed by a two-fold difference in move size, in
  both eras, on all three outcomes.
- **P4 — VIX extreme: CONFIRMED.** Numbers above. The fear gauge's
  top quarter is followed by moves about two and a half times
  ordinary size. (Honest note: P1 and P4 travel together — turbulent
  periods bring both short gamma and high VIX — and both partly ride
  the ordinary fact that volatility clusters. This test does not
  separate dealer mechanics from volatility persistence; it shows
  the states, as measured at the close, precede larger moves within
  the same year. The indicator reads the state; it does not prove
  the mechanism.)
- **P3 — Theta extreme: NOTHING.** Days when ≥ 21.17% of open
  interest sat in contracts dying within a week were followed by
  next-day moves of 0.79% vs 0.81% on ordinary days — all 9 cells
  null, both eras, all outcomes. Theta crowding warns of nothing at
  the daily scale. **Theta earns no place in the indicator's warning
  logic.**
- **P2 — |GEX| extreme (the SIZE of gamma): NOTHING in the predicted
  direction — and a lesson.** Raw, extreme-|GEX| days were actually
  followed by *smaller* moves (0.70% vs 0.86% next-day), with tiny
  raw p-values — and the year-matched permutation dissolves it
  completely (permutation p 0.10–0.96): the extreme days bunch into
  particular years and regimes, and once the calendar is held still
  there is nothing. It is this project's familiar composition trap,
  caught by the registered diagnostic. The *size* of the dealers'
  position does not warn; its *sign* does. (Disclosed, as frozen:
  the 2008–2020 top-quartile line is exceeded on ~54% of 2017–2025
  days because |GEX| grew in the 0DTE era, which further weakens
  P2's later-era cells.)
- **P5 — NYSE_PRE forward: null** (see control note above).

## Direction — not claimed

Computed as registered, reported without verdicts: 30 cells (5
predictors × 2 direction outcomes × 3 periods). Four cells reach
raw p < 0.05, with mixed signs, none near the corrected bar, none
consistent across eras. There is no direction signal here to claim,
and the indicator will not claim one.

## Counts

- Forward battery: **45 tests — 18 confirmed** (all P1 and P4),
  **7 "suggestive" by the raw-p rule** (all P2, every one of them
  wrong-signed for the prediction and permutation-failed — read as
  composition, not signal, as explained above), **20 null**.
- Positive control: **PASS**.
- Ship bar: **MET** — by P1 (gamma regime) and P4 (VIX extreme),
  each confirmed in FULL and not reversed (themselves confirmed) in
  ERA2.

## What this licenses, and what it does not

- **Licensed:** a storm-warning indicator built on the gamma
  regime's sign and the VIX extreme line, claiming move SIZE only:
  amplifying state → expect larger moves → the trader protects,
  sizes down, or walks away (the Chapter 8 rule: become the state,
  or walk away from a crazy one).
- **Not licensed:** any direction claim; any theta component in the
  warning logic; any |GEX|-size component; any intraday claim (this
  test reads daily closes); any claim about intent or manipulation —
  the plumbing is measured, whose hands are on it is not.
- The build itself is a separate step, taken only at Bahar's
  direction. This test's job was to decide whether the ground is
  proven. For the storm-warning claim, on these two components,
  it is.
