"""Backlog item: screen-hash that ignores parts of the page that always move.

Plain screen-hash says "stuck" when the screen barely changes for N steps, but live clocks, banners and
carousels keep parts of a page moving even when nothing works. Here the screen is cut into an 8x8 grid
of patches; a patch "changed" when its mean absolute colour change exceeds 8/255. Patches that move
on their own are ignored, found in one of two ways (no trap labels, no learning beyond counting):
  * warm-up: a patch is "always moving" if it changed in >= 30% of steps in normal sessions on this site
    (site A: its clean calibration sessions; site B: 30 normal sessions on B);
  * online:  a patch is ignored at a step if it changed in at least 2 of the previous 3 steps (no warm-up).
A step counts as "unchanged" when at most 1 of the remaining patches changed; alarm when >= 3 steps in a
row are unchanged (same N as the screen-hash baseline). Settings fixed before looking at test results;
a small grid is reported for orientation (it uses test results, flagged as such).

Usage: PYTHONPATH=.:agentsim python agentsim/masked_hash.py runs/agent_npz_v3 runs/agent_raw_v3 \
           runs/agent_npz_b runs/agent_raw_b reports/agent-masked-hash [all|wait]
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

from baselines import hash_mask
from common import evaluate, load_range, load_split, runs_to_events, table

G, PIX = 8, 8 / 255
DEFAULT = {"moving_frac": 0.3, "max_changed": 1, "n": 3}


def changed(frames: np.ndarray) -> np.ndarray:
    """[T, G, G] bool: patch changed since the previous screenshot (first step: all changed)."""
    f = frames.astype(np.float32) / 255
    T, H, W, _ = f.shape
    c = np.ones((T, G, G), bool)
    c[1:] = np.abs(f[1:] - f[:-1]).mean(-1).reshape(T - 1, G, H // G, G, W // G).mean((2, 4)) > PIX
    return c


MASK_FROM = {"v": "all"}  # "all": every warm-up step; "wait": only steps where the agent waited (no input)


def moving_mask(warmup: list[dict], frac: float) -> np.ndarray:
    """Patches that change in >= frac of warm-up steps. In "wait" mode only steps where the agent did nothing
    count, so page changes caused by the agent's own clicks do not make the whole screen look "always moving"."""
    if MASK_FROM["v"] == "wait":
        # frame 0 is logged as "start", never "wait", so its all-changed placeholder is excluded
        c = np.concatenate([changed(e["frames"])[np.array([x.get("kind") == "wait" for x in e["log"]])] for e in warmup])
    else:
        c = np.concatenate([changed(e["frames"])[1:] for e in warmup])
    return c.mean(0) >= frac


def run_mask(still: np.ndarray, n: int) -> np.ndarray:
    m, run = np.zeros(len(still), bool), 0
    for t in range(len(still)):
        run = run + 1 if still[t] else 0
        if run >= n:
            m[t - run + 1: t + 1] = True
    return m


def warm_mask(ep, moving, max_changed, n):
    c = changed(ep["frames"]) & ~moving
    return run_mask(c.reshape(len(c), -1).sum(1) <= max_changed, n)


def online_mask(ep, max_changed, n):
    c = changed(ep["frames"])
    keep = np.ones_like(c)
    for t in range(3, len(c)):
        keep[t] = c[t - 3:t].sum(0) < 2
    still = (c & keep).reshape(len(c), -1).sum(1) <= max_changed
    still[0] = False
    return run_mask(still, n)


def ev(f, trap, clean):
    return evaluate([runs_to_events(f(e)) for e in trap], trap, [runs_to_events(f(e)) for e in clean], clean)


def main(a_npz, a_raw, b_npz, b_raw, out_dir):
    sites = {
        "A": (load_split(a_npz, a_raw, "calibrate"), load_split(a_npz, a_raw, "clean_test"), load_split(a_npz, a_raw, "trap_test")),
        "B (unseen)": tuple(load_range(b_npz, b_raw, r) for r in (range(0, 30), range(30, 60), range(60, 120))),
    }
    fr, mc, n = DEFAULT["moving_frac"], DEFAULT["max_changed"], DEFAULT["n"]
    rows, grid, info = {}, {}, {}
    for site, (warm, clean, trap) in sites.items():
        mov = moving_mask(warm, fr)
        info[site] = int(mov.sum())
        rows[f"Site {site}: screen-hash"] = ev(lambda e: hash_mask(e, 2, 3), trap, clean)
        rows[f"Site {site}: ignore moving areas, warm-up"] = ev(lambda e: warm_mask(e, mov, mc, n), trap, clean)
        rows[f"Site {site}: ignore moving areas, online"] = ev(lambda e: online_mask(e, mc, n), trap, clean)
        if site.startswith("B"):
            mov_a = moving_mask(sites["A"][0], fr)
            rows["Site B (unseen): ignore moving areas, warm-up on A (zero-shot)"] = ev(lambda e: warm_mask(e, mov_a, mc, n), trap, clean)
        for f2, m2, n2 in itertools.product((0.2, 0.3, 0.5), (0, 1, 2), (2, 3, 4)):
            mv = moving_mask(warm, f2)
            grid[f"{site} warm-up frac={f2} max_changed={m2} N={n2}"] = ev(lambda e: warm_mask(e, mv, m2, n2), trap, clean)
        for m2, n2 in itertools.product((0, 1, 2), (2, 3, 4)):
            grid[f"{site} online max_changed={m2} N={n2}"] = ev(lambda e: online_mask(e, m2, n2), trap, clean)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = [f"# Screen-hash that ignores always-moving areas (no training), warm-up mask from: {MASK_FROM['v']} steps", "",
           f"Settings fixed in advance: {DEFAULT}. Patches marked always-moving (of 64): {info}.", "",
           table(rows), "", "## Parameter grid (uses test results; for orientation only)", "", table(grid)]
    (out / "masked_hash.md").write_text("\n".join(txt) + "\n")
    (out / "masked_hash.json").write_text(json.dumps({"main": rows, "grid": grid, "moving_patches": info}, indent=1, default=float))
    print(table(rows))
    print("always-moving patches:", info)


if __name__ == "__main__":
    MASK_FROM["v"] = sys.argv[6] if len(sys.argv) > 6 else "all"
    main(*sys.argv[1:6])
