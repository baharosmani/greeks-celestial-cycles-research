#!/usr/bin/env python3
"""
DISCOVERY analysis 1966-1995 for the Greeks-Cycles study.
Implements definitions-draft.md (FROZEN) and primary-test-list.md (APPROVED, FROZEN) exactly.
Primary index: S&P 500 cash (data/spx_daily.csv). Dow confirmation for corrected hits.
Writes per-family CSVs to results_parts/ as it goes, then discovery-results.csv.
"""
import bisect
import json
from datetime import time as dtime
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from zoneinfo import ZoneInfo

BASE = Path(__file__).parent
PARTS = BASE / "results_parts"
PARTS.mkdir(exist_ok=True)
NY = ZoneInfo("America/New_York")
DISC_START = pd.Timestamp("1966-01-01")
DISC_END = pd.Timestamp("1995-12-31")
MIN_N = 5  # a test "runs" only if both samples have at least this many days

# ---------------------------------------------------------------- market data
def load_market(fname):
    df = pd.read_csv(BASE / "data" / fname, parse_dates=["date"])
    df = df.sort_values("date").reset_index(drop=True)
    df["ret"] = 100.0 * (df["close"] / df["close"].shift(1) - 1.0)
    df["absret"] = df["ret"].abs()
    return df

spx = load_market("spx_daily.csv")
dow = load_market("dow_daily.csv")
assert (spx["date"] == dow["date"]).all(), "SPX and Dow calendars differ!"
dates_list = [d.date() for d in spx["date"]]
ret = spx["ret"].to_numpy()
absret = spx["absret"].to_numpy()
dow_ret = dow["ret"].to_numpy()
dow_absret = dow["absret"].to_numpy()

disc_mask = (spx["date"] >= DISC_START) & (spx["date"] <= DISC_END) & spx["ret"].notna()
DISC = set(np.where(disc_mask)[0].tolist())
disc_sorted = sorted(DISC)
N_DISC = len(DISC)
print(f"Discovery trading days: {N_DISC}")

# ---------------------------------------------------------------- session mapping
def map_event(ts_utc):
    """UTC timestamp -> index of its trading day per frozen session mapping."""
    ts = pd.Timestamp(ts_utc)
    if ts.tzinfo is None:
        ts = ts.tz_localize("UTC")
    local = ts.tz_convert(NY)
    d = local.date()
    i = bisect.bisect_left(dates_list, d)
    if i < len(dates_list) and dates_list[i] == d and local.time() < dtime(16, 0):
        return i
    j = bisect.bisect_right(dates_list, d)
    return j if j < len(dates_list) else None

def window_days(event_indices):
    """Union of +/-3 trading-day windows around mapped events, clipped to discovery."""
    out = set()
    for i in event_indices:
        if i is None:
            continue
        for k in range(i - 3, i + 4):
            if k in DISC:
                out.add(k)
    return out

def events_in_discovery(timestamps):
    """Session-map events; keep those whose mapped trading day date is in 1966-1995."""
    mapped = []
    for ts in timestamps:
        i = map_event(ts)
        if i is not None and DISC_START <= spx["date"].iloc[i] <= DISC_END:
            mapped.append(i)
    return mapped

# ---------------------------------------------------------------- test runner
REGISTRY = {}  # (family, condition) -> sorted condition day indices (for Dow confirmation)

def run_tests(family, condition, cond_days, n_events):
    """Two Welch t-tests (mean return, mean abs return): condition vs all other discovery days."""
    cond = sorted(set(cond_days) & DISC)
    base = sorted(DISC - set(cond))
    REGISTRY[(family, condition)] = cond
    rows = []
    for outcome, arr in (("mean_return", ret), ("mean_abs_return", absret)):
        if len(cond) < MIN_N or len(base) < MIN_N:
            rows.append(dict(family=family, condition=condition, outcome=outcome,
                             n_condition_days=len(cond), n_events=n_events,
                             mean_condition=np.nan, mean_baseline=np.nan, diff=np.nan,
                             effect_size=np.nan, p_raw=np.nan,
                             classification="SKIPPED_N_TOO_SMALL", p_bh_q=np.nan,
                             dow_mean_condition=np.nan, dow_mean_baseline=np.nan,
                             dow_diff=np.nan, dow_p_raw=np.nan, dow_confirms=""))
            continue
        c, b = arr[cond], arr[base]
        p = stats.ttest_ind(c, b, equal_var=False).pvalue
        rows.append(dict(family=family, condition=condition, outcome=outcome,
                         n_condition_days=len(cond), n_events=n_events,
                         mean_condition=c.mean(), mean_baseline=b.mean(),
                         diff=c.mean() - b.mean(),
                         effect_size=(c.mean() - b.mean()) / b.std(ddof=1),
                         p_raw=p, classification="", p_bh_q=np.nan,
                         dow_mean_condition=np.nan, dow_mean_baseline=np.nan,
                         dow_diff=np.nan, dow_p_raw=np.nan, dow_confirms=""))
    return rows

