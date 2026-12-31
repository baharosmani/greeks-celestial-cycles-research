#!/usr/bin/env python3
"""
VALIDATION phase for the Greeks-Cycles study.
Takes ONLY the corrected hits of the two discovery runs (plus the two F2
secondary leads) and re-tests each one, unchanged, on years it was NOT
discovered on. Method identical to run_discovery.py / run_1982.py:
S&P 500 cash primary, Dow confirmatory, Welch t-test, condition days vs all
other days of the validation period, event windows = event day +/-3 trading
days, session mapping per definitions-draft.md (FROZEN).

Batches:
  1 = 1966-run primary corrected hits (36)  -> VALIDATION 1996-01-01..2026-12-28
  2 = F2 leads Mercury-Mars square, Venus-Saturn trine (both outcomes; only
      the volatility rows were discovery corrected hits) -> 1996-01-01..2026-12-28
  3 = 1982-run corrected hits (46: 44 primary + 2 F2) -> VALIDATION 2004-01-01..2026-12-28

Verdicts (per batch, Bonferroni across the batch size N):
  CONFIRMED     same-direction effect AND batch-corrected p < 0.05 (S&P) AND Dow agrees
                (Dow = same direction as validation S&P effect, Dow raw p < 0.05)
  SUGGESTIVE    raw p < 0.05 only, or corrected-significant but Dow disagrees
  NOT CONFIRMED everything else (including significant effects in the OPPOSITE direction)
  NOT TESTABLE  condition has < 5 trading days in the validation window
Outputs: validation/validation-results.csv
"""
import bisect
import re
from datetime import time as dtime
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "validation"
OUT.mkdir(exist_ok=True)
NY = ZoneInfo("America/New_York")
MIN_N = 5  # same as discovery: a test runs only if both samples have >= 5 days
DATA_END = pd.Timestamp("2026-12-28")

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
ARR = {"mean_return": (ret, dow_ret), "mean_abs_return": (absret, dow_absret)}

def period_set(start, end):
    m = (spx["date"] >= start) & (spx["date"] <= end) & spx["ret"].notna()
    return set(np.where(m)[0].tolist())

# ---------------------------------------------------------------- session mapping (verbatim logic from run_discovery.py)
def map_event(ts_utc):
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

def events_in_period(timestamps, start, end):
    mapped = []
    for ts in timestamps:
        i = map_event(ts)
        if i is not None and start <= spx["date"].iloc[i] <= end:
            mapped.append(i)
    return mapped

def window_days(event_indices, pset):
    out = set()
    for i in event_indices:
        if i is None:
            continue
        for k in range(i - 3, i + 4):
            if k in pset:
                out.add(k)
    return out

# ---------------------------------------------------------------- shared data sources
pos = pd.read_csv(BASE / "daily_positions.csv", parse_dates=["date"])
cal_dates = [d.date() for d in pos["date"]]
date_to_posrow = {d.date(): k for k, d in enumerate(pos["date"])}

retro = pd.read_csv(BASE / "events_retrogrades.csv",
                    parse_dates=["station_retrograde_utc", "station_direct_utc"])
for _c in ("station_retrograde_utc", "station_direct_utc"):
    if retro[_c].dt.tz is None:
        retro[_c] = retro[_c].dt.tz_localize("UTC")
_nat = retro[retro.station_retrograde_utc.isna() | retro.station_direct_utc.isna()]
if len(_nat):
    print(f"NOTE: {len(_nat)} retrograde row(s) with missing station time dropped "
          f"(open period at calendar end; bodies: {sorted(_nat.body.unique())})")
retro = retro.dropna(subset=["station_retrograde_utc", "station_direct_utc"])

ing = pd.read_csv(BASE / "events_ingresses.csv")
asp = pd.read_csv(BASE / "events_aspects.csv")

# ---------------------------------------------------------------- condition builders (period-relative)
def sign_days(body, sign, pset):
    col = pos[f"{body}_sign"].to_numpy()
    return {i for i in pset if col[date_to_posrow[dates_list[i]]] == sign}

