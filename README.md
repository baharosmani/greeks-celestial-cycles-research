# Greeks, Celestial Cycles, and Market Moves — A Research Project

An independent research project developed by Spring Sky Beauty, built and run with an AI research assistant.

## The question

Do patterns in the sky — moon phases, eclipses, planetary positions and aspects — show any real connection to how the stock market moves? And separately: do the options market's own pressure gauges (the "Greeks" — gamma, theta, vega and friends) say anything measurable about the move that comes next?

The rules were set before the data was touched: definitions frozen in advance, every test counted including the misses, and a result only counts if it survives fresh data it was not discovered on.

## The data

- S&P 500 and Dow Jones daily prices, 1966–2026 (about 15,300 trading days each)
- A day-by-day celestial calendar for the same 60 years (22,280 days)
- A worldwide check across 35 market series in about 31 countries
- SPY options data, 2008–2025, for the Greeks tests
- Public records for solar flares, geomagnetic storms, exchange holidays, and trader-position reports

## What the tests found

- **Direction: nothing.** Across hundreds of tests, no sky pattern predicted whether the market would go up or down. The event-based leads that looked promising in early data died when checked against fresh years.
- **The moon effect was real once, and then it ended.** Published studies reported that stocks did slightly better around new moons. Rebuilt from scratch, that effect reproduces almost exactly in the years the papers used (up to mid-2001) — and is simply gone from 2001 to today. It did not reverse. It stopped.
- **What does hold up is about size, not direction.** After days when options dealers were in a "short gamma" position, and after days of extreme fear (very high VIX), the next day's move was on average about twice as large as usual — up or down, no one can say. Builds in call-option positions showed the same pattern in recent years. These were confirmed on data the tests were not built on, and are the basis of a possible early-warning gauge — a warning, not a prediction.

## What's in this repository

- `project-plan.md` — the frozen plan: definitions, test rules, and corrections logged as the work went on
- `definitions-draft.md` — the exact definitions every test used
- `INDEX.md` — a map of the whole project
- `discovery-summary.md`, `indicator-summary.md`, `replay-summary.md`, `footprints-summary.md`, `cot-summary.md` — the results, in plain language
- `discovery-results.csv` — the raw result table of the discovery battery
- The Python scripts (`run_discovery.py`, `run_validation.py`, `run_replication.py`, `run_fade.py`, `run_schumann.py`, `run_machine_calendar.py`, and the event/calendar builders) — the code that ran the tests

## Honesty note

The null results are reported here on purpose. A test that finds nothing is still a finding, and this project counts it as one.
