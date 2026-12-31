#!/usr/bin/env python3
"""
Pilot test: market behavior (VIX, S&P 500) around full moons, new moons, and eclipses, 2015-2025.
- Market data: CBOE daily VIX history CSV, CBOE daily SPX history CSV (closes).
- Moon phases: computed with Skyfield (DE421 ephemeris), find_discrete on almanac.moon_phases.
- Eclipses: computed from geometry at each new/full moon:
    solar  - geocentric Sun-Moon angular separation at conjunction < 1.58 deg
    lunar  - angle between Moon and antisolar point at opposition < 1.46 deg (penumbral or deeper)
  (standard approximate geocentric eclipse criteria; validated against well-known eclipse dates below)
- Windows measured in TRADING days: nearest trading day to the event, stats from -3 to +3 trading days.
"""
import numpy as np
import pandas as pd
from scipy import stats
from skyfield import almanac
from skyfield.api import load

BASE = "/home/hatch/workspace/greeks-cycles-research"
START, END = "2015-01-01", "2025-12-31"

# ---------- market data ----------
vix = pd.read_csv(f"{BASE}/data/vix.csv", usecols=["DATE", "CLOSE"])
vix["date"] = pd.to_datetime(vix["DATE"], format="%m/%d/%Y")
vix = vix.rename(columns={"CLOSE": "vix"})[["date", "vix"]]

spx = pd.read_csv(f"{BASE}/data/spx.csv", usecols=["DATE", "SPX"])
spx["date"] = pd.to_datetime(spx["DATE"], format="%m/%d/%Y")
spx = spx.rename(columns={"SPX": "spx"})[["date", "spx"]]

mkt = vix.merge(spx, on="date", how="inner").sort_values("date").reset_index(drop=True)
tdates = mkt["date"].values  # trading days

def nearest_td_idx(d):
    """Index of trading day nearest (calendar) to date d."""
    dd = np.datetime64(pd.Timestamp(d).date())
    return int(np.argmin(np.abs(tdates - dd)))

def window_stats(d):
    i = nearest_td_idx(d)
    lo, hi = i - 3, i + 3
    vix_chg = (mkt.vix[hi] / mkt.vix[lo] - 1) * 100
    spx_chg = (mkt.spx[hi] / mkt.spx[lo] - 1) * 100
    cls = "UP" if spx_chg > 0.5 else ("DOWN" if spx_chg < -0.5 else "FLAT")
    return dict(
        nearest_trading_day=str(mkt.date[i].date()),
        vix_close_nearest=round(float(mkt.vix[i]), 2),
        vix_pct_change_window=round(float(vix_chg), 3),
        spx_pct_change_window=round(float(spx_chg), 3),
        spx_window_class=cls,
    )

# ---------- astronomy ----------
ts = load.timescale()
eph = load("de421.bsp")
t0 = ts.utc(2014, 12, 20)
t1 = ts.utc(2026, 1, 10)
times, phases = almanac.find_discrete(t0, t1, almanac.moon_phases(eph))
# phases: 0=new, 1=first quarter, 2=full, 3=last quarter
sun, moon, earth = eph["sun"], eph["moon"], eph["earth"]

events = []
for t, ph in zip(times, phases):
    if ph not in (0, 2):
        continue
    d = pd.Timestamp(t.utc_datetime()).tz_localize(None)
    if not (pd.Timestamp(START) <= d <= pd.Timestamp(END) + pd.Timedelta(days=1)):
        continue
    kind = "new_moon" if ph == 0 else "full_moon"
    # geometry at the phase moment
    e = earth.at(t)
    mpos = e.observe(moon)
    spos = e.observe(sun)
    sep = mpos.separation_from(spos).degrees  # Sun-Moon angular separation
    eclipse = ""
    if ph == 0 and sep < 1.45:
        eclipse = "solar_eclipse"
    if ph == 2 and (180.0 - sep) < 1.46:
        eclipse = "lunar_eclipse"
    rec = dict(event_date_utc=str(d.date()), event_time_utc=d.strftime("%H:%M"),
               event_type=kind, eclipse=eclipse)
    rec.update(window_stats(d))
    events.append(rec)

