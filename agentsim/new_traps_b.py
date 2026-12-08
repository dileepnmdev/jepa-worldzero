"""Backlog item: held-out trap types on the unseen website B.

Three traps added after all detectors and settings were fixed: `wrong_page` (the main button opens an
unrelated page), `form_clears` (the main button silently empties the form) and `progress_forever` (a
moving progress bar that never completes). Nothing is re-tuned: screen-hash (h 2, N 3) and the per-button
rule (effect_rule2.py settings; warm-up = normal sessions 0-29 of `runs/agent_*_b`) are run as they are.

Trap sessions: `runs/agent_*_b3` (30 per new trap). False alarms: the 90 normal sessions of
`runs/agent_*_b2` (same as big_test_b.py). 95% intervals from 2,000 bootstrap resamples of sessions.

Usage: PYTHONPATH=.:agentsim python agentsim/new_traps_b.py runs/agent_npz_b runs/agent_raw_b \
           runs/agent_npz_b2 runs/agent_raw_b2 runs/agent_npz_b3 runs/agent_raw_b3 reports/agent-new-traps-b
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

import common
from baselines import hash_mask
from common import load_range, runs_to_events
from effect_rule2 import DEFAULT, button_stats, mask as button_mask
from jepa_worldzero.eval.metrics import match

NEW = ["wrong_page", "form_clears", "progress_forever"]
TOL = 1


def load_all(npz, raw):
    return load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))


def main(warm_npz, warm_raw, clean_npz, clean_raw, trap_npz, trap_raw, out_dir):
    warm = load_range(warm_npz, warm_raw, range(0, 30))
    clean = [e for e in load_all(clean_npz, clean_raw) if e["trap"] == "none"]
    trap = [e for e in load_all(trap_npz, trap_raw) if e["trap"] in NEW]
    st = button_stats(warm, "all")
    r, k, w = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
    dets = {
        "Screen-hash (h=2, N=3)": lambda e: hash_mask(e, 2, 3),
        "Per-button click effect (all)": lambda e: button_mask(e, st, "all", r, k, w),
        "Per-button (all) + screen-hash": lambda e: button_mask(e, st, "all", r, k, w) | hash_mask(e, 2, 3),
    }
    # The shared table/evaluate code lists trap columns from common.TRAPS / common.HARD: point them at the new traps.
    common.TRAPS, common.HARD = NEW, NEW
    rows, det_hits, fa_counts = {}, {}, {}
    for name, f in dets.items():
        et = [runs_to_events(f(e)) for e in trap]
        ec = [runs_to_events(f(e)) for e in clean]
        rows[name] = common.evaluate(et, trap, ec, clean, TOL)
        det_hits[name] = np.array([sum(match(ev_, e["labels"], TOL)[0]) for ev_, e in zip(et, trap)], float)
        fa_counts[name] = np.array([len(x) for x in ec], float)
    labels = np.array([len(e["labels"]) for e in trap], float)
    steps = len(clean[0]["actions"])
    rng = np.random.default_rng(0)
    a, b = "Screen-hash (h=2, N=3)", "Per-button (all) + screen-hash"
    bs = {"recall_a": [], "recall_b": [], "diff": [], "fa_a": [], "fa_b": []}
    for _ in range(2000):
        ti, ci = rng.integers(0, len(trap), len(trap)), rng.integers(0, len(clean), len(clean))
        ra, rb = det_hits[a][ti].sum() / labels[ti].sum(), det_hits[b][ti].sum() / labels[ti].sum()
        bs["recall_a"].append(ra); bs["recall_b"].append(rb); bs["diff"].append(rb - ra)
        bs["fa_a"].append(100 * fa_counts[a][ci].sum() / (len(clean) * steps))
        bs["fa_b"].append(100 * fa_counts[b][ci].sum() / (len(clean) * steps))
    ci = {k_: [float(np.quantile(v, 0.025)), float(np.quantile(v, 0.975))] for k_, v in bs.items()}
    counts = {t: sum(e["trap"] == t for e in trap) for t in NEW}
    pct = lambda x: f"{100 * x[0]:.0f}% to {100 * x[1]:.0f}%"  # noqa: E731
    txt = ["# Held-out trap types on unseen site B (nothing re-tuned)", "",
           f"Trap sessions: {counts}; normal sessions for false alarms: {len(clean)}. In this table 'Hard 3' = the three new traps.", "",
           common.table(rows), "", "## 95% intervals (2,000 bootstrap resamples of sessions)", "",
           f"* Recall on new traps, screen-hash: {pct(ci['recall_a'])}",
           f"* Recall on new traps, per-button + screen-hash: {pct(ci['recall_b'])}",
           f"* Difference: {pct(ci['diff'])} points",
           f"* False alarms per 100 steps: screen-hash {ci['fa_a'][0]:.2f} to {ci['fa_a'][1]:.2f}, "
           f"per-button + screen-hash {ci['fa_b'][0]:.2f} to {ci['fa_b'][1]:.2f}"]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "new_traps_b.md").write_text("\n".join(txt) + "\n")
    (out / "new_traps_b.json").write_text(json.dumps({"main": rows, "ci95": ci, "counts": counts}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(*sys.argv[1:8])
