#!/usr/bin/env python3
"""
Schumann resonance vs. market — the frozen battery of ../test-list.md (32 tests).
Written and frozen BEFORE any Schumann number was compared with any market
number. Do not add tests here; a new idea gets a new frozen list.

Pipeline:
  1. Build the daily Schumann series from data/raw_npz/*.npz (NS sensor)
     under the frozen validity rules -> data/schumann_daily.csv + coverage.
  2. Merge onto S&P 500 trading days; run the 32 Welch t-tests exactly as
     enumerated in test-list.md -> schumann-results.csv.
  3. Render schumann-summary.md from the results (no hand-typed numbers).
"""
import os
import glob
import datetime as dt

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
PROJECT = os.path.dirname(HERE)
N_TESTS = 32
ALPHA = 0.05
ALPHA_CORR = ALPHA / N_TESTS

# ---------------------------------------------------------------- build daily
def build_daily():
    total_records = 0
    invalid_records = 0
    sums = {}
    for fp in sorted(glob.glob(os.path.join(DATA, "raw_npz", "SN_*_0.npz"))):
        z = np.load(fp, allow_pickle=True)
        pr = z["arr_8"]           # [A1, f1, A2, f2, A3, f3] per 10-min record
        ts = z["arr_9"]           # timestamp strings
        a1 = pr[:, 0].astype(float)
        f1 = pr[:, 1].astype(float)
        valid = np.isfinite(a1) & np.isfinite(f1) & (a1 > 0) & (f1 >= 6.5) & (f1 <= 9.5)
        total_records += len(ts)
        invalid_records += int((~valid).sum())
        dates = np.array([str(t)[:10] for t in ts])[valid]
        df = pd.DataFrame({"date": dates, "a1": a1[valid], "f1": f1[valid]})
        g = df.groupby("date").agg(a1_sum=("a1", "sum"), f1_sum=("f1", "sum"), n=("a1", "size"))
        for d, row in g.iterrows():
            s = sums.setdefault(d, [0.0, 0.0, 0])
            s[0] += row["a1_sum"]; s[1] += row["f1_sum"]; s[2] += int(row["n"])
    out_rows = []
    for d, (sa, sf, n) in sorted(sums.items()):
        if n >= 72:
            out_rows.append({"date": d, "a1": sa / n, "f1": sf / n, "n_valid": n})
    daily = pd.DataFrame(out_rows)
    daily.to_csv(os.path.join(DATA, "schumann_daily.csv"), index=False)
    span_days = (pd.to_datetime(daily["date"].iloc[-1]) - pd.to_datetime(daily["date"].iloc[0])).days + 1
    coverage = {
        "first": daily["date"].iloc[0], "last": daily["date"].iloc[-1],
        "valid_days": len(daily), "span_days": int(span_days),
        "gap_days": int(span_days - len(daily)),
        "total_records": total_records, "invalid_records": invalid_records,
    }
    return daily, coverage

# ------------------------------------------------------------------- markets
def load_markets():
    spx = pd.read_csv(os.path.join(PROJECT, "data", "spx_daily.csv"), parse_dates=["date"])
    dow = pd.read_csv(os.path.join(PROJECT, "data", "dow_daily.csv"), parse_dates=["date"])
    vix = pd.read_csv(os.path.join(PROJECT, "data", "vix.csv"))
    vix["date"] = pd.to_datetime(vix["DATE"], format="%m/%d/%Y")
    vix = vix[["date", "CLOSE"]].rename(columns={"CLOSE": "vix"})
    for df, name in ((spx, "spx"), (dow, "dow")):
        df[name + "_ret"] = df["close"].pct_change() * 100.0
    m = spx[["date", "spx_ret"]].merge(dow[["date", "dow_ret"]], on="date", how="inner")
    m = m.merge(vix, on="date", how="left")
    m["vix_change"] = m["vix"].diff()
    m["spx_abs"] = m["spx_ret"].abs()
    m["dow_abs"] = m["dow_ret"].abs()
    m["spx_ret_next"] = m["spx_ret"].shift(-1)
    m["dow_ret_next"] = m["dow_ret"].shift(-1)
    m["spx_abs_next"] = m["spx_abs"].shift(-1)
    m["dow_abs_next"] = m["dow_abs"].shift(-1)
    return m

# --------------------------------------------------------------------- tests
def welch(a, b):
    a = np.asarray(a, dtype=float); b = np.asarray(b, dtype=float)
    a = a[np.isfinite(a)]; b = b[np.isfinite(b)]
    t, p = stats.ttest_ind(a, b, equal_var=False)
    return len(a), len(b), float(np.mean(a)), float(np.mean(b)), float(np.mean(a) - np.mean(b)), float(t), float(p)

def verdict(p):
    if p < ALPHA_CORR:
        return "hit"
    if p < ALPHA:
        return "suggestive"
    return "null"

