"""Backlog item (run 39): cut the destination rule's extra false alarms.

Variants of dest_rule.py, all written before running and all reported (an ablation; nothing is picked on test data):
  V0  plain rule (run 31): T = 95th percentile, >= 2 misses in the last 6 actions.
  V1  stricter threshold: T = 99th percentile (warm-up, leave-one-session-out).
  V2  repeated miss: >= 2 misses on the SAME button in the last 6 actions.
  V3  "landed somewhere known": a miss counts only if the screen after the click is within T of some remembered destination
      of ANY button, or of the screen before the click (i.e. a known page, just not the expected one: bounce-back or nothing
      happened). Landing on a never-seen screen is not counted (could be a normal new page).
  V4  V2 and V3 together.
Each scored alone and OR'd with the three rules (as in dest_rule.py), on all 8 reader recordings.

Usage: PYTHONPATH=.:agentsim python agentsim/dest_fa.py reports/agent-dest-fa "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from baselines import ahash, hash_mask, repeat_mask
from common import evaluate, load_range, runs_to_events, table
from dest_rule import dests
from effect_rule2 import DEFAULT, button_stats, mask as button_mask

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
DK, DW = 2, 6
VARIANTS = {"V0 plain": (95, False, False), "V1 99th pct": (99, False, False), "V2 same button": (95, True, False),
            "V3 known page": (95, False, True), "V4 same button + known page": (95, True, True)}


def build(warm, pct):
    per = defaultdict(list)
    for i, s, h in dests(warm):
        per[s].append((i, h))
    known = {s: np.array([h for _, h in v]) for s, v in per.items() if len(v) >= 3}
    loo = []
    for s, v in per.items():
        if s not in known:
            continue
        for i, h in v:
            others = [g for j, g in v if j != i]
            if others:
                loo.append(int((np.array(others) != h).sum(1).min()))
    return known, (float(np.percentile(loo, pct)) if loo else 0.0)


def mask(ep, known, T, same_button, known_page, allk):
    b = ahash(ep["frames"])
    miss = [None] * len(b)
    for t, x in enumerate(ep["log"]):
        s = x.get("sel")
        if x.get("kind") == "click" and s in known and t < len(b):
            m = (known[s] != b[t]).sum(1).min() > T
            if m and known_page:
                near_any = (allk != b[t]).sum(1).min() <= T
                near_before = t >= 1 and int((b[t - 1] != b[t]).sum()) <= T
                m = bool(near_any or near_before)
            if m:
                miss[t] = s
    out = []
    for t in range(len(b)):
        win = [m for m in miss[max(0, t - DW + 1): t + 1] if m is not None]
        out.append(max((win.count(s) for s in set(win)), default=0) >= DK if same_button else len(win) >= DK)
    return np.array(out)


def main(out_dir, *specs):
    rows, info = {}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        st = button_stats(warm, "all")
        three = {id(e): button_mask(e, st, "all", R, K, W) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4) for e in trap + clean}
        ev = lambda f: evaluate([runs_to_events(f(e)) for e in trap], trap, [runs_to_events(f(e)) for e in clean], clean)  # noqa: E731
        rows[f"{name}: three rules"] = ev(lambda e: three[id(e)])
        info[name] = {}
        for vn, (pct, sb, kp) in VARIANTS.items():
            known, T = build(warm, pct)
            allk = np.concatenate(list(known.values()))
            mm = {id(e): mask(e, known, T, sb, kp, allk) for e in trap + clean}
            info[name][vn] = T
            rows[f"{name}: {vn} alone"] = ev(lambda e: mm[id(e)])
            rows[f"{name}: three rules + {vn}"] = ev(lambda e: three[id(e)] | mm[id(e)])
        print(name, info[name], flush=True)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = ["# Destination rule: variants to cut false alarms", "", f"Thresholds T (bits) per site and variant: {info}", "", table(rows)]
    (out / "dest_fa.md").write_text("\n".join(txt) + "\n")
    (out / "dest_fa.json").write_text(json.dumps({"rows": rows, "info": info}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
