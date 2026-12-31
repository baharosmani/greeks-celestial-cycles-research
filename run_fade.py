#!/usr/bin/env python3
"""JOB 1 — The fade shape of the worldwide lunar effect.

Same method as run_replication.py (Dichev & Janes 2003; Yuan, Zheng & Zhu 2006):
7- and 15-calendar-day windows centered on new/full moons, head-to-head Welch
t-test on mean daily % returns (new-window vs full-window), moon dates from the
project's events_lunar.csv.

New here: instead of the papers' single 2001-07-31 cut, the pooled worldwide
portfolio (equal-weighted by local calendar date, every index with data in the
bin) is measured in decade bins and in fine bins around the millennium, plus
the S&P 500 alone by decade. Per-cycle bps uses the replication convention:
per-day difference x (trading days per new-moon window per event) x 100.
"""
import os
import numpy as np
import pandas as pd
from scipy import stats

BASE = os.path.expanduser("~/workspace/greeks-cycles-research")
GLOB = os.path.join(BASE, "data", "global")
OUT = os.path.join(BASE, "global-replication")

META = {
    "^GSPC": ("United States", "S&P 500"),
    "^DJI": ("United States", "Dow Jones Industrial Average"),
    "^IXIC": ("United States", "Nasdaq Composite"),
    "^NYA": ("United States", "NYSE Composite"),
    "^RUT": ("United States", "Russell 2000"),
    "^GSPTSE": ("Canada", "S&P/TSX Composite"),
    "^MXX": ("Mexico", "IPC"),
    "^BVSP": ("Brazil", "Bovespa"),
    "^FTSE": ("United Kingdom", "FTSE 100"),
    "^GDAXI": ("Germany", "DAX"),
    "^FCHI": ("France", "CAC 40"),
    "^STOXX50E": ("Eurozone", "Euro Stoxx 50"),
    "^SSMI": ("Switzerland", "SMI"),
    "^IBEX": ("Spain", "IBEX 35"),
    "^AEX": ("Netherlands", "AEX"),
    "^BFX": ("Belgium", "BEL 20"),
    "^ATX": ("Austria", "ATX"),
    "^ISEQ": ("Ireland", "ISEQ Overall"),
    "^OMXSPI": ("Sweden", "OMXSPI"),
    "^OMXC25": ("Denmark", "OMXC25"),
    "^OMXH25": ("Finland", "OMXH25"),
    "^PSI20": ("Portugal", "PSI 20"),
    "^XU100": ("Turkey", "BIST 100"),
    "^TA125.TA": ("Israel", "TA-125"),
    "^J203.JO": ("South Africa", "FTSE/JSE All Share"),
    "^N225": ("Japan", "Nikkei 225"),
    "^HSI": ("Hong Kong", "Hang Seng"),
    "^SSEC": ("China", "SSE Composite"),
    "^KS11": ("South Korea", "KOSPI"),
    "^TWII": ("Taiwan", "TAIEX"),
    "^STI": ("Singapore", "STI"),
    "^BSESN": ("India", "BSE Sensex"),
    "^NSEI": ("India", "NIFTY 50"),
    "^JKSE": ("Indonesia", "Jakarta Composite"),
    "^KLSE": ("Malaysia", "KLCI"),
    "^AORD": ("Australia", "All Ordinaries"),
    "^AXJO": ("Australia", "S&P/ASX 200"),
}

# ---------- moon dates ----------
lunar = pd.read_csv(os.path.join(BASE, "events_lunar.csv"))
lunar["date"] = pd.to_datetime(lunar["datetime_utc"]).dt.date
new_dates = np.array(sorted(lunar.loc[lunar.phase == "new_moon", "date"]), dtype="datetime64[D]")
full_dates = np.array(sorted(lunar.loc[lunar.phase == "full_moon", "date"]), dtype="datetime64[D]")

def window_mask(day_dates, centers, half):
    d = day_dates.astype("datetime64[D]").astype(np.int64)
    c = centers.astype(np.int64)
    inside = np.zeros(len(d), dtype=bool)
    for ctr in c:
        inside |= (np.abs(d - ctr) <= half)
    return inside

def events_in_range(centers, lo, hi):
    return int(((centers >= np.datetime64(lo)) & (centers <= np.datetime64(hi))).sum())

# ---------- load series (identical to run_replication.py, incl. documented cleaning) ----------
def load_series(sym):
    if sym in ("^GSPC", "^DJI"):
        path = os.path.join(BASE, "data", "spx_daily.csv" if sym == "^GSPC" else "dow_daily.csv")
    else:
        path = os.path.join(GLOB, sym + ".csv")
    df = pd.read_csv(path, parse_dates=["date"])
    df = df.dropna(subset=["close"]).sort_values("date")
    df = df[df["close"] > 0]
    if sym == "^J203.JO":  # documented corrupt-print exclusion, same as replication
        df = df[~((df["date"] == "2025-07-23") & (df["close"] < 1000))]
    df["ret"] = df["close"].pct_change() * 100.0
    df = df.dropna(subset=["ret"])
    return df

