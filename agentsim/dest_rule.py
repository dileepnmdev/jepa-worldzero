"""Backlog item: a "where should this button lead?" rule (a tiny learned transition model), aimed at bounce_back.

From the warm-up normal sessions of a site, remember for each button the screens its clicks led to (16x16 average hashes of
the 64x64 screenshot after the click). At test time a click "did not arrive" when the screen after it is farther than T bits
from every remembered destination of that button. T is set per site from the warm-up alone: the 95th percentile of the same
distance measured leave-one-session-out on the warm-up clicks (so ~5% of normal clicks would count as "did not arrive").
Alarm when >= 2 of the last 6 actions were clicks that did not arrive. All settings fixed before running; buttons with fewer
than 3 warm-up clicks are ignored.
Scored alone, inside the three-rule detector (OR), against the three-rule detector with bootstrap (paired).

Usage: PYTHONPATH=.:agentsim python agentsim/dest_rule.py reports/agent-dest-rule "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from baselines import ahash, hash_mask, repeat_mask
from big_test_b import boot, per_session
from common import evaluate, load_range, runs_to_events, table
from effect_rule2 import DEFAULT, button_stats, mask as button_mask

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
PCT, DK, DW = 95, 2, 6


def dests(eps):
    out = []
    for i, e in enumerate(eps):
        b = ahash(e["frames"])
        for t, x in enumerate(e["log"]):
            if x.get("kind") == "click" and x.get("sel") and t < len(b):
                out.append((i, x["sel"], b[t]))
    return out


def build(warm):
    d = dests(warm)
    per = defaultdict(list)
    for i, s, h in d:
        per[s].append((i, h))
    known = {s: np.array([h for _, h in v]) for s, v in per.items() if len(v) >= 3}
    loo = []
    for i, s, h in d:
        others = [g for j, g in per[s] if j != i]
        if s in known and others:
            loo.append(int((np.array(others) != h).sum(1).min()))
    T = float(np.percentile(loo, PCT)) if loo else 0.0
    return known, T


def mask(ep, known, T):
    b = ahash(ep["frames"])
    miss = np.zeros(len(b), bool)
    for t, x in enumerate(ep["log"]):
        s = x.get("sel")
        if x.get("kind") == "click" and s in known and t < len(b):
            miss[t] = (known[s] != b[t]).sum(1).min() > T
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
        info[name] = {"T_bits": T, "buttons": len(known)}
        three = lambda e, st=st: button_mask(e, st, "all", R, K, W) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4)  # noqa: E731
        evs = {}
        for dn, f in (("destination rule alone", lambda e: mask(e, known, T)), ("three rules", three),
                      ("three rules + destination rule", lambda e, three=three: three(e) | mask(e, known, T))):
            et, ec = [runs_to_events(f(e)) for e in trap], [runs_to_events(f(e)) for e in clean]
            rows[f"{name}: {dn}"] = evaluate(et, trap, ec, clean)
            evs[dn] = (et, ec)
        a, b_ = "three rules", "three rules + destination rule"
        cis[name] = boot(per_session(evs[a][0], trap), [len(x) for x in evs[a][1]],
                         per_session(evs[b_][0], trap), [len(x) for x in evs[b_][1]], len(clean[0]["actions"]))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda x: f"{100 * x[0]:.0f} to {100 * x[1]:.0f}"  # noqa: E731
    fa = lambda x: f"{x[0]:.2f} to {x[1]:.2f}"  # noqa: E731
    txt = ["# 'Where should this button lead?' rule", "", f"Per-site threshold and buttons: {info}", "", table(rows), "",
           "## 95% intervals: three rules + destination minus three rules", ""]
    txt += [f"* {n}: hard-case recall {pct(c['diff_hard'])} points; false alarms {fa(c['diff_fa'])} per 100 steps" for n, c in cis.items()]
    (out / "dest_rule.md").write_text("\n".join(txt) + "\n")
    (out / "dest_rule.json").write_text(json.dumps({"rows": rows, "ci95": cis, "info": info}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