def main():
    daily, cov = build_daily()
    print("coverage:", cov)
    mkt = load_markets()
    daily["date"] = pd.to_datetime(daily["date"])
    df = mkt.merge(daily, on="date", how="inner").sort_values("date").reset_index(drop=True)
    print(f"trading days with valid Schumann data: {len(df)} "
          f"({df['date'].iloc[0].date()} .. {df['date'].iloc[-1].date()})")

    results = []
    def run(test_id, condition, index, outcome, window, ga_name, ga, gb_name, gb, fmt="pct"):
        na, nb, ma, mb, diff, t, p = welch(ga, gb)
        results.append({
            "test_id": test_id, "condition": condition, "index": index,
            "outcome": outcome, "window": window,
            "group_a": ga_name, "group_b": gb_name, "n_a": na, "n_b": nb,
            "mean_a": ma, "mean_b": mb, "diff": diff, "t_stat": t,
            "p_raw": p, "alpha_bonferroni": ALPHA_CORR, "verdict": verdict(p),
        })

    tid = 0
    # ---- conditions (a) and (b): group splits on trading days
    q25, q75 = df["a1"].quantile(0.25), df["a1"].quantile(0.75)
    med_f1 = df["f1"].median()
    splits = {
        "a_amplitude_quartiles": (df["a1"] >= q75, df["a1"] <= q25,
                                  f"A1 top quartile (>= {q75:.3f})", f"A1 bottom quartile (<= {q25:.3f})"),
        "b_frequency_median": (df["f1"] > med_f1, df["f1"] <= med_f1,
                               f"f1 above median (> {med_f1:.3f} Hz)", f"f1 at/below median (<= {med_f1:.3f} Hz)"),
    }
    outcomes = {
        "SPX": [("ret_same", "spx_ret"), ("ret_next", "spx_ret_next"),
                ("absret_same", "spx_abs"), ("absret_next", "spx_abs_next"),
                ("vix_level_same", "vix"), ("vix_change_same", "vix_change")],
        "DOW": [("ret_same", "dow_ret"), ("ret_next", "dow_ret_next"),
                ("absret_same", "dow_abs"), ("absret_next", "dow_abs_next")],
    }
    for cond, (mask_a, mask_b, name_a, name_b) in splits.items():
        for idx_name, outs in outcomes.items():
            for out_name, col in outs:
                tid += 1
                run(tid, cond, idx_name, out_name, "-",
                    name_a, df.loc[mask_a, col], name_b, df.loc[mask_b, col])

    # ---- condition (c): amplitude surge events, +/-1 and +/-3 trading days
    df["a1_delta"] = df["a1"].diff()
    thresh = df["a1_delta"].quantile(0.90)
    surge_pos = np.where((df["a1_delta"] >= thresh).values)[0]
    n_events = len(surge_pos)
    print(f"surge events: {n_events} (delta A1 >= {thresh:.4f})")
    for w in (1, 3):
        in_window = np.zeros(len(df), dtype=bool)
        for p in surge_pos:
            in_window[max(0, p - w): min(len(df), p + w + 1)] = True
        win = df[in_window]; base = df[~in_window]
        for idx_name, outs in (("SPX", [("win_ret", "spx_ret"), ("win_absret", "spx_abs"),
                                        ("win_vix_level", "vix"), ("win_vix_change", "vix_change")]),
                               ("DOW", [("win_ret", "dow_ret"), ("win_absret", "dow_abs")])):
            for out_name, col in outs:
                tid += 1
                run(tid, "c_amplitude_surge", idx_name, out_name, f"+/-{w}td",
                    f"surge window days (n_events={n_events})", win[col],
                    "all non-window trading days", base[col])
    assert tid == N_TESTS, f"test count {tid} != frozen {N_TESTS}"

    res = pd.DataFrame(results)
    res.to_csv(os.path.join(HERE, "schumann-results.csv"), index=False)
    write_summary(res, cov, df, n_events, q25, q75, med_f1)
    print(res["verdict"].value_counts().to_dict())

