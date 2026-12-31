# Discovery Results 1966–1995 — Plain-Language Summary

*Run Dec 29, 2026, exactly per the FROZEN documents: `definitions-draft.md` and
`primary-test-list.md`. Primary index: S&P 500 cash. Period: 1966-01-01 to
1995-12-31 (7,549 trading days). Full numbers: `discovery-results.csv`
(814 test rows). Script: `run_discovery.py`.*

## The headline, without dressing

- **814 tests ran in total: 316 primary + 498 secondary (F2).**
- **Zero corrected hits for market direction.** Not one test — in any family —
  showed returns (up vs. down) differing from baseline after correction.
- **All 36 primary corrected hits are about volatility** (average size of daily
  moves, up or down), and **33 of the 36 are "planet in sign" conditions**
  (Family D); the other 3 are the long retrograde periods of Uranus, Neptune,
  and Pluto (Family C1).
- **Read the big caveat below before believing any of them.** These hits are
  real arithmetic, but most of them are probably just names for market eras.

## ⚠️ The big caveat: sign conditions are calendar blocks

A slow planet stays in one sign for years at a stretch, so a "sign condition"
is really just a date range — and market volatility differs a lot by era. The
Welch t-test in the frozen method treats every day as independent, but
volatility comes in clusters, so these p-values are flattering. Concretely,
the strongest "hits" are famous eras wearing sign labels:

| "Hit" | What those dates actually are |
|---|---|
| Saturn in Gemini — volatility much HIGHER (0.94%/day vs 0.60%) | Jun 1973 – Jul 1975: the 1973–74 bear market and oil crisis |
| Saturn in Aquarius — volatility much LOWER (0.41% vs 0.64%) | Mostly Mar 1993 – Dec 1995: the calm mid-90s bull market |
| Pluto in Scorpio — volatility LOWER (0.42% vs 0.64%) | Dec 1992 – Dec 1995: the same calm mid-90s |
| Uranus in Capricorn — volatility LOWER (0.40% vs 0.63%) | Feb 1994 – Dec 1995: the same calm mid-90s again |
| Jupiter in Pisces — volatility HIGHER (0.92% vs 0.61%) | Spans include Feb–Jun 1987 and Oct 1987 – Feb 1988: contains the Oct 1987 crash |

The Dow "confirms" 34 of 36 hits — but that is nearly automatic here, because
the Dow lived through the same eras. **The real test is validation
(1996–2026), where the same signs come back in different eras.** Per the
frozen rules, nothing here is a finding until it repeats there.

Four of the 36 rows are exact duplicates by construction: Ketu is always
opposite Rahu, so "Rahu in Libra" and "Ketu in Aries" are the same days
(likewise Rahu in Aries/Ketu in Libra, Rahu in Gemini/Ketu in Sagittarius,
Rahu in Virgo/Ketu in Pisces). So the 36 rows cover **32 distinct
conditions**.

## Primary corrected hits (36 of 316 tests; Bonferroni threshold p < 0.000158)

All on **mean absolute daily return** (volatility). Means are % per day.
"Dow ✓" = same direction on the Dow with Dow p < 0.05.

