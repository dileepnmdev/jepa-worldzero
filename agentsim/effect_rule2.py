"""Backlog item: a sharper "did the page react to the click?" rule (no training, per-site warm-up).

The first version (effect_rule.py) used one threshold for all clicks, but buttons differ: "Next" changes
a panel, "Pay" loads a new page. Here, normal sessions on the same site (warm-up) give, for every button,
its typical effect (median fraction of screen patches that changed after clicking it). A click is
"ineffective" if its effect is below RATIO x that button's typical effect. Buttons never seen in the
warm-up are ignored (their normal reaction is unknown). Effect is measured in two ways, as before:
"all" changed patches, or "new" changes only (patches that were not already changing the step before,
so clocks and carousels do not count as a reaction). Alarm when >= K of the last W actions were
ineffective clicks. Settings fixed before looking at test results: RATIO 0.5, K 2, W 5.

On the unseen site B, the fair setting is the warm-up on B (its own normal sessions 0-29). "Zero-shot"
(button stats from site A used on B) only works here because both sites share the same button ids,
which real websites would not; it is reported but flagged.

Usage: PYTHONPATH=.:agentsim python agentsim/effect_rule2.py runs/agent_npz_v3 runs/agent_raw_v3 \
           runs/agent_npz_b runs/agent_raw_b reports/agent-effect-rule2
"""
from __future__ import annotations

import itertools
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

import effect_rule
from baselines import hash_mask
from common import evaluate, load_range, load_split, runs_to_events, table

DEFAULT = {"ratio": 0.5, "k": 2, "w": 5}


def effects(ep: dict, mode: str) -> np.ndarray:
    effect_rule.MODE["v"] = mode
    return effect_rule.effect(ep["frames"])


def button_stats(warm: list[dict], mode: str) -> dict:
    per = defaultdict(list)
    for e in warm:
        eff = effects(e, mode)
        for t, x in enumerate(e["log"]):
            if x.get("kind") == "click" and x.get("sel"):
                per[x["sel"]].append(eff[t])
    return {s: float(np.median(v)) for s, v in per.items() if len(v) >= 3}


def mask(ep, stats, mode, ratio, k, w):
    eff = effects(ep, mode)
    bad = np.zeros(len(eff), bool)
    for t, x in enumerate(ep["log"]):
        s = x.get("sel")
        if x.get("kind") == "click" and s in stats and stats[s] > 0:
            bad[t] = eff[t] < ratio * stats[s]
    m = np.zeros(len(bad), bool)
    for t in range(len(bad)):
        m[t] = bad[max(0, t - w + 1): t + 1].sum() >= k
    return m


def ev(f, trap, clean):
    return evaluate([runs_to_events(f(e)) for e in trap], trap, [runs_to_events(f(e)) for e in clean], clean)


def main(a_npz, a_raw, b_npz, b_raw, out_dir):
    sites = {
        "A": tuple(load_split(a_npz, a_raw, s) for s in ("calibrate", "clean_test", "trap_test")),
        "B (unseen)": tuple(load_range(b_npz, b_raw, r) for r in (range(0, 30), range(30, 60), range(60, 120))),
    }
    r, k, w = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
    rows, grid = {}, {}
    for site, (warm, clean, trap) in sites.items():
        rows[f"Site {site}: screen-hash"] = ev(lambda e: hash_mask(e, 2, 3), trap, clean)
        for mode in ("all", "new"):
            st = button_stats(warm, mode)
            rows[f"Site {site}: per-button click effect ({mode}), warm-up on this site"] = ev(
                lambda e, st=st, mode=mode: mask(e, st, mode, r, k, w), trap, clean)
            rows[f"Site {site}: per-button ({mode}) + screen-hash"] = ev(
                lambda e, st=st, mode=mode: mask(e, st, mode, r, k, w) | hash_mask(e, 2, 3), trap, clean)
            for r2, k2, w2 in itertools.product((0.3, 0.5, 0.7), (1, 2, 3), (4, 6)):
                grid[f"{site} {mode} ratio={r2} k={k2} W={w2}"] = ev(
                    lambda e, st=st, mode=mode, r2=r2, k2=k2, w2=w2: mask(e, st, mode, r2, k2, w2), trap, clean)
        if site.startswith("B"):
            st_a = button_stats(sites["A"][0], "new")
            rows["Site B (unseen): per-button (new), stats from site A [same button ids: optimistic]"] = ev(
                lambda e: mask(e, st_a, "new", r, k, w), trap, clean)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = ["# Per-button click-effect rule (no training, per-site warm-up)", "", f"Settings fixed in advance: {DEFAULT}.", "",
           table(rows), "", "## Parameter grid (uses test results; for orientation only)", "", table(grid)]
    (out / "effect_rule2.md").write_text("\n".join(txt) + "\n")
    (out / "effect_rule2.json").write_text(json.dumps({"main": rows, "grid": grid}, indent=1, default=float))
    print(table(rows))


if __name__ == "__main__":
    main(*sys.argv[1:6])
