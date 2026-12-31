# THE FEW'S FUTURES BOOK (COT) — SUMMARY

**Her question:** the CFTC publishes, every week, the actual futures
positions of the big categories — dealers, asset managers, leveraged
funds. Do their positions *walk in front of the market*?

**Short answer: after the numbers are public, essentially no — not for
direction. Within the same week, yes, strongly — but that is the book
being stamped by the move while it happens, not foresight. The only
clean forward-looking content is about move SIZE, not direction.**

Data: TFF futures-only, S&P 500 Consolidated (CFTC code 13874+),
864 weekly reports, Jun 2010 – Dec 2026. Full method: `test-list.md`
(frozen before outcomes were aligned) and `DATA-NOTES.md`.
Battery: 120 tests — 80 PREDICTIVE (only information already public:
positions published Friday, trading starts the next trading day) and
40 CONTEMPORANEOUS (same-week, labeled, never predictive).

---

## PREDICTIVE — what the few's book says about the future (80 tests: 3 confirmed / 23 suggestive / 54 null)

**Direction: no era-stable signal at the bar.** Three cells cleared
the strict Bonferroni bar, and two of the three carry flags:

- **Leveraged funds at their most net-short** (bottom decile of net
  %OI) → next 4 weeks averaged **−0.44%** vs a +1.06% base rate
  (p=0.0004). ⚠️ **Era-concentrated:** every one of the 86 signal
  weeks falls in 2017 or later (leveraged funds' structural short grew
  over the span, so the full-span bottom decile is a modern-era set).
  It survives year-matched shuffling *within* the modern era, but with
  zero pre-2017 signal weeks it cannot be called a stable law — it is
  a modern-era observation, stated as such.
- **Leveraged funds at their least net-short** (top decile) → larger
  next-week moves (see below), but the era split **reverses sign**
  pre-2017 (−1.07 pts) vs post-2017 (+0.74 pts). Flagged, not believed
  as a stable effect.
- Everything else directional — dealer extremes, asset-manager
  extremes, sharp changes in any book — is suggestive at best
  (e.g. sharp dealer position-change weeks → +1.19 pts over 4 weeks,
  p=0.007, above the bar) and mostly null.

**Move size: one clean predictive cell.** Weeks when **asset managers
sharply cut** their net position (bottom-decile weekly change) were
followed by a next week with average |move| **2.39%** vs a 1.64% base
(p=0.0002, at the bar), and it points the same way in both eras
(+0.63 pts pre-2017, +0.84 pts post-2017). Around it sits a broad
suggestive pattern — the same cell for leveraged funds' least-short
weeks confirmed at +0.72 pts but era-reversed (above); many other
big-position-change cells lean toward bigger following moves without
clearing the bar. Reading: **when the big books move sharply, the
following week tends to be a bigger-move week — turbulence, with no
reliable sign.** That is storm-warning material (size), not a
direction oracle.

## CONTEMPORANEOUS — the book and the same week (40 tests: 20 confirmed / 6 suggestive / 14 null) — NOT predictive

Within the week the positions were built, the associations are strong
and mechanical:

- **Asset managers:** weeks they added most to their net long, the
  S&P averaged **+1.25%** (base +0.25%); weeks they cut most,
  **−2.26%**, with only 21% of those weeks positive (base 61%).
- **Leveraged funds:** weeks they cut their shorts most, the market
  averaged **+1.76%** (78% positive); weeks they added most,
  **−1.51%** (25% positive). Their least-short weeks were down weeks
  on average (−0.77%).
- **Other reportables** mirror the same pattern (add-most weeks
  −1.01%, cut-most weeks +1.01%).
- **Dealers:** no directional pattern worth the name (their net-change
  extremes mark *big* weeks — |move| 2.41% vs 1.55% base — in either
  direction: the counterparty absorbing the flow).

Plain reading: the categories' books are **stamped by the week's move
as it happens** — leveraged funds chase and cover, asset managers'
net book rises and falls with the tape, dealers absorb the other
side. This is the plumbing visible in weekly snapshots. It is not
evidence that the positions caused the move, and by construction it
could never have been traded on: the snapshot is published after the
week ends.

## Verdict by category
- **Dealer/Intermediary:** predictive — null (one suggestive size
  cell). Contemporaneous — marks big weeks, no direction. The
  counterparty, not the signal.
- **Asset Manager/Institutional:** predictive — null for direction;
  **one confirmed size signal** (sharp cuts → bigger next-week
  moves, both eras). Contemporaneous — strongest in the battery:
  their book breathes with the same week's tape.
- **Leveraged Funds:** predictive — the only directional cells at the
  bar, both era-flagged (one modern-era-only, one era-reversed):
  **not a stable law**. Contemporaneous — strong mirror/chase
  pattern, mechanical.
- **Other Reportables:** predictive — null (suggestive size cells
  only). Contemporaneous — confirmed mirror pattern.

**Bottom line for the indicator question:** the few's futures book,
as published, does not hand the public a direction signal — by the
time the positions are public, their information is spent, and what
remains is a size/turbulence echo after the biggest books lurch.
The footprints are real; they are footprints *behind* the few, not
in front of them — with one narrow exception: sharp position cuts by
asset managers do precede bigger-move weeks, in both eras, at the
project's strict bar.
