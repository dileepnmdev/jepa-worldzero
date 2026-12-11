"""Backlog item (run 36): a shift-tolerant destination rule.

Like dest_rule.py, but screens are compared after the best vertical shift, because busy pages push their content down by a
random amount. Screen = 32x32 grey copy of the 64x64 screenshot (2x2 average, 0-1). Distance between two screens = smallest
mean absolute grey difference over the overlapping rows, over vertical shifts of -8..+8 rows (up to 25% of the height).
A click "did not arrive" when its screen is farther than T from every remembered destination of that button. T per site from
the warm-up only: 95th percentile of the same distance, leave-one-session-out. Buttons need >= 3 warm-up clicks. Alarm when
>= 2 of the last 6 actions were clicks that did not arrive. All settings fixed before running.
Scored alone and with the three rules, against dest_rule.py (paired bootstrap).

Usage: PYTHONPATH=.:agentsim python agentsim/dest_shift.py reports/agent-dest-shift "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from baselines import hash_mask, repeat_mask
from big_test_b import boot, per_session
from common import evaluate, load_range, runs_to_events, table
from dest_rule import build as build_plain, mask as plain_mask
from effect_rule2 import DEFAULT, button_stats, mask as button_mask

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
SHIFT, PCT, DK, DW = 8, 95, 2, 6


def grey32(frames):
    g = np.asarray(frames, np.float32).mean(-1) / 255
    return g.reshape(len(g), 32, 2, 32, 2).mean((2, 4))


def dist(x, ds):
    """Smallest shifted distance from screen x [32,32] to each of ds [n,32,32] -> [n]."""
    best = np.full(len(ds), np.inf, np.float32)
    for s in range(-SHIFT, SHIFT + 1):
        a = x[s:] if s >= 0 else x[:s]
        b = ds[:, :32 - s] if s >= 0 else ds[:, -s:]
        best = np.minimum(best, np.abs(b - a).mean((1, 2)))
    return best


def build(warm):
    per = defaultdict(list)
    for i, e in enumerate(warm):
        g = grey32(e["frames"])
        for t, x in enumerate(e["log"]):
            if x.get("kind") == "click" and x.get("sel") and t < len(g):
                per[x["sel"]].append((i, g[t]))
    known = {s: np.array([g for _, g in v]) for s, v in per.items() if len(v) >= 3}
    loo = []
    for s in known:
        ids = np.array([i for i, _ in per[s]])
        for i, g in per[s]:
            others = known[s][ids != i]
            if len(others):
                loo.append(float(dist(g, others).min()))
    return known, float(np.percentile(loo, PCT)) if loo else 0.0


def mask(ep, known, T):
    g = grey32(ep["frames"])
    miss = np.zeros(len(g), bool)
    for t, x in enumerate(ep["log"]):
        s = x.get("sel")
        if x.get("kind") == "click" and s in known and t < len(g):
            miss[t] = dist(g[t], known[s]).min() > T
    return np.array([miss[max(0, t - DW + 1): t + 1].sum() >= DK for t in range(len(miss))])


def main(out_dir, *specs):
    rows, cis, info = {}, {}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        st = button_stats(warm, "all")
        known, T = build(warm)
        pk, pT = build_plain(warm)
        info[name] = {"T": round(T, 4), "buttons": len(known), "plain_T_bits": pT}
        sm = {id(e): mask(e, known, T) for e in trap + clean}
        pm = {id(e): plain_mask(e, pk, pT) for e in trap + clean}
        three = lambda e, st=st: button_mask(e, st, "all", R, K, W) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4)  # noqa: E731
        evs = {}
        for dn, f in (("shift-tolerant rule alone", lambda e: sm[id(e)]),
                      ("plain destination rule alone (run 31)", lambda e: pm[id(e)]),
                      ("three rules", three),
                      ("three rules + plain destination", lambda e, three=three: three(e) | pm[id(e)]),
                      ("three rules + shift-tolerant rule", lambda e, three=three: three(e) | sm[id(e)])):
            et, ec = [runs_to_events(f(e)) for e in trap], [runs_to_events(f(e)) for e in clean]
            rows[f"{name}: {dn}"] = evaluate(et, trap, ec, clean)
            evs[dn] = (et, ec)
        n_steps = len(clean[0]["actions"])
        cis[name] = {f"{b_} minus {a}": boot(per_session(evs[a][0], trap), [len(x) for x in evs[a][1]],
                                             per_session(evs[b_][0], trap), [len(x) for x in evs[b_][1]], n_steps)
                     for a, b_ in (("plain destination rule alone (run 31)", "shift-tolerant rule alone"),
                                   ("three rules + plain destination", "three rules + shift-tolerant rule"))}
        print(name, info[name], flush=True)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda x: f"{100 * x[0]:.0f} to {100 * x[1]:.0f}"  # noqa: E731
    fa = lambda x: f"{x[0]:.2f} to {x[1]:.2f}"  # noqa: E731
    txt = ["# Shift-tolerant destination rule", "", f"Per site: {info}", "", table(rows), "", "## 95% intervals", ""]
    for n, c in cis.items():
        txt += [f"* {n}, {k}: hard-case recall {pct(v['diff_hard'])} points; false alarms {fa(v['diff_fa'])} per 100 steps" for k, v in c.items()]
    (out / "dest_shift.md").write_text("\n".join(txt) + "\n")
    (out / "dest_shift.json").write_text(json.dumps({"rows": rows, "ci95": cis, "info": info}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