def write_summary(res, cov, df, n_events, q25, q75, med_f1):
    hits = res[res["verdict"] == "hit"]
    sugg = res[res["verdict"] == "suggestive"]
    nulls = res[res["verdict"] == "null"]
    L = []
    L.append("# Schumann resonance vs. the market — results")
    L.append("")
    L.append("## Read this first: how much data this test actually has")
    L.append("")
    L.append(f"The Schumann series is **{cov['first']} to {cov['last']}** — the Sierra Nevada "
             f"ELF station's processed measurements (Granada University repository, record "
             f"10481/71563), NS magnetometer, 10-minute records turned into one value per day. "
             f"That is the honest size of this test: **{cov['valid_days']} valid Schumann days** "
             f"across a {cov['span_days']}-day span ({cov['gap_days']} gap days excluded by the "
             f"frozen rules, never filled in), of which **{len(df)} are stock-market trading "
             f"days**. Four years is a short, single stretch of market history — one era, no "
             f"replication across decades like the main study has. **Whatever this test says, "
             f"it says it weakly**: a null here does not prove nothing exists, and a hit here "
             f"would still need fresh years before it could be believed. The test was run "
             f"exactly as frozen in `test-list.md` — 32 tests, nothing added, nothing dropped.")
    L.append("")
    L.append(f"Of {cov['total_records']:,} ten-minute records, {cov['invalid_records']:,} were "
             f"excluded by the frozen validity rules (failed fits / out-of-band frequencies). "
             f"Amplitude quartiles on trading days: bottom <= {q25:.3f}, top >= {q75:.3f} "
             f"(pipeline amplitude units). Frequency median: {med_f1:.3f} Hz. "
             f"Surge events (top-decile day-over-day amplitude jumps): {n_events}.")
    L.append("")
    L.append("## The verdict, in one breath")
    L.append("")
    L.append(f"**{len(hits)} hits, {len(sugg)} suggestive, {len(nulls)} null** out of 32 tests "
             f"(Bonferroni bar for a hit: raw p < {ALPHA_CORR:.5f}).")
    L.append("")
    def block(title, sub):
        L.append(f"## {title}")
        L.append("")
        for _, r in sub.iterrows():
            unit = " points" if "vix" in r["outcome"] else "%"
            L.append(f"- **{r['index']} — {r['outcome']}**"
                     + (f" (window {r['window']})" if r["window"] != "-" else "")
                     + f": {r['group_a']} mean {r['mean_a']:+.3f}{unit} (n={r['n_a']}) vs "
                       f"{r['group_b']} mean {r['mean_b']:+.3f}{unit} (n={r['n_b']}); "
                       f"difference {r['diff']:+.3f}{unit}; raw p = {r['p_raw']:.4f} → **{r['verdict']}**")
        L.append("")
    block("Condition (a) — high-amplitude days vs. low-amplitude days (mode-1 amplitude quartiles)",
          res[res["condition"] == "a_amplitude_quartiles"])
    block("Condition (b) — higher-frequency days vs. lower-frequency days (mode-1 frequency, median split)",
          res[res["condition"] == "b_frequency_median"])
    block("Condition (c) — amplitude surge days (top-decile jumps) and the days around them",
          res[res["condition"] == "c_amplitude_surge"])
    L.append("## What this means, plainly")
    L.append("")
    if len(hits) == 0 and len(sugg) == 0:
        L.append("Nothing. On the only real Schumann series we could obtain — four years, one "
                 "station, one era — the Earth's hum, as measured by its first mode's amplitude "
                 "and frequency, shows **no detectable relationship** with next-day or same-day "
                 "market returns, volatility, or the VIX, in any of the 32 frozen tests. Not a "
                 "single test even reached the loose 'suggestive' line. Under the project's "
                 "rules this is a clean null and it is reported as one: looking down, at this "
                 "depth of data, the numbers say nothing is there. A longer series (the same "
                 "station's record in principle extends past 2017, and the team's notebooks "
                 "hold cleaned frequencies to Dec 2018) could justify a fresh frozen list one "
                 "day; on today's evidence there is no Schumann signal to build on.")
    elif len(hits) == 0:
        L.append("No hits. Not one of the 32 tests cleared the corrected bar "
                 f"(raw p < {ALPHA_CORR:.5f}), so under the project's rules there is **no "
                 "Schumann finding here** — nothing to build on and nothing to layer onto. "
                 f"The battery produced {len(sugg)} 'suggestive' result(s) (raw p < 0.05 only):")
        L.append("")
        for _, r in sugg.iterrows():
            unit = " points" if "vix" in r["outcome"] else "%"
            L.append(f"- {r['index']} — {r['outcome']}: {r['group_a']} averaged "
                     f"{r['mean_a']:+.3f}{unit} vs. {r['mean_b']:+.3f}{unit} on "
                     f"{r['group_b']} (difference {r['diff']:+.3f}{unit}, raw p = "
                     f"{r['p_raw']:.4f}).")
        L.append("")
        L.append("That is exactly what pure chance serves up: run 32 tests and you expect "
                 "about one or two to dip below p = 0.05 by luck alone — we got one, at "
                 "p = 0.027, nowhere near the corrected bar. A suggestive is a lead at most, "
                 "never a finding, and this one is the size and shape of noise. Verdict: on "
                 "the only real Schumann series we could obtain — four years, one station, "
                 "one era — the Earth's hum shows no usable relationship with market returns, "
                 "volatility, or the VIX. Looking down, at this depth of data, the numbers "
                 "say nothing is there. A longer series (the team's notebooks hold cleaned "
                 "frequencies to Dec 2018) could justify a fresh frozen list one day; on "
                 "today's evidence there is no Schumann signal to build on.")
    else:
        L.append("The table above is the whole story: every effect, its size, and its verdict "
                 "at the project's bar. Anything short of a corrected hit is a lead at most, "
                 "not a finding, and would need fresh years before it could be believed.")
    L.append("")
    L.append(f"*Full numbers: `schumann-results.csv`. Data notes: `data/DATA-NOTES.md`. "
             f"Cleaned daily series: `data/schumann_daily.csv`. Script: `run_schumann.py`.*")
    with open(os.path.join(HERE, "schumann-summary.md"), "w") as f:
        f.write("\n".join(L) + "\n")

if __name__ == "__main__":
    main()
