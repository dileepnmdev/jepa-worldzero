"""Backlog item: per-button rule that ignores always-moving screen areas (run 24 follow-up).

Three ways to measure a click's effect (fraction of 8x8 patches of the 64x64 screen that changed by > 8/255):
  * all:    every patch counts (the rule used so far);
  * new:    patches that also changed at the step before do not count (effect_rule.py "new" mode);
  * masked: patches that change in more than half of the warm-up steps (an animated banner, a clock) are left out.
For each, the per-button rule (ratio 0.5, >= 2 weak clicks in the last 5; typical effect per button from the warm-up,
measured the same way) is scored alone and inside the three-rule detector (OR screen-hash h 2 N 3, OR repetition k 3 W 4).
All settings, including the 0.5 mask threshold, fixed before running. Warm-up = first 30 normal sessions of each recording.

Usage: PYTHONPATH=.:agentsim python agentsim/moving_areas.py reports/agent-moving-areas "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from baselines import hash_mask, repeat_mask
from common import evaluate, load_range, runs_to_events, table
from effect_rule2 import DEFAULT

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
MASK_SHARE = 0.5


def changed(frames):
    f = frames.astype(np.float32) / 255
    T = len(f)
    d = np.abs(f[1:] - f[:-1]).mean(-1).reshape(T - 1, 8, 8, 8, 8).mean((2, 4)) > 8 / 255
    return np.concatenate([np.ones((1, 8, 8), bool), d])  # first screen: everything "changed"


def effect(frames, mode, keep=None):
    d = changed(frames)
    if mode == "new":
        d = d.copy()
        d[2:] &= ~d[1:-1]
    if mode == "masked":
        return d[:, keep].mean(1)
    return d.reshape(len(d), -1).mean(1)


def stats(warm, mode, keep):
    per = defaultdict(list)
    for e in warm:
        eff = effect(e["frames"], mode, keep)
        for t, x in enumerate(e["log"]):
            if x.get("kind") == "click" and x.get("sel"):
                per[x["sel"]].append(eff[t])
    return {s: float(np.median(v)) for s, v in per.items() if len(v) >= 3}


def button(e, st, mode, keep):
    eff = effect(e["frames"], mode, keep)
    bad = np.array([x.get("kind") == "click" and st.get(x.get("sel"), 0) > 0 and eff[t] < R * st[x["sel"]]
                    for t, x in enumerate(e["log"])])
    return np.array([bad[max(0, t - W + 1): t + 1].sum() >= K for t in range(len(bad))])


def main(out_dir, *specs):
    rows, info = {}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        moving = np.concatenate([changed(e["frames"])[1:] for e in warm]).mean(0)
        keep = moving <= MASK_SHARE
        info[name] = {"patches_masked_of_64": int((~keep).sum())}
        for mode in ("all", "new", "masked"):
            st = stats(warm, mode, keep)
            for label, f in ((f"per-button ({mode}) alone", lambda e, st=st, mode=mode: button(e, st, mode, keep)),
                             (f"three rules, per-button ({mode})", lambda e, st=st, mode=mode:
                              button(e, st, mode, keep) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4))):
                rows[f"{name}: {label}"] = evaluate([runs_to_events(f(e)) for e in trap], trap,
                                                    [runs_to_events(f(e)) for e in clean], clean)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = ["# Per-button rule ignoring always-moving areas", "", f"Patches left out in 'masked' mode: {info}.", "", table(rows)]
    (out / "moving_areas.md").write_text("\n".join(txt) + "\n")
    (out / "moving_areas.json").write_text(json.dumps({"rows": rows, "info": info}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