def save_family(rows, name):
    df = pd.DataFrame(rows)
    df.to_csv(PARTS / f"family_{name}.csv", index=False)
    print(f"  family {name}: {len(df)} test rows written")
    return df

def bh_q(pvals):
    p = np.asarray(pvals, dtype=float)
    n = len(p)
    order = np.argsort(p)
    q = np.empty(n)
    prev = 1.0
    for rank in range(n, 0, -1):
        idx = order[rank - 1]
        prev = min(prev, p[idx] * n / rank)
        q[idx] = prev
    return q

# ---------------------------------------------------------------- extreme-day tallies
n_extreme = int((absret[disc_sorted] >= 2.0).sum())       # +/-2% days
n_crash = int((ret[disc_sorted] <= -5.0).sum())            # -5% crash days
print(f"Discovery extremes: {n_extreme} days with |ret|>=2%, {n_crash} crash days (ret<=-5%)")

def extreme_readout(label, covered):
    cov = sorted(set(covered) & DISC)
    obs_e = int((absret[cov] >= 2.0).sum()) if cov else 0
    obs_c = int((ret[cov] <= -5.0).sum()) if cov else 0
    frac = len(cov) / N_DISC
    return dict(family=label, covered_days=len(cov), pct_of_period=100 * frac,
                extreme_obs=obs_e, extreme_exp=n_extreme * frac,
                extreme_ratio=(obs_e / (n_extreme * frac)) if n_extreme * frac > 0 else np.nan,
                crash_obs=obs_c, crash_exp=n_crash * frac,
                crash_ratio=(obs_c / (n_crash * frac)) if n_crash * frac > 0 else np.nan)

readouts = []
all_primary = []

# ================================================================ FAMILY A — lunar
print("Family A: lunar phases")
lun = pd.read_csv(BASE / "events_lunar.csv")
rowsA, covA = [], set()
for phase, label in [("new_moon", "New moon"), ("first_quarter", "First quarter"),
                     ("full_moon", "Full moon"), ("last_quarter", "Last quarter")]:
    ev = events_in_discovery(lun.loc[lun.phase == phase, "datetime_utc"])
    w = window_days(ev)
    covA |= w
    rowsA += run_tests("A", label, w, len(ev))
all_primary += rowsA
save_family(rowsA, "A")
readouts.append(extreme_readout("A (lunar windows)", covA))

# ================================================================ FAMILY B — eclipses
print("Family B: eclipses")
ecl = pd.read_csv(BASE / "events_eclipses.csv")
rowsB, covB = [], set()
b_conds = [("Solar (all)", ecl.eclipse_kind == "solar"),
           ("Lunar (all)", ecl.eclipse_kind == "lunar"),
           ("Solar total", (ecl.eclipse_kind == "solar") & (ecl.eclipse_type == "total")),
           ("Lunar total", (ecl.eclipse_kind == "lunar") & (ecl.eclipse_type == "total"))]
for label, m in b_conds:
    ev = events_in_discovery(ecl.loc[m, "datetime_utc"])
    w = window_days(ev)
    covB |= w
    rowsB += run_tests("B", label, w, len(ev))
all_primary += rowsB
save_family(rowsB, "B")
readouts.append(extreme_readout("B (eclipse windows)", covB))

# ================================================================ FAMILY C — retrogrades
print("Family C: retrogrades")
retro = pd.read_csv(BASE / "events_retrogrades.csv",
                     parse_dates=["station_retrograde_utc", "station_direct_utc"])
for _c in ("station_retrograde_utc", "station_direct_utc"):
    if retro[_c].dt.tz is None:
        retro[_c] = retro[_c].dt.tz_localize("UTC")
_nat = retro[retro.station_retrograde_utc.isna() | retro.station_direct_utc.isna()]
if len(_nat):
    print(f"  NOTE: {len(_nat)} retrograde row(s) with missing station time dropped "
          f"(open period at calendar end; bodies: {sorted(_nat.body.unique())})")
