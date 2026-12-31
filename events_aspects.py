#!/usr/bin/env python3
"""
Stage 4: exact aspects, 1966-2026.
Pairs among Sun, Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune,
Pluto, Rahu, Ketu. Moon excluded (per spec for the primary aspect table);
Rahu-Ketu pair excluded (permanently in exact opposition by construction).
Relative longitude is identical in tropical and sidereal frames (the
ayanamsa cancels), so crossings are found on the tropical splines; the
sidereal longitudes of both bodies at the exact moment are recorded.
Outputs: events_aspects.csv
"""
import itertools
import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from skyfield.api import load

BASE = "/home/hatch/workspace/greeks-cycles-research"
ts = load.timescale()
g = np.load(f"{BASE}/grid_longitudes.npz")
tt = g["tt"]
T0 = ts.utc(1966, 1, 1).tt
T1 = ts.utc(2027, 1, 1).tt

def ayanamsa(tt_jd):
    T = (np.asarray(tt_jd, dtype=float) - 2451545.0) / 36525.0
    return 23.8530556 + 1.3969713 * T

BODIES = ["sun", "mercury", "venus", "mars", "jupiter", "saturn",
          "uranus", "neptune", "pluto", "rahu", "ketu"]
spl = {n: CubicSpline(tt, g[n]) for n in BODIES}
OFFSETS = {0: "conjunction", 60: "sextile", 90: "square", 120: "trine",
           180: "opposition", 240: "trine", 270: "square", 300: "sextile"}

xs = np.arange(tt[0], tt[-1], 1.0)
cache = {n: spl[n](xs) for n in BODIES}
rows = []
for a, b in itertools.combinations(BODIES, 2):
    if {a, b} == {"rahu", "ketu"}:
        continue
    cum = cache[a] - cache[b]
    f = lambda t, A=a, B=b: spl[A](t) - spl[B](t)
    for off, name in OFFSETS.items():
        idx = np.floor((cum - off) / 360.0).astype(int)
        chg = np.where(np.diff(idx) != 0)[0]
        for i in chg:
            step = idx[i + 1] - idx[i]
            if abs(step) != 1:
                continue
            target = off + 360.0 * (idx[i] + 1 if step > 0 else idx[i])
            r = brentq(lambda t: f(t) - target, xs[i], xs[i + 1], xtol=1e-8)
            if T0 <= r < T1:
                dt = pd.Timestamp(ts.tt_jd(r).utc_datetime()).tz_localize(None)
                rows.append(dict(
                    datetime_utc=dt.strftime("%Y-%m-%d %H:%M:%S"),
                    body_a=a, body_b=b, aspect=name,
                    aspect_angle_deg=int(off % 360 if off <= 180 else 360 - off)
                    if False else int(off if off <= 180 else 360 - off),
                    lon_a_sidereal_deg=round(float((spl[a](r) - ayanamsa(r)) % 360.0), 4),
                    lon_b_sidereal_deg=round(float((spl[b](r) - ayanamsa(r)) % 360.0), 4)))
    print("pair done:", a, b, "total rows:", len(rows), flush=True)
asp = pd.DataFrame(rows).sort_values("datetime_utc").reset_index(drop=True)
asp.to_csv(f"{BASE}/events_aspects.csv", index=False)
print("aspects total:", len(asp))
print(asp.aspect.value_counts().to_dict())
