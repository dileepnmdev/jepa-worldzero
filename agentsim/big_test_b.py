"""Backlog item: bigger test set on the unseen website B, with error bars.

Test data: `runs/agent_*_b2` (site B, recorded with a new seed): clean sessions 0-89 (false alarms) and
trap sessions 90-269 (30 per trap type). Warm-up for the per-button rule: the 30 normal sessions 0-29 of
the earlier site-B recording (`runs/agent_*_b`), exactly as in effect_rule2.py; no test data is used to
set anything. Settings are the ones fixed in effect_rule2.py (ratio 0.5, k 2, W 5; screen-hash h 2, N 3).

Error bars: 2,000 bootstrap resamples of whole sessions (trap and clean sessions resampled separately),
giving a 95% interval for each detector's hard-case recall and false-alarm rate, and for the difference
between the two detectors on the same resampled sessions (paired).

Usage: PYTHONPATH=.:agentsim python agentsim/big_test_b.py runs/agent_npz_b runs/agent_raw_b \
           runs/agent_npz_b2 runs/agent_raw_b2 reports/agent-big-test-b
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from baselines import hash_mask
from common import HARD, evaluate, load_range, runs_to_events, table
from effect_rule2 import DEFAULT, button_stats, mask as button_mask
from jepa_worldzero.eval.metrics import match

TOL = 1


def per_session(events, eps):
    """Per trap session: (is hard, number of labels, number detected); per clean session: false alarms."""
    out = []
    for ev_, ep in zip(events, eps):
        det, _ = match(ev_, ep["labels"], TOL)
        out.append((ep["trap"] in HARD, len(det), int(sum(det))))
    return out


def boot(trap_a, clean_a, trap_b, clean_b, clean_steps_per_session, n=2000, seed=0):
    rng = np.random.default_rng(seed)
    T, C = len(trap_a), len(clean_a)
    hard = np.array([h for h, _, _ in trap_a])
    det_a = np.array([d for _, _, d in trap_a]); det_b = np.array([d for _, _, d in trap_b])
    lab = np.array([n_ for _, n_, _ in trap_a])
    fa_a, fa_b = np.array(clean_a, float), np.array(clean_b, float)
    res = {"recall_hard_a": [], "recall_hard_b": [], "diff_hard": [], "fa_a": [], "fa_b": [], "diff_fa": []}
    for _ in range(n):
        ti, ci = rng.integers(0, T, T), rng.integers(0, C, C)
        m = hard[ti]
        ra, rb = det_a[ti][m].sum() / lab[ti][m].sum(), det_b[ti][m].sum() / lab[ti][m].sum()
        fa, fb = 100 * fa_a[ci].sum() / (C * clean_steps_per_session), 100 * fa_b[ci].sum() / (C * clean_steps_per_session)
        for k, v in (("recall_hard_a", ra), ("recall_hard_b", rb), ("diff_hard", rb - ra), ("fa_a", fa), ("fa_b", fb), ("diff_fa", fb - fa)):
            res[k].append(v)
    return {k: [float(np.quantile(v, 0.025)), float(np.quantile(v, 0.975))] for k, v in res.items()}


def main(warm_npz, warm_raw, b_npz, b_raw, out_dir):
    warm = load_range(warm_npz, warm_raw, range(0, 30))
    n = len(list(Path(b_npz).glob("ep_*.npz")))
    eps = load_range(b_npz, b_raw, range(n))
    clean = [e for e in eps if e["trap"] == "none"]
    trap = [e for e in eps if e["trap"] != "none"]
    st = button_stats(warm, "all")
    r, k, w = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
    dets = {
        "Screen-hash (h=2, N=3)": lambda e: hash_mask(e, 2, 3),
        "Per-button click effect (all)": lambda e: button_mask(e, st, "all", r, k, w),
        "Per-button (all) + screen-hash": lambda e: button_mask(e, st, "all", r, k, w) | hash_mask(e, 2, 3),
    }
    rows, ev_t, ev_c = {}, {}, {}
    for name, f in dets.items():
        ev_t[name] = [runs_to_events(f(e)) for e in trap]
        ev_c[name] = [runs_to_events(f(e)) for e in clean]
        rows[name] = evaluate(ev_t[name], trap, ev_c[name], clean, TOL)
    steps = len(clean[0]["actions"])
    a, b = "Screen-hash (h=2, N=3)", "Per-button (all) + screen-hash"
    ci = boot(per_session(ev_t[a], trap), [len(x) for x in ev_c[a]],
              per_session(ev_t[b], trap), [len(x) for x in ev_c[b]], steps)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda lo_hi: f"{100 * lo_hi[0]:.0f}% to {100 * lo_hi[1]:.0f}%"  # noqa: E731
    fa = lambda lo_hi: f"{lo_hi[0]:.2f} to {lo_hi[1]:.2f}"  # noqa: E731
    counts = {t: sum(e["trap"] == t for e in trap) for t in sorted({e["trap"] for e in trap})}
    txt = ["# Bigger test on unseen site B (with 95% bootstrap intervals)", "",
           f"Trap sessions per type: {counts}; clean sessions: {len(clean)} ({len(clean) * steps} steps). "
           f"Per-button warm-up: 30 normal sessions from the earlier site-B recording. Settings: {DEFAULT}.", "",
           table(rows), "",
           "## 95% intervals (2,000 bootstrap resamples of sessions)", "",
           f"* Hard-case recall, screen-hash: {pct(ci['recall_hard_a'])}",
           f"* Hard-case recall, per-button + screen-hash: {pct(ci['recall_hard_b'])}",
           f"* Difference (per-button + screen-hash minus screen-hash): {pct(ci['diff_hard'])} points",
           f"* False alarms per 100 steps, screen-hash: {fa(ci['fa_a'])}",
           f"* False alarms per 100 steps, per-button + screen-hash: {fa(ci['fa_b'])}",
           f"* Difference in false alarms: {fa(ci['diff_fa'])} per 100 steps"]
    (out / "big_test_b.md").write_text("\n".join(txt) + "\n")
    (out / "big_test_b.json").write_text(json.dumps({"main": rows, "ci95": ci, "counts": counts, "clean_sessions": len(clean)},
                                                    indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(*sys.argv[1:6])
