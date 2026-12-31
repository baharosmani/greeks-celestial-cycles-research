# Definitions Draft — Section 6 & 7 of Bahar's spec, proposed defaults
*Prepared by Muse, Dec 29, 2026. APPROVED BY BAHAR Dec 29, 2026 — these definitions are now FROZEN for the whole study. They do not change after results are seen. Final open item resolved the same morning: Bahar moved Rahu/Ketu INTO the primary body set (fitting the sidereal/Vedic frame). Node type for the build: Mean Node with Lahiri ayanamsa, stated on every output. Chiron remains in the later layer.*

## DECIDED (Bahar, Dec 29, 2026): SIDEREAL — Vedic / star-based zodiac is the primary system.
All sign positions, ingresses, and sign-condition tests use sidereal. (Ayanamsa: Lahiri, the standard Vedic value — Muse will state the exact ayanamsa used in every run so the work can be reproduced and cross-checked.)

## The one decision that was truly Bahar's
**Zodiac system: tropical or sidereal?**
- Tropical: signs tied to the seasons (Aries begins at the March equinox). Used by Western astrology. 
- Sidereal: signs tied to the actual star constellations behind the Sun. Used by Vedic (Indian) astrology.
- They currently differ by about 24 degrees — so "Saturn in Pisces" covers different date ranges in each system. This changes the data itself, so it must be chosen first.
- Muse's note: pick ONE as the primary system. Testing both and reporting both is allowed, but the primary must be named in advance, or the wide-net problem doubles.

## Proposed defaults for the rest (Bahar can approve as a block)
1. **Reference frame:** geocentric, apparent positions — the standard astrological frame, and the one that matches "as seen from Earth," which is what her framework describes.
2. **Bodies:** Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune, Pluto, **plus Rahu and Ketu (the lunar nodes — Mean Node, Lahiri)**, moved into the primary set by Bahar's decision on Dec 29, 2026, before any testing. (Chiron held for a later layer.)
3. **Aspects:** conjunction (0°), opposition (180°), square (90°), trine (120°), sextile (60°). Orb: 6° for all, 8° when the Sun or Moon is one of the two bodies. An aspect counts as an event on the day it becomes exact; the orb window around it is recorded as a sustained condition.
4. **Retrogrades:** the period from station retrograde to station direct, from the ephemeris. Two kinds of tests: (a) station days as events, (b) the whole retrograde period as a sustained condition vs. baseline.
5. **Ingress (sign change):** the day a planet enters a new sign is an event; the whole stay in the sign is a sustained condition (e.g., Saturn in Pisces, ~2.5 years — tested against baseline volatility/returns for that full span).
6. **Eclipses:** exact timestamp from the ephemeris; event window as below.
7. **Event window:** the event's trading day plus/minus 3 trading days (same as the pilot, for consistency), with the exact-day result also recorded separately. Sustained conditions use all their days.
8. **Session mapping (UTC → market):** convert the exact event moment to New York time. If it falls on a trading day before the 4:00 p.m. ET close, it belongs to that day. If after the close, or on a weekend/holiday, it belongs to the next trading day.
9. **Markets and coverage (from the Section 4 audit):**
   - S&P 500 cash: full range, 1966–2026. ✔
   - Dow Jones cash: full range, 1966–2026. ✔
   - Nasdaq-100 cash: from 1985 only.
   - ES futures: the full-size SP contract dates to 1982, but the **E-mini ES named in the spec launched 1997-09-09** (verified in the coverage audit, Dec 29, 2026 — this corrects the earlier shorthand). NQ (E-mini): 1999-06-21. YM (E-mini Dow): 2002-04-05. Never spliced with cash.
   - VIX exists only from 1990. Before 1990, "fear" is measured as realized volatility (rolling 10-day standard deviation of index returns) — labeled as such, never called VIX.
10. **Market outcomes (Section 7), fixed numbers:**
    - Daily return; absolute daily return; true range.
    - Realized volatility: rolling 10-trading-day standard deviation of daily returns.
    - Extreme up day: index gains ≥ +2% in a day. Extreme down day: ≤ −2%.
    - Crash day: ≤ −5% in a day. Drawdown event: −10% or more from a peak within 20 trading days.
    - Turning point (retrospective label only): a low or high followed by a ≥5% move the other way within 10 trading days.
11. **Discovery vs. validation split:** discovery on 1966–1995, validation on 1996–2026. A pattern found in discovery that does not repeat in validation is reported as not confirmed. No exceptions, no rescuing (per Section 10 of the spec).
12. **Multiple comparisons:** the total number of tests run is always reported next to any "hit," with a corrected significance threshold (Bonferroni or false-discovery-rate). A hit that only survives the uncorrected threshold is labeled "suggestive, not confirmed."

## Open items after approval
- ~~Exact final trading day of the study~~ — FIXED by the coverage audit (Dec 29, 2026): **2026-12-28**, the last completed trading day. Both primary series (S&P 500, Dow cash) obtained in full: 1966-01-03 → 2026-12-28, 15,348 trading days each. Audit: `coverage-audit.md`. One standing caution from the audit: the pre-1992 Dow segment (MeasuringWorth) carries a small single-day typo risk (~0.3% of days) — any finding resting on one specific pre-1992 Dow day must be re-verified before being believed.
- Enumerated list of combined configurations (Section 5) — written down and frozen before any of them are tested.
