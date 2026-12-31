#!/usr/bin/env python3
"""
Stage 2: lunar phase events + eclipses, 1966-2026.
- Phases: Skyfield almanac.find_discrete (root-finds exact moments of
  elongation = 0/90/180/270 deg).
- Eclipses: at each new/full moon, minimize the geocentric angular separation
  (Sun-Moon for solar; Moon vs antisolar point for lunar) over +/-1.2 days
  with direct Skyfield evaluations; classify by angular radii / shadow radii.
Outputs: events_lunar.csv, events_eclipses.csv
"""
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from skyfield import almanac
from skyfield.api import load, Star

BASE = "/home/hatch/workspace/greeks-cycles-research"
ts = load.timescale()
eph = load(f"{BASE}/de421.bsp")
earth, sun, moon = eph["earth"], eph["sun"], eph["moon"]

t0, t1 = ts.utc(1965, 12, 25), ts.utc(2027, 1, 6)
times, phases = almanac.find_discrete(t0, t1, almanac.moon_phases(eph))
PH = {0: ("new_moon", 0), 1: ("first_quarter", 90),
      2: ("full_moon", 180), 3: ("last_quarter", 270)}
rows = []
for t, ph in zip(times, phases):
    dt = pd.Timestamp(t.utc_datetime()).tz_localize(None)
    if pd.Timestamp("1966-01-01") <= dt < pd.Timestamp("2027-01-01"):
        name, elong = PH[int(ph)]
        rows.append(dict(datetime_utc=dt.strftime("%Y-%m-%d %H:%M:%S"),
                         phase=name, elongation_deg=elong, _tt=t.tt))
lun = pd.DataFrame(rows)
lun.to_csv(f"{BASE}/events_lunar.csv",
           columns=["datetime_utc", "phase", "elongation_deg"], index=False)
print("lunar events:", len(lun),
      lun.phase.value_counts().to_dict(), flush=True)

# ---------------- eclipses ----------------
def sun_moon_sep(tt):
    t = ts.tt_jd(tt)
    e = earth.at(t)
    return e.observe(moon).separation_from(e.observe(sun)).degrees

def antisolar_sep(tt):
    t = ts.tt_jd(tt)
    e = earth.at(t)
    ra, dec, _ = e.observe(sun).radec()
    anti = Star(ra_hours=(ra.hours + 12.0) % 24.0, dec_degrees=-dec.degrees)
    return e.observe(moon).separation_from(e.observe(anti)).degrees

def radii(tt):
    t = ts.tt_jd(tt)
    e = earth.at(t)
    d_m = e.observe(moon).distance().km
    d_s = e.observe(sun).distance().km
    moon_r = np.degrees(np.arcsin(1737.4 / d_m))
    sun_r = np.degrees(np.arcsin(696000.0 / d_s))
    pi_m = np.degrees(np.arcsin(6378.14 / d_m))   # lunar horizontal parallax
    pi_s = np.degrees(np.arcsin(6378.14 / d_s))
    return moon_r, sun_r, pi_m, pi_s

erows = []
nm = lun[lun.phase == "new_moon"]
fm = lun[lun.phase == "full_moon"]
for _, r in nm.iterrows():
    tt0 = r._tt
    res = minimize_scalar(sun_moon_sep, bounds=(tt0 - 1.2, tt0 + 1.2),
                          method="bounded", options={"xatol": 1e-6})
    s = float(res.fun)
    if s < 1.58:
        mr, sr, pi_m, _ = radii(res.x)
        gamma = s / pi_m  # shadow-axis offset from geocenter, Earth radii
        if gamma < 0.9972:  # central eclipse (shadow axis hits Earth)
            typ = "total" if mr >= sr else "annular"
        else:
            typ = "partial"
        dt = pd.Timestamp(ts.tt_jd(res.x).utc_datetime()).tz_localize(None)
        erows.append(dict(datetime_utc=dt.strftime("%Y-%m-%d %H:%M:%S"),
                          eclipse_kind="solar", eclipse_type=typ,
                          min_separation_deg=round(s, 4),
                          gamma=round(float(gamma), 4)))
for _, r in fm.iterrows():
    tt0 = r._tt
    res = minimize_scalar(antisolar_sep, bounds=(tt0 - 1.2, tt0 + 1.2),
                          method="bounded", options={"xatol": 1e-6})
    a = float(res.fun)
    mr, sr, pi_m, pi_s = radii(res.x)
    umbra = pi_m + pi_s - sr
    penum = pi_m + pi_s + sr
    if a < penum + mr:
        typ = ("total" if a < umbra - mr else
               "partial" if a < umbra + mr else "penumbral")
        dt = pd.Timestamp(ts.tt_jd(res.x).utc_datetime()).tz_localize(None)
        erows.append(dict(datetime_utc=dt.strftime("%Y-%m-%d %H:%M:%S"),
                          eclipse_kind="lunar", eclipse_type=typ,
                          min_separation_deg=round(a, 4)))
ecl = pd.DataFrame(erows).sort_values("datetime_utc").reset_index(drop=True)
ecl.to_csv(f"{BASE}/events_eclipses.csv", index=False)
print("eclipses:", len(ecl), ecl.groupby(["eclipse_kind", "eclipse_type"]).size().to_dict())
for d in ["2017-08-21", "2024-04-08", "2023-10-14", "2015-09-28", "2019-07-02"]:
    hit = ecl[ecl.datetime_utc.str.startswith(d)]
    print("check", d, "->", hit[["eclipse_kind", "eclipse_type"]].values.tolist())
yrs = ecl.datetime_utc.str[:4].astype(int)
print("per-year solar:", ecl[ecl.eclipse_kind == "solar"].groupby(yrs[ecl.eclipse_kind == "solar"]).size().describe()[["min", "max"]].to_dict())
print("per-year lunar:", ecl[ecl.eclipse_kind == "lunar"].groupby(yrs[ecl.eclipse_kind == "lunar"]).size().describe()[["min", "max"]].to_dict())
