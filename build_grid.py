#!/usr/bin/env python3
"""
Stage 1: ephemeris grid + daily sidereal positions, 1966-2026.
- Skyfield + DE421, geocentric APPARENT ecliptic longitudes (tropical).
- Sidereal = tropical - Lahiri ayanamsa.
  Lahiri implementation: A(T) = 23.8530556 deg + 1.3969713 deg/century * T,
  T = Julian centuries (TT) from J2000.0. I.e. anchor 23 deg 51' 11" at
  J2000.0, precession rate 50.290966 arcsec/Julian year. (Standard published
  Lahiri; Swiss Ephemeris Lahiri agrees to ~1 arcmin over this range.)
- Rahu = Mean Node (Meeus): Omega = 125.04452 - 1934.136261*T + 0.0020708*T^2
  + T^3/450000 (tropical). Ketu = Rahu + 180.
Outputs: grid_longitudes.npz (6-hourly unwrapped tropical longitudes),
         daily_positions.csv (noon UTC daily sidereal positions).
"""
import numpy as np
import pandas as pd
from skyfield.api import load
from skyfield import framelib

BASE = "/home/hatch/workspace/greeks-cycles-research"
ts = load.timescale()
eph = load(f"{BASE}/de421.bsp")
earth = eph["earth"]

BODIES = {  # output name -> de421 key
    "sun": "sun", "moon": "moon", "mercury": "mercury", "venus": "venus",
    "mars": "mars barycenter", "jupiter": "jupiter barycenter",
    "saturn": "saturn barycenter", "uranus": "uranus barycenter",
    "neptune": "neptune barycenter", "pluto": "pluto barycenter",
}
SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra",
         "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]

def ayanamsa_deg(tt_jd):
    T = (np.asarray(tt_jd) - 2451545.0) / 36525.0
    return 23.8530556 + 1.3969713 * T

def mean_node_tropical_deg(tt_jd):
    T = (np.asarray(tt_jd) - 2451545.0) / 36525.0
    return (125.04452 - 1934.136261 * T + 0.0020708 * T**2
            + T**3 / 450000.0) % 360.0

def geo_lon_deg(body_key, tt_array):
    """Vectorized geocentric apparent ecliptic longitude (tropical, deg 0-360)."""
    t = ts.tt_jd(tt_array)
    pos = earth.at(t).observe(eph[body_key]).apparent()
    # NOTE: pos.ecliptic_latlon() uses a J2000-fixed ecliptic frame in
    # Skyfield; for true tropical-of-date longitudes use the ecliptic
    # frame of date via frame_latlon (verified: Sun = 0 deg at the
    # 2025-03-20 equinox; Saturn = 330.00001 deg at its published
    # 2023-03-07 13:35 UTC tropical Pisces ingress).
    lon = pos.frame_latlon(framelib.ecliptic_frame)[1].degrees
    return np.asarray(lon) % 360.0

# ---------------- 6-hourly grid (padded) ----------------
tt_grid = np.arange(ts.utc(1965, 12, 25).tt, ts.utc(2027, 1, 6).tt, 0.25)
grid = {"tt": tt_grid}
for name, key in BODIES.items():
    lons = []
    for i in range(0, len(tt_grid), 4000):
        lons.append(geo_lon_deg(key, tt_grid[i:i + 4000]))
    lon = np.concatenate(lons)
    grid[name] = np.degrees(np.unwrap(np.radians(lon)))  # unwrapped tropical
    print("grid done:", name, flush=True)
# Rahu/Ketu unwrapped: node decreases steadily; build from formula on grid
rahu_trop = mean_node_tropical_deg(tt_grid)
grid["rahu"] = np.degrees(np.unwrap(np.radians(rahu_trop)))
grid["ketu"] = grid["rahu"] + 180.0
np.savez_compressed(f"{BASE}/grid_longitudes.npz", **grid)
print("grid saved:", len(tt_grid), "points")

# ---------------- daily positions at 12:00 UTC ----------------
days = pd.date_range("1966-01-01", "2026-12-31", freq="D")
tt_daily = ts.utc(days.year.values, days.month.values, days.day.values,
                  12, 0, 0).tt
aya = ayanamsa_deg(tt_daily)
out = {"date": days.strftime("%Y-%m-%d")}
trop = {}
for name, key in BODIES.items():
    lons = []
    for i in range(0, len(tt_daily), 4000):
        lons.append(geo_lon_deg(key, tt_daily[i:i + 4000]))
    trop[name] = np.concatenate(lons)
    print("daily done:", name, flush=True)
rahu_sid = (mean_node_tropical_deg(tt_daily) - aya) % 360.0
trop["rahu"] = (rahu_sid + aya) % 360.0  # keep dict complete (tropical)
sid = {n: (trop[n] - aya) % 360.0 for n in BODIES}
sid["rahu"] = rahu_sid
sid["ketu"] = (rahu_sid + 180.0) % 360.0
for name in list(BODIES) + ["rahu", "ketu"]:
    out[f"{name}_lon_sid"] = np.round(sid[name], 4)
    out[f"{name}_sign"] = [SIGNS[int(v // 30)] for v in sid[name]]
out["lunar_phase_angle_deg"] = np.round((sid["moon"] - sid["sun"]) % 360.0, 4)
df = pd.DataFrame(out)
df.to_csv(f"{BASE}/daily_positions.csv", index=False)
print("daily_positions.csv rows:", len(df))
print("ayanamsa 1966-01-01:", float(ayanamsa_deg(tt_daily[0])),
      "| 2000-01-01:", float(ayanamsa_deg(2451545.0)),
      "| 2026-12-31:", float(ayanamsa_deg(tt_daily[-1])))
