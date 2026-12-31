# OPTIONS FOOTPRINTS — SUMMARY

*Run Dec 30, 2026, exactly as frozen in `footprints/test-list.md`
(frozen before any signal was computed or aligned). Her question:
"What is the first thing that they do?"*

**Labels: SPY options, not SPX. End-of-day data, daily resolution
only. A confirmed footprint means positioning statistically precedes
moves — it does NOT identify who positioned or why, and open
interest cannot distinguish opening buys from opening writes (a
surge in call OI is a surge in NEW call positions, side unknown).**

## The answer to her question, in one paragraph
The classic footprint — **put** positioning before plunges — is
**not there**. Put volume extremes, put OI builds, and out-of-the-
money put builds precede nothing at the battery's bar, in either
era: 63 put-family cells, zero confirmed, zero suggestive in the
plunge direction. What **is** there is the mirror image nobody
predicted: days when **new call positions open in size** (a top-
decile day-over-day build in call open interest) are followed by
**bigger next-day moves, with a fatter downside tail** — confirmed
in the full span and in the modern era (2017–2025), at rates roughly
double the ordinary day's. It is a footprint for *weather*, not for
direction: the average next-day return after these days is flat
(p = 0.38). Whoever opens call positions in size on those days, the
market moves hard the day after — and falls hard more often than
it rises hard.

## The battery
147 cells (7 signals × 7 outcomes × 3 spans), one Bonferroni bar
0.05/147 ≈ 3.4e-4, year-matched permutation (2,000 reps) on every
cell with raw p < 0.01: **6 confirmed / 8 suggestive / 126 null /
7 skipped** (all skips: the participation control in ERA1 — total
options volume grew so much across 18 years that the full-span top
decile is a modern-era level and only 9 ERA1 days reach it; the
frozen ≥20-day guard skipped those cells rather than grade them).

## Verdicts by signal family

**S5 — Call OI build, all calls (`dcall_oi_surge`): CONFIRMED
footprint (move size + downside tail; modern era).**
- FULL: next-day |return| ≥ 2% on **12.8%** of signal days vs
  7.4% of other days (all-days base 7.9%), p = 4.4e-5, permutation
  p = 0.0005. Next-day return ≤ −2%: **8.2%** vs 4.0% (base 4.5%),
  p = 5.1e-5, perm 0.0005.
- ERA2 (2017–2025): |return| ≥ 2% on **14.5%** vs 5.6%,
  p = 2.0e-7, perm 0.002; ≤ −2% on **10.1%** vs 3.1%,
  p = 1.4e-7, perm 0.0005.
- ERA1 (2008–2016): nothing — no confirmed or suggestive cell.
  At this bar the footprint is a **modern-era phenomenon**; the
  FULL confirmation rides on ERA2.
- Direction: none. Mean next-day return after signal days −0.02%
  vs +0.05% (p = 0.38); mean 5-day likewise null. The one
  suggestive direction cell (ERA2 up-day share 46.5% vs 56.4%,
  p = 0.0044) is the fattened downside tail showing through, not
  a forecast.

**S6 — Call OI build, out-of-the-money calls (`dcall_otm_oi_surge`):
CONFIRMED for move size — with a heavy rider (see Diagnostics).**
- FULL |return| ≥ 2%: **13.5%** vs 7.3%, p = 3.6e-6, perm 0.001.
  ERA2: **14.6%** vs 5.6%, p = 5.8e-7, perm 0.007. Both tails
  separately suggestive in FULL (down ≤ −2%: p = 0.0020; up ≥ +2%:
  p = 0.0008) — a two-tailed size effect.

**S2 — Put OI build, all puts: NULL.** Best cell in the family:
raw p = 0.13. Nothing anywhere near the bar, either era, any
outcome. A clean null.