retro = retro.dropna(subset=["station_retrograde_utc", "station_direct_utc"])
pos = pd.read_csv(BASE / "daily_positions.csv", parse_dates=["date"])
cal_dates = [d.date() for d in pos["date"]]
PLANETS8 = ["mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"]
rowsC = []
covC1, covC2, covC3 = set(), set(), set()
for body in PLANETS8:
    sub = retro[retro.body == body]
    # C1: sustained condition — calendar day d counts if station_R <= d 12:00 UTC < station_D
    retro_cal = set()
    n_periods = 0
    for _, r in sub.iterrows():
        lo = bisect.bisect_left(cal_dates, r.station_retrograde_utc.date())
        hi = bisect.bisect_right(cal_dates, r.station_direct_utc.date())
        hit = False
        for k in range(max(lo - 1, 0), min(hi + 1, len(cal_dates))):
            noon = pd.Timestamp(cal_dates[k], tz="UTC") + pd.Timedelta(hours=12)
            if r.station_retrograde_utc <= noon < r.station_direct_utc:
                retro_cal.add(cal_dates[k])
                hit = True
        if hit:
            n_periods += 1
    cond_days = {i for i in DISC if dates_list[i] in retro_cal}
    covC1 |= cond_days
    rowsC += run_tests("C1", f"{body.capitalize()} retrograde (period)", cond_days, n_periods)
    # C2 / C3: station days as events
    for sub_fam, col in (("C2", "station_retrograde_utc"), ("C3", "station_direct_utc")):
        ev = events_in_discovery(sub[col].astype(str))
        w = window_days(ev)
        if sub_fam == "C2":
            covC2 |= w
        else:
            covC3 |= w
        rowsC += run_tests(sub_fam, f"{body.capitalize()} station-{'R' if sub_fam=='C2' else 'D'}",
                           w, len(ev))
all_primary += rowsC
save_family(rowsC, "C")
readouts.append(extreme_readout("C1 (any-planet retrograde days)", covC1))
readouts.append(extreme_readout("C2 (station-R windows)", covC2))
readouts.append(extreme_readout("C3 (station-D windows)", covC3))

# ================================================================ FAMILY D — sign conditions
print("Family D: sign conditions")
BODIES11 = ["sun", "mercury", "venus", "mars", "jupiter", "saturn",
            "uranus", "neptune", "pluto", "rahu", "ketu"]
date_to_posrow = {d.date(): k for k, d in enumerate(pos["date"])}
rowsD = []
for body in BODIES11:
    col = pos[f"{body}_sign"].to_numpy()
    signs = {}
    for i in DISC:
        s = col[date_to_posrow[dates_list[i]]]
        signs.setdefault(s, set()).add(i)
    for sign in sorted(signs):
        label = f"{body.capitalize()} in {sign}"
        if body == "ketu":
            label += " (mirror of Rahu)"
        if body == "sun":
            label += " [CONTROL - seasonal]"
        rowsD += run_tests("D", label, signs[sign], np.nan)
all_primary += rowsD
save_family(rowsD, "D")
readouts.append(extreme_readout("D (sign conditions - covers 100% of days by construction)", DISC))

# ================================================================ FAMILY E — ingresses
print("Family E: ingresses")
ing = pd.read_csv(BASE / "events_ingresses.csv")
rowsE, covE = [], set()
for body in BODIES11:
    ev = events_in_discovery(ing.loc[ing.body == body, "datetime_utc"])
    w = window_days(ev)
    covE |= w
    rowsE += run_tests("E", f"{body.capitalize()} ingress", w, len(ev))
all_primary += rowsE
save_family(rowsE, "E")
readouts.append(extreme_readout("E (ingress windows)", covE))

# ================================================================ FAMILY F1 — aspects pooled by type
print("Family F1: aspects pooled")
asp = pd.read_csv(BASE / "events_aspects.csv")
rowsF1, covF = [], set()
ASPECTS5 = ["conjunction", "opposition", "square", "trine", "sextile"]
for atype in ASPECTS5:
    ev = events_in_discovery(asp.loc[asp.aspect == atype, "datetime_utc"])
    w = window_days(ev)
    covF |= w
    rowsF1 += run_tests("F1", f"All pairs - {atype}", w, len(ev))
all_primary += rowsF1
save_family(rowsF1, "F1")
readouts.append(extreme_readout("F1 (all aspect windows)", covF))

# ================================================================ classify PRIMARY
prim = pd.DataFrame(all_primary)
ran_mask = prim.classification != "SKIPPED_N_TOO_SMALL"
N_PRIMARY = int(ran_mask.sum())
BONF_P = 0.05 / N_PRIMARY
print(f"Primary tests actually ran: {N_PRIMARY}; Bonferroni alpha = {BONF_P:.3e}")
prim.loc[ran_mask, "p_bh_q"] = bh_q(prim.loc[ran_mask, "p_raw"].to_numpy())

def classify_p(p):
    if p < BONF_P:
        return "CORRECTED HIT"
    if p < 0.05:
        return "SUGGESTIVE"
    return "NOTHING"
