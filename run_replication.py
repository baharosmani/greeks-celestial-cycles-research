#!/usr/bin/env python3
"""Faithful replication of Dichev & Janes (2003) and Yuan, Zheng & Zhu (2006).

Method (theirs, exactly):
- Windows of 7 calendar days (phase date +/-3) and 15 calendar days (phase date +/-7)
  centered on new-moon and full-moon dates.
- Head-to-head: mean daily % return in new-moon windows vs. full-moon windows (Welch t-test).
- Same head-to-head on |daily % return| for volatility (papers found none).
- Moon dates: this project's events_lunar.csv (Skyfield). The papers used US Naval
  Observatory dates; same astronomy, dates agree to the day.
- Eras: paper era = data through 2001-07-31 (Yuan et al.'s sample end);
  fresh era = 2001-08-01..2026-12-28; full = everything.
- Annualized difference = per-day difference x 252 (papers used ~250 trading days/yr;
  convention stated, per-cycle bps is the primary comparison to their headline numbers).
- Per-lunar-cycle bps = per-day difference x (average trading days per window per event),
  matching how Yuan et al. report 40.26 bps (15-day EW) / 27.48 bps (7-day EW).
"""
import os
import numpy as np
import pandas as pd
from scipy import stats

BASE = os.path.expanduser("~/workspace/greeks-cycles-research")
GLOB = os.path.join(BASE, "data", "global")
OUT = os.path.join(BASE, "global-replication")
os.makedirs(OUT, exist_ok=True)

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
    "^OMXS30": ("Sweden", "OMXS30 (unused: no history returned)"),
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
    """Boolean mask: trading day (as datetime64[D]) within +/-half calendar days of any center."""
    d = day_dates.astype("datetime64[D]").astype(np.int64)
    c = centers.astype(np.int64)
    inside = np.zeros(len(d), dtype=bool)
    for ctr in c:
        inside |= (np.abs(d - ctr) <= half)
    return inside

def events_in_range(centers, lo, hi):
    c = centers
    return int(((c >= np.datetime64(lo)) & (c <= np.datetime64(hi))).sum())

# ---------- load series ----------
def load_series(sym):
    if sym in ("^GSPC", "^DJI"):
        path = os.path.join(BASE, "data", "spx_daily.csv" if sym == "^GSPC" else "dow_daily.csv")
    else:
        path = os.path.join(GLOB, sym + ".csv")
    df = pd.read_csv(path, parse_dates=["date"])
    df = df.dropna(subset=["close"]).sort_values("date")
    df = df[df["close"] > 0]
    # Documented data cleaning (NOT splicing): ^J203.JO has one corrupt Yahoo print,
    # 2025-07-23 close = 179.8 vs 99,324.53 (07-22) and 99,971.12 (07-24) — a scale
    # error creating fake -99.8% / +55,501% returns. That single row is excluded.
    if sym == "^J203.JO":
        df = df[~((df["date"] == "2025-07-23") & (df["close"] < 1000))]
    df["ret"] = df["close"].pct_change() * 100.0
    df = df.dropna(subset=["ret"])
    return df

series = {}
for sym in META:
    if sym == "^OMXS30":
        continue
    try:
        series[sym] = load_series(sym)
    except FileNotFoundError:
        print("missing file for", sym)

PAPER_END = pd.Timestamp("2001-07-31")
FRESH_START = pd.Timestamp("2001-08-01")
FULL_END = pd.Timestamp("2026-12-28")

ERAS = {
    "paper_era_to_2001-07-31": (pd.Timestamp("1900-01-01"), PAPER_END),
    "fresh_era_2001-08-01_to_2026-12-28": (FRESH_START, FULL_END),
    "full_history": (pd.Timestamp("1900-01-01"), FULL_END),
}

