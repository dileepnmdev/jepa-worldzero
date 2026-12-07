"""Step 3: simple stuck detectors that a team could write in an afternoon.

1. Screen-hash stagnation: average-hash (16x16 grayscale, threshold at mean) of each
   screenshot; "stuck" when the hash changes by <= h bits for >= N consecutive actions.
2. Action repetition: the same action (kind, target, value) appears >= k times in the
   last W actions, or the agent oscillates A,B,A,B.
3. Both combined (OR), the realistic heuristic stack.

To give the baselines their best shot, every parameter combination in a small grid
is scored and reported; the settings are NOT tuned on trap labels except where a row
says "best on test" (an optimistic upper bound, flagged as such).
False alarms are measured on held-out clean episodes.

Usage: python agentsim/baselines.py runs/agent_npz runs/agent_raw reports/agent-baselines
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

from common import evaluate, load_split, runs_to_events, table


def ahash(frames: np.ndarray, size: int = 16) -> np.ndarray:
    g = frames.astype(np.float32).mean(-1)  # [T, 64, 64]
    T, H, W = g.shape
    s = g.reshape(T, size, H // size, size, W // size).mean((2, 4)).reshape(T, -1)
    return s > s.mean(1, keepdims=True)


def hash_mask(ep: dict, h: int, n: int) -> np.ndarray:
    bits = ahash(ep["frames"])
    same = np.zeros(len(bits), bool)
    same[1:] = (bits[1:] != bits[:-1]).sum(1) <= h
    mask = np.zeros(len(bits), bool)
    run = 0
    for t in range(len(bits)):
        run = run + 1 if same[t] else 0
        if run >= n:
            mask[t - run + 1: t + 1] = True
    return mask


def action_key(entry: dict) -> tuple:
    return (entry.get("kind"), entry.get("sel"), entry.get("val"))


STUCK_ONLY = {("key", None, "Escape"), ("click", "#overlay-close", None)}


def repeat_mask(ep: dict, k: int, w: int, oscillation: bool = True, drop_stuck_only: bool = False) -> np.ndarray:
    keys = [action_key(e) for e in ep["log"]]
    if drop_stuck_only:  # bias check: hide actions the scripted agent only does while stuck
        keys = [("other", i, None) if key in STUCK_ONLY else key for i, key in enumerate(keys)]
    mask = np.zeros(len(keys), bool)
    for t in range(len(keys)):
        win = keys[max(0, t - w + 1): t + 1]
        if win.count(keys[t]) >= k and keys[t][0] not in ("type", "select", "start"):
            mask[t] = True
        if oscillation and t >= 3 and keys[t] == keys[t - 2] and keys[t - 1] == keys[t - 3] and keys[t] != keys[t - 1]:
            mask[t - 3: t + 1] = True
    return mask


def score(maskfn, trap_eps, clean_eps):
    et = [runs_to_events(maskfn(e)) for e in trap_eps]
    ec = [runs_to_events(maskfn(e)) for e in clean_eps]
    return evaluate(et, trap_eps, ec, clean_eps)


def main(npz_dir: str, raw_dir: str, out_dir: str) -> None:
    trap = load_split(npz_dir, raw_dir, "trap_test")
    clean = load_split(npz_dir, raw_dir, "clean_test")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    grid = {}
    for h, n in itertools.product([0, 2, 4, 8], [2, 3, 4, 6]):
        grid[f"hash h={h} N={n}"] = score(lambda e: hash_mask(e, h, n), trap, clean)
    for k, w in itertools.product([2, 3], [3, 4, 6]):
        grid[f"repeat k={k} W={w}"] = score(lambda e: repeat_mask(e, k, w), trap, clean)

    # Default settings a team would plausibly pick without trap data.
    default_hash, default_rep = (2, 3), (3, 4)
    main_rows = {
        f"Screen-hash (h={default_hash[0]}, N={default_hash[1]})": grid[f"hash h={default_hash[0]} N={default_hash[1]}"],
        f"Action repetition (k={default_rep[0]}, W={default_rep[1]})": grid[f"repeat k={default_rep[0]} W={default_rep[1]}"],
        "Both combined (OR)": score(lambda e: hash_mask(e, *default_hash) | repeat_mask(e, *default_rep), trap, clean),
        "Bias check: repetition ignoring Escape / Close clicks":
            score(lambda e: repeat_mask(e, *default_rep, drop_stuck_only=True), trap, clean),
    }
    # Optimistic upper bound: best grid setting by overall recall with <= 1 false alarm / 100 steps.
    ok = {k: v for k, v in grid.items() if v["false_alarms_per_100_steps"] <= 1.0}
    best = max(ok, key=lambda k: (ok[k]["recall_all"], -ok[k]["false_alarms_per_100_steps"]))
    main_rows[f"Best single setting on test ({best}) [optimistic]"] = grid[best]

    txt = ["# Step 3: simple baselines", "", table(main_rows), "", "## Full parameter grid", "", table(grid)]
    (out / "baselines.md").write_text("\n".join(txt) + "\n")
    (out / "baselines.json").write_text(json.dumps({"main": main_rows, "grid": grid}, indent=1))
    print(table(main_rows))


if __name__ == "__main__":
    main(*sys.argv[1:4])