**S3 — Put OI build, OTM puts: NULL.** Best cell raw p = 0.013
(ERA2 5-day up-share, and wrong-signed for the plunge story).
The insurance-buying footprint does not precede plunges at daily
resolution in SPY, 2008–2025.

**S1 — Put/call volume ratio extremes: NULL.** One suggestive
cell, a *deficit*: in ERA1, put-heavy volume days preceded FEWER
big moves (6.0% vs 10.1%, p = 0.0097, perm 0.042). Nothing in
FULL or ERA2.

**S4 — Call/put volume ratio extremes (mirror): NULL.** Two
era-isolated suggestives (ERA1 next-day up-share deficit 42.6%
vs 54.9%, p = 0.0053, perm 0.0085; ERA2 big-move deficit, p =
0.0051, perm 0.055 — the shuffle does not back the second). No
confirmed cell; the family does not clear the bar.

**S7 — Total options volume extremes (participation control):
NULL** in FULL and ERA2 (best raw p = 0.17); ERA1 untestable
(skipped, above). This matters: sheer busy-ness does not precede
big moves, so the S5/S6 confirmations are not a busy-day proxy
wearing a costume.

## Diagnostics (labeled post-hoc — run after the frozen verdicts,
they change no verdict, they bound the reading)
- **Weekday composition (S5):** surge days concentrate on
  Wednesdays (31.9%) and Fridays (31.4%) and almost vanish on
  Mondays (2.0%) — the options expiration/listing cycle is
  visibly in this signal. But matched weekday-for-weekday, the
  effect persists where the surges live: Wednesdays 13.9% vs
  7.3%, Fridays 16.2% vs 6.9% big-move rates. Weekday composition
  alone does not explain it away. (Tue/Thu matched cells flat.)
- **Same-day rider (S5):** 12.8% of surge days were themselves
  ≥2% days (vs 7.4%). Excluding every signal day that was itself
  extreme, the effect stands: calm-day call builds still precede
  big moves 10.2% vs 6.1%, and ≤ −2% days 6.1% vs 3.4%. Not just
  "big day follows big day."
- **Same-day rider (S6) — heavy:** 34.7% of OTM-call-build surge
  days were themselves ≥2% move days (vs 4.9%); median same-day
  |return| 1.6% vs 0.46%. Excluding them shrinks the next-day
  gap from +6.2 points to +1.8 (8.1% vs 6.3%). Much of S6's
  headline rides on days already exploding — upside call
  positioning during a rip is exactly what EOD data cannot order
  against the move. S6's confirmation stands under the frozen
  rules; its reading is the weakest of the confirmed cells.
- **Why puts might be silent (a reading, not a finding):** SPY
  puts are bought constantly as portfolio insurance — a routine
  flow in which an informed build would be diluted. Call OI
  builds are lumpier. The data cannot confirm this story; it is
  recorded because it predicts where a footprint would hide.

## What this does and does not establish
It establishes that in SPY, 2008–2025, one positioning series —
the day-over-day build in call open interest — statistically
precedes larger next-day moves with a fatter downside tail, at a
bar that has killed every other candidate in this project, and
that the put-side footprint her question pointed at does not
exist at daily resolution. It does not establish who builds those
call positions (buyers or writers — OI is blind to the side), why
(new-cycle contract mechanics are visibly part of the signal's
calendar), or any intent. It is a storm-warning-grade footprint,
not a direction signal: it belongs, if anywhere, beside the
gamma-sign and VIX components of the indicator — as a "tomorrow
is likelier than usual to be a big-move day, and the big move is
likelier than usual to be down" gauge for the modern era only.

## Files
- `test-list.md` — the frozen pre-registration.
- `build_signals.py`, `signals_daily.csv` — daily signals
  (4,513 days; daily totals cross-checked exactly against the
  amendment's independently built `spy_daily_totals.csv`).
- `run_footprints.py`, `footprints-results.csv` — the run and
  all 147 numbers, base rates beside conditional rates throughout.
