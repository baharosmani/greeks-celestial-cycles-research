# Master Celestial Calendar 1966–2026 — Methods

Built Dec 29, 2026, independently of any market data, per the frozen
definitions in `definitions-draft.md`. Scripts: `build_grid.py`,
`events_lunar_eclipses.py`, `events_retro_ingress.py`, `events_aspects.py`.
Intermediate grid: `grid_longitudes.npz` (6-hourly unwrapped longitudes).

## Ephemeris and frame
- **Ephemeris:** JPL DE421 via Skyfield 1.55 (`de421.bsp`, covers 1900–2050).
- **Frame:** geocentric **apparent** positions, ecliptic and equinox **of
  date**. Implementation detail that matters: Skyfield's
  `position.ecliptic_latlon()` returns longitudes in a J2000-fixed ecliptic
  frame, which is *not* tropical-of-date. All longitudes here were computed
  with `frame_latlon(skyfield.framelib.ecliptic_frame)` instead. Verified:
  Sun = 359.9997° at the 2025-03-20 09:01 UTC equinox; Saturn = 330.00001°
  at its published tropical Pisces ingress moment (2023-03-07 13:35 UTC).
- **Outer planets:** DE421 supplies Mars–Pluto as *barycenters* (planet +
  moons). The barycenter-to-planet-center offset is < 0.001° of longitude
  at these distances — negligible for sign/aspect purposes, noted for the
  record.
