#!/usr/bin/env python3
"""
Machine-calendar tests — runs machine-calendar/test-list.md EXACTLY as frozen
(Dec 30, 2026). S&P 500 primary, Dow confirmatory, VIX where it exists.
Periods: FULL 1966-2026, PRE 1966-2000, POST 2001-2026 (pre-registered split).
Battery = 165 tests; Bonferroni threshold = 0.05/165.
Writes machine-calendar-results.csv next to this script.
"""
import glob
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

BASE = Path(__file__).parent
DATA = BASE.parent / "data"
BONF = 0.05 / 165.0

# ------------------------------------------------------------------ load data
def load_market(fname):
    df = pd.read_csv(DATA / fname, parse_dates=["date"])
    df = df.sort_values("date").reset_index(drop=True)
    df["ret"] = 100.0 * (df["close"] / df["close"].shift(1) - 1.0)
    df["absret"] = df["ret"].abs()
    return df

spx = load_market("spx_daily.csv")
dow = load_market("dow_daily.csv")
assert (spx["date"] == dow["date"]).all(), "SPX/Dow calendars differ"
dates = spx["date"]
date_to_idx = {d: i for i, d in enumerate(dates)}
trading = set(dates)

vix = pd.read_csv(DATA / "vix.csv")
vix["date"] = pd.to_datetime(vix["DATE"], format="%m/%d/%Y")
vix = vix.set_index("date")["CLOSE"]
spx["vix"] = spx["date"].map(vix)

spx["dow_ret"] = dow["ret"].values
spx["dow_absret"] = dow["absret"].values
df = spx.dropna(subset=["ret"]).reset_index(drop=True)
date_to_idx = {d: i for i, d in enumerate(df["date"])}

# ------------------------------------------------------------------ events
def third_friday(year, month):
    """Third Friday of the month; if not a trading day, preceding trading day."""
    d = pd.Timestamp(year, month, 1)
    # first Friday
    offset = (4 - d.weekday()) % 7
    tf = d + pd.Timedelta(days=offset + 14)
    while tf not in trading and tf > d:
        tf -= pd.Timedelta(days=1)
    return tf if tf in trading else None

def last_trading_day(year, month):
    days = [d for d in df["date"] if d.year == year and d.month == month]
    return days[-1] if days else None

years = range(1966, 2027)
opex, witching = [], []
for y in years:
    for m in range(1, 13):
        tf = third_friday(y, m)
        if tf is not None:
            opex.append(tf)
            if m in (3, 6, 9, 12):
                witching.append(tf)

month_end, quarter_end, tom = [], [], []
for y in years:
    for m in range(1, 13):
        le = last_trading_day(y, m)
        if le is not None:
            month_end.append(le)
            if m in (3, 6, 9, 12):
                quarter_end.append(le)
# turn of month: last trading day of month + first 3 trading days of next month
all_days = list(df["date"])
for i, d in enumerate(all_days):
    nxt = all_days[i + 1] if i + 1 < len(all_days) else None
    if nxt is None or nxt.month != d.month or nxt.year != d.year:
        tom.append(d)  # last trading day of its month
    # first 3 trading days of a month: day is within first 3 trading days
for ym, grp in df.groupby([df["date"].dt.year, df["date"].dt.month]):
    tom.extend(list(grp["date"].head(3)))
tom = sorted(set(tom))

fomc = []
for f in sorted(glob.glob(str(BASE / "fomc_*.txt"))):
    for line in Path(f).read_text().split():
        fomc.append(pd.Timestamp(line.strip()))
fomc = sorted(set(fomc))
fomc_in_data = [d for d in fomc if d in date_to_idx]
print(f"FOMC dates loaded: {len(fomc)} total, {len(fomc_in_data)} are trading days in data")
if fomc:
    print(f"FOMC coverage: {min(fomc).date()} -> {max(fomc).date()}")

EVENTS = {
    "OPEX": opex,
    "WITCHING": witching,
    "MONTH_END": month_end,
    "QUARTER_END": quarter_end,
    "FOMC": fomc_in_data,
    "TOM": tom,
}

def window_indices(event_dates, halfwidth):
    idx = set()
    for d in event_dates:
        if d in date_to_idx:
            i = date_to_idx[d]
            for j in range(max(0, i - halfwidth), min(len(df), i + halfwidth + 1)):
                idx.add(j)
    return idx

PERIODS = {
    "FULL": (pd.Timestamp("1966-01-01"), pd.Timestamp("2026-12-31")),
    "PRE": (pd.Timestamp("1966-01-01"), pd.Timestamp("2000-12-31")),
    "POST": (pd.Timestamp("2001-01-01"), pd.Timestamp("2026-12-31")),
}

rows = []
def run_test(family, window_label, period_label, outcome, col, ev_idx, period_mask):
    sub = df[period_mask]
    ev_mask = sub.index.isin(ev_idx)
    ev = sub.loc[ev_mask, col].dropna()
    base = sub.loc[~ev_mask, col].dropna()
    if len(ev) < 5 or len(base) < 5:
        return
    t, p = stats.ttest_ind(ev, base, equal_var=False)
    diff = ev.mean() - base.mean()
    verdict = "confirmed" if p < BONF else ("suggestive" if p < 0.05 else "null")
    up_share = float((ev > 0).mean()) if outcome == "return" else np.nan
    rows.append({
        "family": family, "window": window_label, "period": period_label,
        "outcome": outcome, "n_event": len(ev), "n_base": len(base),
        "event_mean": round(ev.mean(), 4), "base_mean": round(base.mean(), 4),
        "diff": round(diff, 4), "t_stat": round(t, 3), "p_raw": p,
        "bonferroni_threshold": BONF, "verdict": verdict,
        "up_share_event": round(up_share, 3) if up_share == up_share else "",
    })

OUTCOMES = [
    ("spx_return", "ret"), ("spx_absret", "absret"),
    ("dow_return", "dow_ret"), ("dow_absret", "dow_absret"),
    ("vix_level", "vix"),
]

for family, ev_dates in EVENTS.items():
    windows = [("day0", 0)] if family == "TOM" else [("day0", 0), ("pm3", 3)]
    for wlabel, hw in windows:
        ev_idx = window_indices(ev_dates, hw)
        for plabel, (lo, hi) in PERIODS.items():
            pmask = (df["date"] >= lo) & (df["date"] <= hi)
            for outcome, col in OUTCOMES:
                run_test(family, wlabel, plabel, outcome, col, ev_idx, pmask)

res = pd.DataFrame(rows)
res = res.sort_values(["family", "window", "period", "outcome"])
res.to_csv(BASE / "machine-calendar-results.csv", index=False)
print(f"Tests run: {len(res)} (frozen battery = 165)")
print(res["verdict"].value_counts().to_string())
conf = res[res["verdict"] == "confirmed"]
print(f"\nCONFIRMED ({len(conf)}):")
for _, r in conf.iterrows():
    print(f"  {r.family} {r.window} {r.period} {r.outcome}: diff={r['diff']} p={r.p_raw:.2e}")
sugg = res[res["verdict"] == "suggestive"]
print(f"\nSUGGESTIVE ({len(sugg)}):")
for _, r in sugg.iterrows():
    print(f"  {r.family} {r.window} {r.period} {r.outcome}: diff={r['diff']} p={r.p_raw:.3f}")
