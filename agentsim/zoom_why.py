"""Backlog item: why does 125% zoom halve screen-hash's catches? (diagnosis only, no tuning)

For the site-B recordings at 512x512 (b2), 800x600 (bw) and 125% zoom (bz), looks at every step inside a labelled
stuck stretch of the trap sessions and reports:
  * the share of stuck steps whose screen counts as "unchanged" for screen-hash (<= 2 of 256 hash bits flip),
    overall and per trap type, and per kind of action the agent took at that step;
  * where on the screen the flipping hash bits are (16x16 grid: flip rate per row and the top cells);
  * the same flip map for normal sessions, for comparison.
Writes reports/<out>/zoom_why.md and .json and a picture of the flip maps (zoom_why.png).

Usage: PYTHONPATH=.:agentsim python agentsim/zoom_why.py reports/agent-zoom-why b2 bw bz
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from baselines import ahash  # noqa: E402
from common import load_range  # noqa: E402


def analyse(name):
    npz = f"runs/agent_npz_{name}"
    eps = load_range(npz, f"runs/agent_raw_{name}", range(len(list(Path(npz).glob("ep_*.npz")))))
    st_flips, cl_flips = np.zeros(256), np.zeros(256)
    n_st = n_cl = 0
    same_trap, same_kind = defaultdict(list), defaultdict(list)
    for e in eps:
        b = ahash(e["frames"])
        d = b[1:] != b[:-1]  # d[i-1]: change produced by step i
        if e["trap"] == "none":
            cl_flips += d.sum(0)
            n_cl += len(d)
            continue
        for lab in e["labels"]:
            for i in range(max(lab["start"], 1), min(lab["end"], len(b))):
                st_flips += d[i - 1]
                n_st += 1
                same = bool(d[i - 1].sum() <= 2)
                same_trap[e["trap"]].append(same)
                same_kind[e["log"][i].get("kind", "?")].append(same)
    allsame = [x for v in same_trap.values() for x in v]
    return {
        "stuck_steps": n_st,
        "unchanged_share": float(np.mean(allsame)),
        "unchanged_by_trap": {k: round(float(np.mean(v)), 2) for k, v in sorted(same_trap.items())},
        "unchanged_by_action": {k: [round(float(np.mean(v)), 2), len(v)] for k, v in sorted(same_kind.items())},
        "stuck_flip_rate_by_row": np.round((st_flips / n_st).reshape(16, 16).mean(1), 3).tolist(),
        "normal_flip_rate_by_row": np.round((cl_flips / n_cl).reshape(16, 16).mean(1), 3).tolist(),
        "stuck_top_cells": [(int(i // 16), int(i % 16), round(float(st_flips[i] / n_st), 2)) for i in np.argsort(-st_flips)[:8]],
        "_maps": ((st_flips / n_st).reshape(16, 16), (cl_flips / n_cl).reshape(16, 16)),
    }


def main(out_dir, *names):
    res = {n: analyse(n) for n in names}
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(2, len(names), figsize=(3 * len(names), 6))
    for j, n in enumerate(names):
        for i, (m, t) in enumerate(zip(res[n]["_maps"], ("stuck steps", "normal steps"))):
            ax[i, j].imshow(m, vmin=0, vmax=0.5, cmap="viridis")
            ax[i, j].set_title(f"{n}: {t}", fontsize=8)
            ax[i, j].axis("off")
    fig.suptitle("Share of steps each 16x16 hash cell flips (brighter = flips more)", fontsize=9)
    fig.tight_layout()
    fig.savefig(out / "zoom_why.png", dpi=100)
    for n in names:
        res[n].pop("_maps")
    lines = ["# Why does zoom change screen-hash? (stuck stretches of trap sessions, site B)", ""]
    for n, r in res.items():
        lines += [f"## {n}", "",
                  f"* Stuck steps: {r['stuck_steps']}; share counted as 'unchanged' (<= 2 bits): {100 * r['unchanged_share']:.0f}%",
                  f"* Unchanged share by trap: {r['unchanged_by_trap']}",
                  f"* Unchanged share by the agent's action [share, steps]: {r['unchanged_by_action']}",
                  f"* Flip rate per hash row (top to bottom), stuck: {r['stuck_flip_rate_by_row']}",
                  f"* Flip rate per hash row, normal sessions: {r['normal_flip_rate_by_row']}",
                  f"* Top flipping cells while stuck (row, col, rate): {r['stuck_top_cells']}", ""]
    (out / "zoom_why.md").write_text("\n".join(lines) + "\n")
    (out / "zoom_why.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