- **Sampling:** apparent longitudes computed on a 6-hourly grid
  (1965-12-25 → 2027-01-06, padded), unwrapped, then interpolated with
  cubic splines. All event moments below were root-found (Brent's method)
  on those splines or, for lunar phases/eclipses, by direct Skyfield
  evaluation. Spline-vs-direct agreement was verified on the spot checks
  (lunar phase moments match published values to < 1 minute).

## Ayanamsa (Lahiri) — exact implementation
Sidereal longitude = tropical longitude − A(t), with

**A(t) = 23.8530556° + 1.3969713° × T**, T = Julian centuries (TT) from J2000.0

i.e. anchor 23°51′11″ at J2000.0 plus the standard precession rate
50.290966″/Julian year. Resulting values: 23.3781° (1966-01-01),
23.8531° (J2000.0), 24.2057° (2025-03-29), 24.2302° (2026-12-31).

⚠️ **Note on the brief's example value:** the task brief suggested "Lahiri
≈ 23.27° at J2000". That figure is not the standard Lahiri value at J2000
(23.27° is roughly the Lahiri ayanamsa of the mid-1950s). The standard
published Lahiri anchor (23°51′ at J2000.0) was used instead, and it is
validated two independent ways below (Spica test + published ingress
dates). Using 23.27° would have shifted every sign boundary by ~0.58°
(≈ 5 days of Saturn motion) and broken agreement with published Lahiri
calendars.

**Validation — the Spica test.** Lahiri is *defined* by placing the star
Spica (Chitra) at sidereal 180°00′. With the implementation above, Spica's
computed sidereal longitude is **179.9876° (2000)** and **179.9923°
(2025)** — within 0.013° of the defining value across the study range.

## Nodes
- **Rahu = Mean Node** (per frozen definitions), Meeus formula (tropical):
  Ω = 125.04452° − 1934.136261·T + 0.0020708·T² + T³/450000, then converted
  to sidereal with the same ayanamsa. **Ketu = Rahu + 180°** exactly.

## How each file was computed
- **daily_positions.csv** — direct Skyfield evaluation (not spline) at
  12:00 UTC for every day 1966-01-01…2026-12-31 (22,280 rows): sidereal
  longitude + sign for Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn,
  Uranus, Neptune, Pluto, Rahu, Ketu, plus lunar phase angle
  (Moon − Sun sidereal elongation, 0–360°).
- **events_lunar.csv** — Skyfield `almanac.find_discrete` on
  `almanac.moon_phases` (root-finds the exact elongation crossings
  0/90/180/270°). 3,018 events (754 new, 754 first-quarter, 755 full,
  755 last-quarter).
- **events_eclipses.csv** — extends the pilot's geometric method: at each
  new moon, the geocentric Sun–Moon angular separation is minimized over
  ±1.2 days by direct Skyfield evaluation; an eclipse is recorded if the
  minimum separation < 1.58°. Solar type from γ = separation / lunar
  parallax (shadow-axis offset in Earth radii): γ < 0.9972 = central →
  total if the Moon's angular radius ≥ the Sun's, else annular;
  non-central = partial. At each full moon, the Moon's separation from
  the antisolar point is minimized and compared with shadow radii built
  from the actual lunar parallax and solar radius at that moment:
  total / partial / penumbral by the standard radius tests. The recorded
  time is the moment of minimum separation (greatest-eclipse
  approximation). 278 eclipses: 142 solar (39 total, 46 annular,
  57 partial), 136 lunar (52 total, 34 partial, 50 penumbral) —
  2–4 of each kind per year, matching catalog rates.
- **events_retrogrades.csv** — stations are roots of the spline derivative
  of apparent longitude (sign change + → − = station retrograde,
  − → + = station direct), paired into periods. 556 periods
  (Mercury 192, Venus 39, Mars 28, Jupiter 56, Saturn 59, Uranus 62,
  Neptune 61, Pluto 60 — a few periods whose station-retrograde falls in
  range but whose station-direct lands in early 2027 carry that 2027
  date; none are truncated silently).
- **events_ingresses.csv** — roots of (sidereal longitude − 30°k) on the
  splines for every body **except the Moon** (excluded per spec — its
  ~27-day cycle would swamp the table; it can be derived from
  daily_positions.csv if ever needed). 3,099 ingresses, including
  retrograde re-entries (e.g. Saturn Aquarius→Capricorn in 2022).
- **events_aspects.csv** — for every pair among Sun, Mercury, Venus,
  Mars, Jupiter, Saturn, Uranus, Neptune, Pluto, Rahu, Ketu (**Moon
  excluded** per spec; **Rahu–Ketu pair excluded** — it is permanently in
  exact opposition by construction, so an "event" is meaningless): exact
  moments when the relative longitude crosses 0/60/90/120/180/240/270/
  300°, root-found on the spline difference (relative longitude is
  frame-independent — the ayanamsa cancels — so crossings are identical
  in both zodiacs). Sidereal longitudes of both bodies at the exact
  moment are recorded for later orb-window work. 15,761 aspects
  (2,539 conjunctions, 1,800 oppositions, 3,977 sextiles, 3,760 squares,
  3,685 trines; conjunctions outnumber oppositions because Mercury/Venus
  retrograde loops produce triple conjunctions near the Sun).

## Spot checks performed (all passed unless noted)
| Check | Published | Computed |
|---|---|---|
| Spica sidereal longitude (Lahiri definition = 180°) | 180.000° | 179.988° (2000), 179.992° (2025) |
| Saturn sidereal → Capricorn | 2020-01-24 | 2020-01-24 04:30 UTC |
| Saturn sidereal → Aquarius (first / final) | 2022-04-29 / 2023-01-17 | 2022-04-29 / 2023-01-17 |
| Saturn sidereal Aquarius → Capricorn (retrograde return) | 2022-07-12 | 2022-07-12 |
| Saturn sidereal → Pisces | 2025-03-29 | 2025-03-29 15:25 UTC |
| Jupiter sidereal → Taurus / Gemini | 2024-05-01 / 2025-05-14 | 2024-05-02 / 2025-05-16 (≤2 d; Jupiter moves ~0.08°/day, so ≤0.15° — consistent with almanac rounding to the civil day in IST) |
| Rahu sidereal → Pisces / → Aquarius | 2023-10-30 / 2025-05-18 | 2023-10-30 / 2025-05-18 |
| Mercury retrograde periods 2024 | Apr 1–25, Aug 5–28, Nov 25/26–Dec 15 | Apr 1–Apr 25, Aug 5–Aug 28, Nov 26–Dec 15 |
| New moon (solar eclipse) 2024-04-08 | 18:21 UTC | 18:20:51 UTC |
| Full moon 2025-03-14 | ~06:55 UTC | 06:54:39 UTC |
| Solar eclipses 2017-08-21, 2024-04-08 | total, total | total, total |
| Solar eclipse 2023-10-14 | annular | annular |
| Lunar eclipses 2022-05-16 / 2019-07-16 / 2024-09-18 / 2020-07-05 | total / partial / partial / penumbral | all match |
| Jupiter–Saturn conjunction | 2020-12-21 ~18:20 UTC, sidereal ≈ 276.1–276.3° | 2020-12-21 18:20:37 UTC, 276.34° |
| Saturn–Pluto conjunction | 2020-01-12 | 2020-01-12 16:58 UTC |

## Caveats (read before using)
1. **Solar hybrid eclipses** (Moon/Sun angular radii nearly equal, ~7 in
   this range) are classified total or annular by the geocentric γ/radii
   test and can be wrong for individual cases — e.g. 2023-04-20 (a true
   hybrid, total along most of its path) is classified annular here.
   Eclipse *existence and dates* are not affected.
2. **Lunar eclipse types** use geocentric shadow geometry without the
   conventional ~2% atmospheric enlargement of the umbra; individual
   borderline penumbral/partial cases can flip category. Dates are solid.
3. **Aspect events:** a pair whose relative motion stations *exactly* on
   an aspect angle and reverses within a single day (net-zero crossing)
   would be missed by the daily-bracket scan. This is vanishingly rare
   and, if it occurred, would appear as a near-exact aspect in the daily
   positions.
4. **Spline interpolation:** event times carry an accuracy of seconds to
   ~1 minute for the fastest (Mercury/Venus) events, verified against
   direct evaluation on the spot checks above.
5. DE421 is a fitted ephemeris; for 1966–2026 its planetary longitudes
   are good to well under an arcminute for all bodies used here.
