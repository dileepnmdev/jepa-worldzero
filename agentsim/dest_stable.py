"""Backlog item (run 35): a destination rule that only looks at the parts of the screen that stay the same.

Like dest_rule.py, but instead of "distance to the nearest remembered destination", each button gets a consensus picture of
where it leads: the 16x16 average-hash bits that have the same value in >= 90% of that button's warm-up destination screens
(the "stable bits"; bits that vary between normal visits, e.g. ads, pictures, random lists, are ignored). A click "did not
arrive" when the screen after it disagrees with more than T of that button's stable bits. T per site from warm-up only:
95th percentile of the same count measured leave-one-session-out (consensus rebuilt without that session). Buttons need >= 3
warm-up clicks and >= 8 stable bits. Alarm when >= 2 of the last 6 actions were clicks that did not arrive (as dest_rule.py).
All settings fixed before running. Scored alone, with the three rules, and against dest_rule.py, with bootstrap (paired).

Usage: PYTHONPATH=.:agentsim python agentsim/dest_stable.py reports/agent-dest-stable "name=npz:raw" ...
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
from dest_rule import build as build_plain, dests, mask as plain_mask
from effect_rule2 import DEFAULT, button_stats, mask as button_mask

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
AGREE, MIN_BITS, PCT, DK, DW = 0.9, 8, 95, 2, 6


def consensus(hs):
    hs = np.asarray(hs)
    frac = hs.mean(0)
    stable = (frac >= AGREE) | (frac <= 1 - AGREE)
    return frac >= 0.5, stable


def build(warm):
    per = defaultdict(list)
    for i, s, h in dests(warm):
        per[s].append((i, h))
    known, loo = {}, []
    for s, v in per.items():
        if len(v) < 3:
            continue
        val, st = consensus([h for _, h in v])
        if st.sum() < MIN_BITS:
            continue
        known[s] = (val, st)
        for i, h in v:
            others = [g for j, g in v if j != i]
            if len(others) >= 2:
                ov, os_ = consensus(others)
                loo.append(int(((h != ov) & os_).sum()))
    T = float(np.percentile(loo, PCT)) if loo else 0.0
    return known, T


def mask(ep, known, T):
    b = ahash(ep["frames"])
    miss = np.zeros(len(b), bool)
    for t, x in enumerate(ep["log"]):
        s = x.get("sel")
        if x.get("kind") == "click" and s in known and t < len(b):
            val, st = known[s]
            miss[t] = ((b[t] != val) & st).sum() > T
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
        info[name] = {"T_bits": T, "buttons": len(known), "mean_stable_bits": float(np.mean([s.sum() for _, s in known.values()])) if known else 0,
                      "plain_T_bits": pT}
        three = lambda e, st=st: button_mask(e, st, "all", R, K, W) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4)  # noqa: E731
        evs = {}
        for dn, f in (("stable-part rule alone", lambda e: mask(e, known, T)),
                      ("plain destination rule alone (run 31)", lambda e: plain_mask(e, pk, pT)),
                      ("three rules", three),
                      ("three rules + plain destination", lambda e, three=three: three(e) | plain_mask(e, pk, pT)),
                      ("three rules + stable-part rule", lambda e, three=three: three(e) | mask(e, known, T))):
            et, ec = [runs_to_events(f(e)) for e in trap], [runs_to_events(f(e)) for e in clean]
            rows[f"{name}: {dn}"] = evaluate(et, trap, ec, clean)
            evs[dn] = (et, ec)
        n_steps = len(clean[0]["actions"])
        ci = {}
        for a, b_ in (("plain destination rule alone (run 31)", "stable-part rule alone"),
                      ("three rules + plain destination", "three rules + stable-part rule")):
            ci[f"{b_} minus {a}"] = boot(per_session(evs[a][0], trap), [len(x) for x in evs[a][1]],
                                        per_session(evs[b_][0], trap), [len(x) for x in evs[b_][1]], n_steps)
        cis[name] = ci
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda x: f"{100 * x[0]:.0f} to {100 * x[1]:.0f}"  # noqa: E731
    fa = lambda x: f"{x[0]:.2f} to {x[1]:.2f}"  # noqa: E731
    txt = ["# Destination rule on the stable part of the screen", "", f"Per site: {info}", "", table(rows), "", "## 95% intervals", ""]
    for n, c in cis.items():
        txt += [f"* {n}, {k}: hard-case recall {pct(v['diff_hard'])} points; false alarms {fa(v['diff_fa'])} per 100 steps" for k, v in c.items()]
    (out / "dest_stable.md").write_text("\n".join(txt) + "\n")
    (out / "dest_stable.json").write_text(json.dumps({"rows": rows, "ci95": cis, "info": info}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