| Family | Condition | Days | Cond. | Base | Diff | Effect | raw p | Dow diff | Dow p | Dow |
|---|---|---|---|---|---|---|---|---|---|---|
| D | Saturn in Aquarius | 747 | 0.414 | 0.644 | −0.231 | −0.35 | 2.7e-46 | −0.229 | 2.2e-40 | ✓ |
| D | Pluto in Scorpio | 688 | 0.415 | 0.642 | −0.227 | −0.35 | 2.3e-39 | −0.225 | 3.1e-35 | ✓ |
| D | Uranus in Capricorn | 393 | 0.405 | 0.633 | −0.229 | −0.35 | 4.0e-27 | −0.216 | 1.6e-21 | ✓ |
| D | Rahu in Libra (= Ketu in Aries) | 784 | 0.475 | 0.638 | −0.164 | −0.25 | 6.0e-24 | −0.139 | 1.7e-15 | ✓ |
| D | Saturn in Gemini | 535 | 0.944 | 0.597 | +0.347 | +0.56 | 1.3e-22 | +0.399 | 2.3e-26 | ✓ |
| D | Uranus in Virgo | 1587 | 0.521 | 0.648 | −0.127 | −0.19 | 3.0e-18 | −0.126 | 1.8e-16 | ✓ |
| D | Saturn in Pisces | 663 | 0.474 | 0.636 | −0.162 | −0.25 | 1.1e-17 | −0.163 | 1.0e-18 | ✓ |
| D | Pluto in Leo | 766 | 0.489 | 0.636 | −0.147 | −0.22 | 1.2e-16 | −0.159 | 9.2e-20 | ✓ |
| D | Jupiter in Aquarius | 517 | 0.873 | 0.603 | +0.270 | +0.43 | 1.3e-13 | +0.281 | 3.7e-14 | ✓ |
| D | Pluto in Libra | 2987 | 0.687 | 0.579 | +0.108 | +0.20 | 2.0e-11 | +0.091 | 1.0e-07 | ✓ |
| D | Jupiter in Pisces | 381 | 0.922 | 0.605 | +0.316 | +0.51 | 3.0e-11 | +0.347 | 2.8e-12 | ✓ |
| D | Jupiter in Scorpio | 812 | 0.512 | 0.635 | −0.122 | −0.19 | 4.1e-11 | −0.110 | 2.6e-08 | ✓ |
| D | Jupiter in Sagittarius | 546 | 0.501 | 0.631 | −0.130 | −0.20 | 2.2e-10 | −0.102 | 4.8e-06 | ✓ |
| D | Neptune in Capricorn | 140 | 0.402 | 0.626 | −0.223 | −0.35 | 4.2e-10 | −0.206 | 2.3e-08 | ✓ |
| D | Saturn in Taurus | 534 | 0.510 | 0.630 | −0.120 | −0.18 | 4.4e-09 | −0.102 | 4.5e-06 | ✓ |
| D | Rahu in Aries (= Ketu in Libra) | 781 | 0.530 | 0.632 | −0.102 | −0.16 | 4.0e-08 | −0.112 | 4.1e-09 | ✓ |
| D | Rahu in Gemini (= Ketu in Sagittarius) | 391 | 0.807 | 0.611 | +0.195 | +0.31 | 1.3e-07 | +0.173 | 5.9e-06 | ✓ |
| D | Neptune in Libra | 374 | 0.498 | 0.628 | −0.130 | −0.20 | 2.9e-07 | −0.115 | 2.1e-06 | ✓ |
| D | Jupiter in Virgo | 808 | 0.536 | 0.632 | −0.096 | −0.15 | 2.9e-07 | −0.111 | 1.8e-09 | ✓ |
| D | Uranus in Libra | 1666 | 0.687 | 0.603 | +0.084 | +0.13 | 7.7e-07 | +0.115 | 1.9e-10 | ✓ |
| D | Uranus in Scorpio | 1740 | 0.697 | 0.599 | +0.098 | +0.17 | 1.1e-06 | +0.078 | 2.3e-04 | ✓ |
| D | Jupiter in Taurus | 519 | 0.531 | 0.628 | −0.097 | −0.15 | 3.9e-06 | −0.088 | 1.2e-04 | ✓ |
| D | Saturn in Virgo | 645 | 0.726 | 0.612 | +0.115 | +0.18 | 4.0e-06 | +0.054 | 0.025 | ✓ |
| C1 | Uranus retrograde (period) | 3060 | 0.583 | 0.647 | −0.064 | −0.09 | 6.2e-06 | −0.067 | 6.4e-06 | ✓ |
| D | Uranus in Leo | 350 | 0.507 | 0.627 | −0.120 | −0.19 | 6.5e-06 | −0.113 | 9.8e-06 | ✓ |
| D | Venus in Pisces | 757 | 0.546 | 0.630 | −0.084 | −0.13 | 9.6e-06 | −0.081 | 6.1e-05 | ✓ |
| D | Saturn in Scorpio | 680 | 0.793 | 0.604 | +0.189 | +0.34 | 2.3e-05 | +0.179 | 1.9e-04 | ✓ |
| D | Mercury in Libra | 723 | 0.782 | 0.604 | +0.178 | +0.32 | 3.2e-05 | +0.188 | 3.9e-05 | ✓ |
| D | Rahu in Virgo (= Ketu in Pisces) | 410 | 0.532 | 0.627 | −0.095 | −0.15 | 6.1e-05 | −0.047 | 0.075 | ✗ |
| C1 | Neptune retrograde (period) | 3316 | 0.589 | 0.647 | −0.057 | −0.08 | 6.4e-05 | −0.071 | 2.6e-06 | ✓ |
| C1 | Pluto retrograde (period) | 3140 | 0.589 | 0.645 | −0.056 | −0.08 | 8.0e-05 | −0.057 | 1.1e-04 | ✓ |
| D | Saturn in Sagittarius | 694 | 0.719 | 0.611 | +0.108 | +0.17 | 1.1e-04 | +0.103 | 5.3e-04 | ✓ |