def retro_days(body, pset):
    """Whole-retrograde-period condition; calendar day d counts if
    station_R <= d 12:00 UTC < station_D (same rule as discovery)."""
    sub = retro[retro.body == body]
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
    return {i for i in pset if dates_list[i] in retro_cal}, n_periods

def ingress_days(body, pset, start, end):
    ev = events_in_period(ing.loc[ing.body == body, "datetime_utc"], start, end)
    return window_days(ev, pset), len(ev)

def aspect_days(ba, bb, atype, pset, start, end):
    sub = asp[((asp.body_a == ba) & (asp.body_b == bb) |
               (asp.body_a == bb) & (asp.body_b == ba)) & (asp.aspect == atype)]
    ev = events_in_period(sub["datetime_utc"], start, end)
    return window_days(ev, pset), len(ev)

def build_condition(family, condition, pset, start, end):
    """Return (cond_day_set, n_events_or_periods). Raises ValueError if unparseable."""
    if family == "D":
        m = re.match(r"^(\w+) in (\w+)", condition)
        if not m:
            raise ValueError(f"cannot parse sign condition: {condition}")
        return sign_days(m.group(1).lower(), m.group(2), pset), np.nan
    if family == "C1":
        m = re.match(r"^(\w+) retrograde \(period\)", condition)
        if not m:
            raise ValueError(f"cannot parse retrograde condition: {condition}")
        return retro_days(m.group(1).lower(), pset)
    if family == "E":
        m = re.match(r"^(\w+) ingress", condition)
        if not m:
            raise ValueError(f"cannot parse ingress condition: {condition}")
        return ingress_days(m.group(1).lower(), pset, start, end)
    if family == "F2":
        m = re.match(r"^(\w+)-(\w+) (\w+)$", condition)
        if not m:
            raise ValueError(f"cannot parse aspect condition: {condition}")
        return aspect_days(m.group(1).lower(), m.group(2).lower(), m.group(3), pset, start, end)
    raise ValueError(f"family {family} not reconstructible in validation script")

# ---------------------------------------------------------------- one validation test
def run_one(batch, drow, pset, start, end, batch_n):
    family, condition, outcome = drow["family"], drow["condition"], drow["outcome"]
    base_row = dict(
        batch=batch, family=family, condition=condition, configuration=condition,
        outcome=outcome,
        validation_window=f"{start.date()}..{end.date()}", batch_N=batch_n,
        disc_n_condition_days=drow["n_condition_days"],
        disc_mean_condition=drow["mean_condition"], disc_mean_baseline=drow["mean_baseline"],
        disc_diff=drow["diff"], disc_effect_size=drow["effect_size"],
        disc_p_raw=drow["p_raw"], disc_classification=drow["classification"],
        val_n_condition_days=np.nan, val_n_events=np.nan,
        val_mean_condition=np.nan, val_mean_baseline=np.nan, val_diff=np.nan,
        val_effect_size=np.nan, val_p_raw=np.nan, val_p_bonferroni=np.nan,
        dow_mean_condition=np.nan, dow_mean_baseline=np.nan, dow_diff=np.nan,
        dow_p_raw=np.nan, dow_agrees="", verdict="", note="")
    try:
        cond, n_ev = build_condition(family, condition, pset, start, end)
    except ValueError as e:
        base_row["verdict"] = "NOT TESTABLE"
        base_row["note"] = str(e)
        return base_row
    base = sorted(pset - set(cond))
    cond = sorted(set(cond) & pset)
    base_row["val_n_condition_days"] = len(cond)
    base_row["val_n_events"] = n_ev
    if len(cond) < MIN_N or len(base) < MIN_N:
        base_row["verdict"] = "NOT TESTABLE"
        base_row["note"] = (f"condition has {len(cond)} trading days in the validation "
                            f"window (minimum {MIN_N} to run, same rule as discovery)")
        return base_row
    arr_s, arr_d = ARR[outcome]
    c, b = arr_s[cond], arr_s[base]
    p = stats.ttest_ind(c, b, equal_var=False).pvalue
    dc, db = arr_d[cond], arr_d[base]
    dp = stats.ttest_ind(dc, db, equal_var=False).pvalue
    val_diff = c.mean() - b.mean()
    dow_diff = dc.mean() - db.mean()
    p_bonf = min(1.0, p * batch_n)
    dow_agrees = bool(np.sign(dow_diff) == np.sign(val_diff) and dp < 0.05)
    same_dir = np.sign(val_diff) == np.sign(drow["diff"])
    base_row.update(
        val_mean_condition=c.mean(), val_mean_baseline=b.mean(), val_diff=val_diff,
        val_effect_size=val_diff / b.std(ddof=1), val_p_raw=p, val_p_bonferroni=p_bonf,
        dow_mean_condition=dc.mean(), dow_mean_baseline=db.mean(), dow_diff=dow_diff,
        dow_p_raw=dp, dow_agrees=dow_agrees)
    if not same_dir:
        base_row["verdict"] = "NOT CONFIRMED"
        base_row["note"] = "effect REVERSED direction vs discovery"
    elif p_bonf < 0.05 and dow_agrees:
        base_row["verdict"] = "CONFIRMED"
    elif p_bonf < 0.05 and not dow_agrees:
        base_row["verdict"] = "SUGGESTIVE"
        base_row["note"] = "survives batch Bonferroni on S&P but Dow disagrees"
    elif p < 0.05:
        base_row["verdict"] = "SUGGESTIVE"
        base_row["note"] = "raw p < 0.05 only; fails batch Bonferroni"
    else:
        base_row["verdict"] = "NOT CONFIRMED"
    return base_row