ev = pd.DataFrame(events).sort_values("event_date_utc").reset_index(drop=True)
ev.to_csv(f"{BASE}/pilot-events.csv", index=False)

# ---------- validation of eclipse computation ----------
known = {  # well-known eclipses that MUST be in the computed list
    "2015-03-20": "solar_eclipse", "2015-09-28": "lunar_eclipse",
    "2017-08-21": "solar_eclipse", "2017-02-10": "lunar_eclipse",
    "2024-04-08": "solar_eclipse", "2024-09-18": "lunar_eclipse",
    "2020-12-14": "solar_eclipse", "2019-07-02": "solar_eclipse",
}
ecl_dates = {r.event_date_utc: r.eclipse for r in ev.itertuples() if r.eclipse}
val = {d: (ecl_dates.get(d) == k) for d, k in known.items()}

# ---------- group summaries ----------
def summarize(df):
    return dict(
        n=len(df),
        vix_level_mean=round(df.vix_close_nearest.mean(), 2),
        vix_level_median=round(df.vix_close_nearest.median(), 2),
        vix_chg_mean=round(df.vix_pct_change_window.mean(), 3),
        vix_chg_median=round(df.vix_pct_change_window.median(), 3),
        spx_chg_mean=round(df.spx_pct_change_window.mean(), 3),
        spx_chg_median=round(df.spx_pct_change_window.median(), 3),
        up=int((df.spx_window_class == "UP").sum()),
        down=int((df.spx_window_class == "DOWN").sum()),
        flat=int((df.spx_window_class == "FLAT").sum()),
    )

full = ev[ev.event_type == "full_moon"]
new = ev[ev.event_type == "new_moon"]
ecl = ev[ev.eclipse != ""]
sol = ev[ev.eclipse == "solar_eclipse"]
lun = ev[ev.eclipse == "lunar_eclipse"]

S = dict(full=summarize(full), new=summarize(new), eclipses=summarize(ecl),
         solar=summarize(sol), lunar=summarize(lun))

def tests(a, b, col):
    t = stats.ttest_ind(a[col], b[col], equal_var=False)
    u = stats.mannwhitneyu(a[col], b[col], alternative="two-sided")
    return dict(t_stat=round(float(t.statistic), 3), t_p=round(float(t.pvalue), 4),
                u_stat=round(float(u.statistic), 1), u_p=round(float(u.pvalue), 4))

T = dict(
    vix_level=tests(full, new, "vix_close_nearest"),
    vix_change=tests(full, new, "vix_pct_change_window"),
    spx_change=tests(full, new, "spx_pct_change_window"),
)

# baseline context: all possible 7-trading-day windows in the period
mm = mkt[(mkt.date >= START) & (mkt.date <= END)].reset_index(drop=True)
base_spx = (mm.spx.shift(-3) / mm.spx.shift(3) - 1).dropna() * 100
base_vix = (mm.vix.shift(-3) / mm.vix.shift(3) - 1).dropna() * 100
baseline = dict(spx_chg_mean=round(float(base_spx.mean()), 3),
                spx_up_pct=round(float((base_spx > 0.5).mean()) * 100, 1),
                spx_down_pct=round(float((base_spx < -0.5).mean()) * 100, 1),
                spx_flat_pct=round(float((base_spx.abs() <= 0.5).mean()) * 100, 1),
                vix_chg_mean=round(float(base_vix.mean()), 3),
                vix_level_mean=round(float(mm.vix.mean()), 2))

import json
print("ECLIPSE VALIDATION (known dates found?):", val)
print("COUNTS: full =", len(full), "| new =", len(new),
      "| solar ecl =", len(sol), "| lunar ecl =", len(lun))
print(json.dumps(S, indent=1))
print("TESTS full-vs-new:", json.dumps(T, indent=1))
print("BASELINE (all windows 2015-2025):", json.dumps(baseline, indent=1))
print("ECLIPSE DATES:", sorted(ecl_dates.items()))