def run_tests(name, country, df, rows):
    d = df["date"].to_numpy()
    dD = d.astype("datetime64[D]")
    ret = df["ret"].to_numpy()
    aret = np.abs(ret)
    masks = {}
    for label, centers, half in (("7d", new_dates, 3), ("7d", full_dates, 3),
                                 ("15d", new_dates, 7), ("15d", full_dates, 7)):
        key = ("new" if centers is new_dates else "full", label)
        masks[key] = window_mask(dD, centers, half)
    for era, (lo, hi) in ERAS.items():
        emask = (df["date"] >= lo) & (df["date"] <= hi)
        if emask.sum() < 200:
            continue
        for wlabel, half in (("7d", 3), ("15d", 7)):
            nm = masks[("new", wlabel)] & emask.to_numpy()
            fm = masks[("full", wlabel)] & emask.to_numpy()
            nev = events_in_range(new_dates, lo.date().isoformat(), hi.date().isoformat())
            fev = events_in_range(full_dates, lo.date().isoformat(), hi.date().isoformat())
            for outcome, vals in (("return", ret), ("abs_return_volatility", aret)):
                a, b = vals[nm], vals[fm]
                if len(a) < 30 or len(b) < 30:
                    continue
                t, p = stats.ttest_ind(a, b, equal_var=False)
                diff = a.mean() - b.mean()
                tpd_new = len(a) / max(nev, 1)
                rows.append({
                    "series": name, "country": country, "era": era, "window": wlabel,
                    "outcome": outcome, "n_new_days": len(a), "n_full_days": len(b),
                    "n_new_events": nev, "n_full_events": fev,
                    "mean_new_pct": round(a.mean(), 5), "mean_full_pct": round(b.mean(), 5),
                    "diff_new_minus_full_pct": round(diff, 5),
                    "t_stat": round(float(t), 3), "p_value": float(p),
                    "annualized_diff_pct_x252": round(diff * 252, 3),
                    "per_cycle_diff_bps": round(diff * tpd_new * 100, 2),
                })

rows = []
for sym, df in series.items():
    country, label = META[sym]
    run_tests(f"{sym} {label}", country, df, rows)

# ---------- equal-weighted pooled portfolio (by local calendar date) ----------
allret = pd.concat([df.assign(sym=sym)[["date", "ret", "sym"]] for sym, df in series.items()])
pooled = allret.groupby("date")["ret"].mean().reset_index()
pooled["close"] = np.nan  # not needed; run_tests uses ret only
run_tests("POOLED equal-weighted portfolio (all indices, by date)", "POOLED", pooled, rows)

res = pd.DataFrame(rows)
res.to_csv(os.path.join(OUT, "replication-results.csv"), index=False)
print(f"rows: {len(res)}")

# ---------- digest ----------
p = res[(res.series.str.startswith("POOLED")) & (res.outcome == "return")]
for _, r in p.iterrows():
    print(f"POOLED {r.era} {r.window}: new {r.mean_new_pct:+.4f}% vs full {r.mean_full_pct:+.4f}% "
          f"| diff {r.diff_new_minus_full_pct:+.4f}%/day, t={r.t_stat}, p={r.p_value:.4g}, "
          f"ann {r.annualized_diff_pct_x252:+.2f}%, per-cycle {r.per_cycle_diff_bps:+.1f} bps, "
          f"n={r.n_new_days}/{r.n_full_days}")
pv = res[(res.series.str.startswith("POOLED")) & (res.outcome == "abs_return_volatility")]
for _, r in pv.iterrows():
    print(f"POOLED-VOL {r.era} {r.window}: |ret| new {r.mean_new_pct:.4f} vs full {r.mean_full_pct:.4f} "
          f"| diff {r.diff_new_minus_full_pct:+.4f}, t={r.t_stat}, p={r.p_value:.4g}")

for era in ERAS:
    sub = res[(res.era == era) & (res.outcome == "return") & (res.window == "15d")
              & (~res.series.str.startswith("POOLED"))]
    sig_pos = sub[(sub.p_value < 0.05) & (sub.diff_new_minus_full_pct > 0)]
    sig_neg = sub[(sub.p_value < 0.05) & (sub.diff_new_minus_full_pct < 0)]
    print(f"{era} 15d return: {len(sub)} series tested, {len(sig_pos)} significant in papers' direction, "
          f"{len(sig_neg)} significant opposite")
    if len(sig_pos):
        print("   papers'-direction:", ", ".join(f"{s.series.split()[0]} (p={s.p_value:.3g}, {s.diff_new_minus_full_pct:+.3f}%/d)"
                                                for s in sig_pos.itertuples()))