prim.loc[ran_mask, "classification"] = [classify_p(p) for p in prim.loc[ran_mask, "p_raw"]]
prim.to_csv(PARTS / "primary_classified.csv", index=False)

# ================================================================ FAMILY F2 — per-pair sweep (SECONDARY)
print("Family F2: per-pair aspect sweep (secondary)")
pairs = (asp[["body_a", "body_b"]].drop_duplicates()
         .sort_values(["body_a", "body_b"]).itertuples(index=False))
rowsF2 = []
n_pairs = 0
for ba, bb in pairs:
    n_pairs += 1
    sub = asp[(asp.body_a == ba) & (asp.body_b == bb)]
    for atype in ASPECTS5:
        ts = sub.loc[sub.aspect == atype, "datetime_utc"]
        if len(ts) == 0:
            continue
        ev = events_in_discovery(ts)
        if len(ev) == 0:
            continue
        w = window_days(ev)
        rowsF2 += run_tests("F2", f"{ba.capitalize()}-{bb.capitalize()} {atype}", w, len(ev))
print(f"  pairs processed: {n_pairs}")
f2 = pd.DataFrame(rowsF2)
f2_ran = f2.classification != "SKIPPED_N_TOO_SMALL"
N_F2 = int(f2_ran.sum())
BONF_F2 = 0.05 / N_F2 if N_F2 else np.nan
print(f"F2 tests actually ran: {N_F2}; F2 Bonferroni alpha = {BONF_F2:.3e}")
f2.loc[f2_ran, "p_bh_q"] = bh_q(f2.loc[f2_ran, "p_raw"].to_numpy())
def classify_f2(p):
    if p < BONF_F2:
        return "CORRECTED HIT (F2)"
    if p < 0.05:
        return "SUGGESTIVE (F2)"
    return "NOTHING"
f2.loc[f2_ran, "classification"] = [classify_f2(p) for p in f2.loc[f2_ran, "p_raw"]]
save_family(rowsF2, "F2_raw")
f2.to_csv(PARTS / "family_F2.csv", index=False)
readouts.append(extreme_readout("F2 (same aspect windows as F1)", covF))

# ================================================================ Dow confirmation for corrected hits
print("Dow confirmation pass")
def dow_confirm(df):
    df = df.copy()
    hit_mask = df.classification.str.startswith("CORRECTED HIT")
    for idx in df.index[hit_mask]:
        r = df.loc[idx]
        cond = REGISTRY[(r.family, r.condition)]
        base = sorted(DISC - set(cond))
        arr = dow_ret if r.outcome == "mean_return" else dow_absret
        dc, db = arr[cond], arr[base]
        dp = stats.ttest_ind(dc, db, equal_var=False).pvalue
        df.loc[idx, "dow_mean_condition"] = dc.mean()
        df.loc[idx, "dow_mean_baseline"] = db.mean()
        df.loc[idx, "dow_diff"] = dc.mean() - db.mean()
        df.loc[idx, "dow_p_raw"] = dp
        df.loc[idx, "dow_confirms"] = bool(
            np.sign(dc.mean() - db.mean()) == np.sign(r["diff"]) and dp < 0.05)
    return df

prim = dow_confirm(prim)
f2 = dow_confirm(f2)

# ================================================================ final outputs
cols = ["family", "condition", "outcome", "n_condition_days", "n_events",
        "mean_condition", "mean_baseline", "diff", "effect_size", "p_raw",
        "classification", "p_bh_q", "dow_mean_condition", "dow_mean_baseline",
        "dow_diff", "dow_p_raw", "dow_confirms"]
out = pd.concat([prim[cols], f2[cols]], ignore_index=True)
out.to_csv(BASE / "discovery-results.csv", index=False)
pd.DataFrame(readouts).to_csv(PARTS / "extreme_readouts.csv", index=False)
with open(PARTS / "_meta.json", "w") as f:
    json.dump(dict(n_primary=N_PRIMARY, bonf_primary=BONF_P,
                   n_f2=N_F2, bonf_f2=BONF_F2, n_disc=N_DISC,
                   n_extreme=n_extreme, n_crash=n_crash), f, indent=1)

n_hit_p = int((prim.classification == "CORRECTED HIT").sum())
n_sug_p = int((prim.classification == "SUGGESTIVE").sum())
n_hit_f2 = int((f2.classification == "CORRECTED HIT (F2)").sum())
n_sug_f2 = int((f2.classification == "SUGGESTIVE (F2)").sum())
print(f"DONE. Primary: {N_PRIMARY} ran, {n_hit_p} corrected hits, {n_sug_p} suggestive.")
print(f"F2: {N_F2} ran, {n_hit_f2} corrected hits, {n_sug_f2} suggestive.")