series = {}
for sym in META:
    try:
        series[sym] = load_series(sym)
    except FileNotFoundError:
        print("missing file for", sym)

# ---------- bins ----------
DECADES = {
    "decade_1970-1979": ("1970-01-01", "1979-12-31"),
    "decade_1980-1989": ("1980-01-01", "1989-12-31"),
    "decade_1990-1999": ("1990-01-01", "1999-12-31"),
    "decade_2000-2009": ("2000-01-01", "2009-12-31"),
    "decade_2010-2019": ("2010-01-01", "2019-12-31"),
    "decade_2020-2026": ("2020-01-01", "2026-12-28"),
}
FINE = {
    "fine_1990-1994": ("1990-01-01", "1994-12-31"),
    "fine_1995-1999": ("1995-01-01", "1999-12-31"),
    "fine_2000-2001": ("2000-01-01", "2001-12-31"),
    "fine_2002-2004": ("2002-01-01", "2004-12-31"),
    "fine_2005-2009": ("2005-01-01", "2009-12-31"),
}
BINS = {**DECADES, **FINE}

def run_bins(name, df, bins, n_series_fn=None):
    rows = []
    dD = df["date"].to_numpy().astype("datetime64[D]")
    ret = df["ret"].to_numpy()
    masks = {}
    for wlabel, half in (("7d", 3), ("15d", 7)):
        masks[("new", wlabel)] = window_mask(dD, new_dates, half)
        masks[("full", wlabel)] = window_mask(dD, full_dates, half)
    for bname, (lo, hi) in bins.items():
        lo_t, hi_t = pd.Timestamp(lo), pd.Timestamp(hi)
        emask = ((df["date"] >= lo_t) & (df["date"] <= hi_t)).to_numpy()
        if emask.sum() < 50:
            continue
        nev = events_in_range(new_dates, lo, hi)
        fev = events_in_range(full_dates, lo, hi)
        for wlabel in ("7d", "15d"):
            nm = masks[("new", wlabel)] & emask
            fm = masks[("full", wlabel)] & emask
            a, b = ret[nm], ret[fm]
            if len(a) < 30 or len(b) < 30:
                continue
            t, p = stats.ttest_ind(a, b, equal_var=False)
            diff = a.mean() - b.mean()
            tpd_new = len(a) / max(nev, 1)
            rows.append({
                "series": name, "bin": bname, "bin_start": lo, "bin_end": hi,
                "window": wlabel,
                "n_series_contributing": n_series_fn(lo_t, hi_t) if n_series_fn else "",
                "n_new_days": len(a), "n_full_days": len(b),
                "n_new_events": nev, "n_full_events": fev,
                "mean_new_pct": round(a.mean(), 5), "mean_full_pct": round(b.mean(), 5),
                "diff_new_minus_full_pct": round(diff, 5),
                "t_stat": round(float(t), 3), "p_value": float(p),
                "per_cycle_diff_bps": round(diff * tpd_new * 100, 2),
            })
    return rows

# ---------- pooled worldwide portfolio (equal-weighted by date) ----------
allret = pd.concat([df.assign(sym=sym)[["date", "ret", "sym"]] for sym, df in series.items()])
pooled = allret.groupby("date")["ret"].mean().reset_index()

def count_series(lo_t, hi_t):
    return int(allret.loc[(allret["date"] >= lo_t) & (allret["date"] <= hi_t), "sym"].nunique())

rows = []
rows += run_bins("POOLED equal-weighted portfolio (all indices, by date)", pooled, BINS,
                 n_series_fn=count_series)
rows += run_bins("^GSPC S&P 500", series["^GSPC"], BINS)

res = pd.DataFrame(rows)
res.to_csv(os.path.join(OUT, "fade-results.csv"), index=False)
print(f"rows: {len(res)}")

for name in ("POOLED equal-weighted portfolio (all indices, by date)", "^GSPC S&P 500"):
    sub = res[res.series == name]
    for bname in list(DECADES) + list(FINE):
        for w in ("7d", "15d"):
            r = sub[(sub.bin == bname) & (sub.window == w)]
            if len(r):
                r = r.iloc[0]
                print(f"{name[:6]} {bname} {w}: new {r.mean_new_pct:+.4f}% vs full {r.mean_full_pct:+.4f}% "
                      f"| diff {r.diff_new_minus_full_pct:+.4f}%/d, per-cycle {r.per_cycle_diff_bps:+.1f} bps, "
                      f"t={r.t_stat}, p={r.p_value:.4g}, n={r.n_new_days}/{r.n_full_days}, series={r.n_series_contributing}")