# ---------------------------------------------------------------- assemble batches
disc = pd.read_csv(BASE / "discovery-results.csv")
b1_items = disc[disc.classification == "CORRECTED HIT"].reset_index(drop=True)
assert len(b1_items) == 36, len(b1_items)
b2_items = disc[(disc.family == "F2") &
                (disc.condition.isin(["Mercury-Mars square", "Venus-Saturn trine"]))].reset_index(drop=True)
assert len(b2_items) == 4, len(b2_items)

r82 = pd.read_csv(BASE / "run-1982" / "results-1982.csv")
b3_items = r82[(r82.period == "discovery_1982_2003") &
               (r82.classification.isin(["CORRECTED HIT", "CORRECTED HIT (F2)"]))].reset_index(drop=True)
assert len(b3_items) == 46, len(b3_items)

VAL1_START, VAL1_END = pd.Timestamp("1996-01-01"), DATA_END
VAL3_START, VAL3_END = pd.Timestamp("2004-01-01"), DATA_END
pset1 = period_set(VAL1_START, VAL1_END)
pset3 = period_set(VAL3_START, VAL3_END)
print(f"Validation 1996-2026 trading days: {len(pset1)}")
print(f"Validation 2004-2026 trading days: {len(pset3)}")

rows = []
for _, drow in b1_items.iterrows():
    rows.append(run_one(1, drow, pset1, VAL1_START, VAL1_END, len(b1_items)))
for _, drow in b2_items.iterrows():
    rows.append(run_one(2, drow, pset1, VAL1_START, VAL1_END, len(b2_items)))
for _, drow in b3_items.iterrows():
    rows.append(run_one(3, drow, pset3, VAL3_START, VAL3_END, len(b3_items)))

out = pd.DataFrame(rows)
cols = ["batch", "family", "condition", "configuration", "outcome", "validation_window",
        "batch_N", "disc_n_condition_days", "disc_mean_condition", "disc_mean_baseline",
        "disc_diff", "disc_effect_size", "disc_p_raw", "disc_classification",
        "val_n_condition_days", "val_n_events", "val_mean_condition", "val_mean_baseline",
        "val_diff", "val_effect_size", "val_p_raw", "val_p_bonferroni",
        "dow_mean_condition", "dow_mean_baseline", "dow_diff", "dow_p_raw",
        "dow_agrees", "verdict", "note"]
out[cols].to_csv(OUT / "validation-results.csv", index=False)

for b in (1, 2, 3):
    sub = out[out.batch == b]
    vc = sub.verdict.value_counts().to_dict()
    print(f"Batch {b}: N={len(sub)}  " +
          "  ".join(f"{k}={vc.get(k, 0)}" for k in
                    ["CONFIRMED", "SUGGESTIVE", "NOT CONFIRMED", "NOT TESTABLE"]))
print("DONE.")