Notes on this table:
- The three C1 hits (Uranus/Neptune/Pluto retrograde periods) have the
  smallest effects in the list (~0.08–0.09 of a standard deviation). Those
  retrogrades cover ~40% of all days in near-annual blocks, so the same era
  caveat applies, only weaker.
- The seasonal control (Family D's Sun rows) produced **no** corrected hits —
  plain time-of-year does not explain volatility at the corrected level in
  this period.
- The only hits the Dow did **not** confirm are Rahu in Virgo / Ketu in
  Pisces (same days; Dow same direction but p = 0.075).

## F2 corrected hits (4 of 498 secondary tests; F2 Bonferroni p < 0.000100)

All volatility again; all Dow-confirmed. Family F2 is the labeled secondary
sweep, so these rank below the primary results.

| Condition | Events | Days | Cond. | Base | Diff | raw p | Note |
|---|---|---|---|---|---|---|---|
| Uranus–Pluto sextile | 2 | 14 | 0.187 | 0.622 | −0.435 | 4.7e-08 | **Fragile: only 2 events / 14 days** |
| Mercury–Mars square | 58 | 406 | 0.515 | 0.627 | −0.113 | 2.1e-06 | Built on many repeated events |
| Jupiter–Neptune conjunction | 4 | 28 | 0.380 | 0.622 | −0.243 | 1.7e-05 | Small: 4 events / 28 days |
| Venus–Saturn trine | 62 | 434 | 0.533 | 0.627 | −0.093 | 8.0e-05 | Built on many repeated events |

## Families that produced nothing

- **Family A (lunar phases): NOTHING at all.** No corrected hit, not even a
  suggestive result. Best raw p was 0.076 (first quarter, volatility). On
  1966–1995 data, the pilot's moon-phase null result holds.
- **Family F1 (aspects pooled by type): NOTHING at all.** Best raw p 0.082.
- **Family B (eclipses):** no corrected hits; 2 suggestive only (below).
- **Families C2/C3 (station days) and E (ingresses):** no corrected hits;
  suggestive results only (below).

## Suggestive results — UNCONFIRMED (raw p < 0.05, fail correction)

Per the frozen rules these are **not findings**. With 316 primary tests,
about 16 raw-p<0.05 results are expected by pure chance; 47 appeared (the
excess is mostly the same era-driven Family D volatility pattern). Primary
suggestive (47):

| Family | Condition | Outcome | Days | Diff | raw p |
|---|---|---|---|---|---|
| D | Rahu in Scorpio (= Ketu in Taurus) | vol | 783 | +0.095 | 0.00021 |
| D | Saturn in Capricorn | vol | 641 | −0.080 | 0.00024 |
| C1 | Jupiter retrograde (period) | vol | 2260 | +0.064 | 0.00054 |
| D | Rahu in Cancer (= Ketu in Capricorn) | vol | 392 | +0.101 | 0.00056 |
| D | Mercury in Cancer | vol | 610 | −0.073 | 0.00071 |
| C3 | Neptune station-D | return | 210 | −0.213 | 0.00076 |
| D | Mercury in Pisces | vol | 594 | −0.075 | 0.00089 |
| D | Mars in Capricorn | vol | 536 | −0.078 | 0.00094 |
| D | Rahu in Pisces (= Ketu in Virgo) | vol | 752 | +0.136 | 0.00114 |
| E | Neptune ingress | vol | 63 | −0.175 | 0.00118 |
| D | Saturn in Cancer | vol | 537 | −0.064 | 0.00152 |
| C1 | Saturn retrograde (period) | vol | 2746 | −0.045 | 0.00153 |
| D | Jupiter in Gemini | vol | 641 | −0.067 | 0.00187 |
| D | Rahu in Taurus (= Ketu in Scorpio) | vol | 513 | −0.067 | 0.00377 |
| D | Jupiter in Leo | vol | 801 | −0.057 | 0.00457 |
| D | Saturn in Aries | vol | 599 | −0.064 | 0.00489 |
| D | Sun in Libra [CONTROL] | vol | 634 | +0.123 | 0.00715 |
| D | Venus in Aries | vol | 562 | −0.062 | 0.00728 |
| C2 | Mars station-R | vol | 98 | −0.143 | 0.00808 |
| D | Neptune in Sagittarius | vol | 3528 | +0.039 | 0.00943 |
| D | Sun in Cancer [CONTROL] | vol | 667 | −0.053 | 0.01385 |
| D | Venus in Aquarius | return | 533 | +0.087 | 0.01613 |
| D | Venus in Aries | return | 562 | −0.082 | 0.01651 |
| D | Jupiter in Aries | vol | 369 | +0.165 | 0.01702 |
| B | Lunar (all) | return | 469 | −0.096 | 0.01758 |
| D | Sun in Gemini [CONTROL] | vol | 640 | −0.049 | 0.02197 |
| D | Venus in Virgo | return | 535 | +0.093 | 0.02266 |
| E | Rahu ingress (= Ketu ingress) | vol | 140 | −0.090 | 0.02481 |
| D | Mars in Gemini | vol | 695 | −0.047 | 0.03287 |
| D | Neptune in Capricorn | return | 140 | +0.100 | 0.03448 |
| D | Jupiter in Scorpio | return | 812 | +0.056 | 0.03470 |
| D | Venus in Libra | vol | 763 | +0.083 | 0.03530 |
| D | Jupiter in Capricorn | vol | 526 | +0.054 | 0.03609 |
| E | Mercury ingress | return | 3101 | +0.043 | 0.03645 |
| C2 | Uranus station-R | return | 210 | −0.108 | 0.03825 |
| B | Lunar total | vol | 182 | −0.076 | 0.03951 |
| D | Mercury in Sagittarius | vol | 641 | −0.046 | 0.04167 |
| D | Mercury in Scorpio | return | 653 | +0.072 | 0.04168 |
| D | Mars in Cancer | vol | 756 | −0.041 | 0.04321 |
| C3 | Uranus station-D | return | 210 | −0.111 | 0.04513 |
| C2 | Uranus station-R | vol | 210 | −0.068 | 0.04847 |
| D | Saturn in Leo | vol | 639 | −0.043 | 0.04983 |

(47 tests shown in 42 rows: five Rahu/Ketu mirror pairs are combined into
single rows, as in the hits table.)

F2 suggestive (41 of 498; ~25 expected by chance): Mercury–Saturn opposition
(return, p=0.00045); Uranus–Neptune conjunction (vol, 3 events, p=0.00047);
Jupiter–Pluto sextile (vol, p=0.00061); Saturn–Neptune trine (vol, 4 events,
p=0.00076); Saturn–Pluto trine (vol, 3 events, p=0.00102); Jupiter–Rahu
opposition = Jupiter–Ketu conjunction (vol, p=0.00233); Mercury–Venus sextile
(vol, p=0.00476); Sun–Uranus opposition (vol, p=0.00560); Neptune–Rahu sextile
= Neptune–Ketu trine (vol, 4 events, p=0.00589); Mercury–Uranus trine (vol,
p=0.00669); Neptune–Pluto sextile (return, p=0.00746); Sun–Saturn trine (vol,
p=0.00845); Mercury–Uranus sextile (vol, p=0.00901); Sun–Ketu trine =
Sun–Rahu sextile (return, p=0.01085); Venus–Neptune sextile (vol, p=0.01147);
Neptune–Rahu square = Neptune–Ketu square (vol, 4 events, p=0.01208);
Mercury–Pluto square (vol, p=0.01432); Mars–Jupiter square (return,
p=0.01522); Venus–Saturn conjunction (return, p=0.01616); Sun–Pluto
opposition (vol, p=0.01704); Mercury–Jupiter square (vol, p=0.01756);
Venus–Pluto conjunction (vol, p=0.02319); Sun–Saturn opposition (return,
p=0.02582); Venus–Neptune opposition (vol, p=0.02656); Saturn–Pluto
opposition (both outcomes, 1 event / 7 days, p=0.034 / 0.036); Mercury–Uranus
opposition (vol, p=0.03706); Sun–Jupiter opposition (vol, p=0.03753);
Jupiter–Ketu conjunction = Jupiter–Rahu opposition (return, p=0.03871);
Mercury–Saturn sextile (vol, p=0.03878); Uranus–Ketu trine = Uranus–Rahu
sextile (vol, 4 events, p=0.03996); Mercury–Saturn opposition (vol,
p=0.04243); Sun–Pluto trine (vol, p=0.04446); Mars–Pluto trine (vol,
p=0.04665); Sun–Neptune trine (vol, p=0.04704).

Transparency note on FDR: 60 of the 316 primary tests also pass the
Benjamini–Hochberg 5% level (the 36 Bonferroni hits plus 24 of the
suggestive ones), and 8 of 498 in F2. Under the frozen classification —
Bonferroni decides "corrected hit" — those 24 + 4 remain SUGGESTIVE. The
q-values are in `discovery-results.csv` for anyone cross-checking.

## Extreme-day readout (per family)

Discovery period totals: 227 days with |return| ≥ 2% (3.0% of days) and only
**5 crash days** (return ≤ −5%) in 30 years — so all crash ratios below rest
on tiny counts and mean little either way.

| Family | Days covered | % of period | ±2% days obs. | ±2% expected | Ratio | Crash obs. | Crash exp. | Ratio |
|---|---|---|---|---|---|---|---|---|
| A (lunar) | 7,549 | 100.0% | 227 | 227.0 | 1.00 | 5 | 5.0 | 1.00 |
| B (eclipses) | 966 | 12.8% | 26 | 29.0 | 0.90 | 0 | 0.64 | 0.00 |
| C1 (any retrograde) | 6,552 | 86.8% | 183 | 197.0 | 0.93 | 3 | 4.34 | 0.69 |
| C2 (station-R) | 1,680 | 22.3% | 52 | 50.5 | 1.03 | 2 | 1.11 | 1.80 |
| C3 (station-D) | 1,684 | 22.3% | 46 | 50.6 | 0.91 | 0 | 1.12 | 0.00 |
| D (signs) | 7,549 | 100% by construction | 227 | 227.0 | 1.00 | 5 | 5.0 | 1.00 |
| E (ingresses) | 6,339 | 84.0% | 194 | 190.6 | 1.02 | 5 | 4.20 | 1.19 |
| F1/F2 (aspects) | 7,539 | 99.9% | 226 | 226.7 | 1.00 | 5 | 4.99 | 1.00 |

Plain read: extreme days fall inside these windows at almost exactly the
rate chance predicts. The lunar and aspect families cover ~100% of the
calendar with their ±3-day windows (a phase every ~7 days; an exact major
aspect most days), so their readouts are 1.00 by construction. The only
ratio visibly off 1.00 with any days behind it is C2's crash ratio of 1.80 —
that is 2 crash days observed vs 1.1 expected, out of 5 crash days total.
That is noise, not a signal.

## Why the counts differ from the frozen list's estimates

- Primary ran **316**, not ~360: Family D has 110 conditions, not ~124,
  because in only 30 years the slow planets occupy few signs — Uranus 6,
  Neptune 4, Pluto 4 (Leo, Virgo, Libra, Scorpio) — and only occupied signs
  are tested, per the frozen list.
- F2 ran **498**, not 540: 21 of the 270 pair×aspect combinations have no
  events at all in 1966–1995 (e.g., several Uranus–Neptune and Neptune–Pluto
  geometries last occurred before 1966 or next occur after 1995).
- No test was skipped for small samples.

## Data anomalies handled

- **2 retrograde rows dropped**: Jupiter and Uranus periods still open at the
  calendar's end (station-direct beyond the ephemeris grid, recorded as
  missing). Both are 2026 periods; they cannot touch 1966–1995.
- Session mapping, ±3-trading-day windows, condition definitions, and the
  Dow-confirmation rule (same direction + Dow raw p < 0.05) were applied
  exactly as frozen. Dow dates are identical to S&P dates in this dataset,
  so condition day-sets transfer one-to-one.
- Standing caution from the coverage audit stands: pre-1992 Dow single-day
  prints carry a small typo risk; all Dow uses here are window/condition
  statistics over hundreds of days, which the audit deems insensitive to it.

## What this means, stated plainly

In 1966–1995, under the frozen definitions: **the sky did not predict market
direction at all, in any family, at any threshold.** Volatility was
statistically different during certain long sign/retrograde conditions —
but those conditions are era-sized blocks, the biggest ones line up exactly
with the 1973–75 bear market and the calm 1993–95 bull market, and the
method's p-values overstate certainty for block conditions. The honest
status of every corrected hit is: **a discovery-period association awaiting
the 1996–2026 validation test, where the same signs return in different
eras.** Per the frozen rules, only the corrected hits (36 primary + 4 F2)
are candidates for validation; everything suggestive stays unconfirmed and
gets no rescue.
