# THE WARNING INDICATOR, REPLAYED — what it would have said, day by day

**READ THIS FIRST — what this is and what it is not.** This is a
*demonstration*, not a new test. We took the three gauges that were
already proven in the frozen tests, rebuilt them exactly the same
way, and replayed them over 2023–2025 — **the same years the gauges
were validated on.** So the table below shows you what the instrument
*looks like* and how it behaves; it is **not** fresh proof. The proof
lives in the earlier frozen tests (the gamma test and the footprints
test), where each gauge on its own held up across eras. The combined
levels here — CALM / WATCH / WARNING — are an illustration built on
top of that proof, and they have not yet been tested on years nobody
has looked at. That is the honest label, and it goes on the box.

*Labels: SPY, not SPX. The validated data ends December 12, 2025, so
the replay runs January 2023 through December 12, 2025 — 740 trading
days (739 with a next day to look at). Script: `run_replay.py`.
Every day, with its gauges and what happened next: `replay_daily.csv`.*

## The warning, in plain words

Every evening, after the market closes, the indicator looks at three
gauges — three separate pressure readings inside the machine:

1. **The gamma gauge.** Are the dealers in the *amplifying* position
   (short gamma — the state where their own forced trading pushes
   moves further instead of absorbing them)? This is our own
   computation from real open interest, the project's headline
   confirmed gauge.
2. **The fear gauge.** Is the VIX — the market's fear meter — at an
   extreme, 23.34 or higher (the frozen top-quarter line)?
3. **The footprint gauge.** Did call positions in SPY options build
   by a top-decile amount today — the one footprint the footprints
   test confirmed, the surge that in the modern era walks in front
   of big days with the heavy tail on the downside?

Then it speaks in three words:

- **CALM** — no gauges on. Ordinary weather.
- **WATCH** — one gauge on. Something is building.
- **WARNING** — two or three gauges on. *This is what is going on.
  This is how it looks. History says: protect yourself, size down,
  or walk away.*

It never says which way the market will go. It says **how big** the
next day is likely to move — and how much of that danger sits on the
downside. That is all it has ever claimed.

## What history showed after days like this (2023–2025 replay)

| the warning said | days | the next day moved, on average | next days that moved 2% or more | next days that fell 2% or more |
|---|---|---|---|---|
| **CALM** | 378 | 0.49% | 1.1% (4 of 378) | 0.5% (2 of 378) |
| **WATCH** | 305 | 0.74% | 2.6% (8 of 305) | 1.6% (5 of 305) |
| **WARNING** | 56 | **1.44%** | **19.6% (11 of 56)** | **10.7% (6 of 56)** |
| any day at all | 739 | 0.67% | 3.1% (23 of 739) | 1.8% (13 of 739) |

Read it the way she would read it out loud:

- On CALM days, tomorrow was almost always quiet — a half-percent
  wiggle, a big move one day in ninety.
- Each step up the ladder, the next day got rougher. WARNING days
  were followed by moves **nearly three times** the CALM size.
- WARNING days were rare — **56 days out of 739, about one day in
  thirteen** — yet they stood in front of **11 of the 23 big-move
  days** in the whole three years (about half of all of them), and
  **6 of the 13 hard falls**.
- And the warning is honest about direction even here: WARNING days
  were followed by big *up* days too (the biggest single one below
  is a +10.5% day). The gauge measures the storm's size, not its
  direction — the danger is simply weighted toward the downside:
  after a WARNING, a hard fall was about six times as likely as on
  an ordinary day (10.7% vs 1.8%).

## The ten strongest WARNING days — and what happened next

"Strongest" = the WARNING days followed by the largest next-day
moves. Gauges shown as (gamma / fear / footprint):

| the warning day | gauges on | the next day |
|---|---|---|
| Apr 8, 2025 | 2 (gamma + fear) | **+10.50%** |
| Apr 3, 2025 | 2 (gamma + fear) | **−5.85%** |
| Apr 9, 2025 | 2 (gamma + fear) | **−4.38%** |
| Aug 2, 2024 | **3 (all three)** | **−2.91%** |
| Mar 7, 2025 | **3 (all three)** | **−2.66%** |
| Apr 21, 2025 | 2 (gamma + fear) | +2.60% |
| Apr 17, 2025 | 2 (gamma + fear) | −2.38% |
| Aug 7, 2024 | 2 (gamma + fear) | +2.31% |
| Apr 15, 2025 | 2 (gamma + fear) | −2.22% |
| Apr 23, 2025 | 2 (gamma + fear) | +2.10% |

Anyone who traded through April 2025 will recognise that cluster
without being told what was in the news — the warning was lit,
day after day, through the whole storm. Six of these ten next days
were hard falls; four were violent rises. That is the instrument
telling the truth about itself: *it does not know which way. It
knows the machine is loaded.*

## Honest notes, in plain sight

- **What a WARNING is mostly made of, in these years:** the fear
  gauge only fires rarely (48 days in three years), so most WARNING
  days are *gamma + fear together*. The footprint gauge joined in on
  20 of the 56 WARNING days, and all three gauges burned together
  only 8 times. The gauges travel together in turbulent times — the
  frozen tests said the same, and this replay does not pretend
  otherwise.
- **In-sample, again:** these percentages describe 2023–2025, years
  the gauges were proven on. They show the shape of the instrument,
  not a promise about next year. A true out-of-sample grade needs
  fresh years, read the same frozen way.
- **Daily closes only.** The replay reads each day after its close
  and speaks about the next day. It sees nothing intraday.
- **Size, never direction; plumbing, never intent.** Nothing here
  says who moved, or why.

## Files
- `replay_daily.csv` — every day 2023-01-03..2025-12-12: the three
  gauge flags, the level, and the next day's return.
- `run_replay.py` — the replay, built only from the frozen
  definitions in `test-list.md` and `../footprints/test-list.md`.
