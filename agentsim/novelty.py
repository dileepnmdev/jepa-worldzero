"""Backlog item: a "never-seen-before screen" baseline (no learning beyond memorising clean screens).

For every screenshot (64x64), cut it into an 8x8 grid of 8x8-pixel patches. A patch's novelty is
the distance to the nearest patch at the same grid position in any clean training screenshot.
A step's novelty is the mean of its 2 most novel patches (same top-2 rule as the world model).
Threshold = quantile of novelty on clean calibration sessions (fixed in advance, as for the
world model). Steps above it are flagged.

This tests whether the world model's wins are just "something new is on screen".

Usage: PYTHONPATH=.:agentsim python agentsim/novelty.py runs/agent_npz_v2 runs/agent_raw_v2 reports/agent-novelty-v2
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import torch

from baselines import hash_mask, repeat_mask
from common import evaluate, load_split, runs_to_events, table

G, P, TOPK = 8, 8, 2


def patches(frames: np.ndarray) -> torch.Tensor:
    """[T, 64, 64, 3] uint8 -> [G*G, T, P*P*3] float."""
    f = torch.from_numpy(frames).float() / 255
    T = f.shape[0]
    x = f.reshape(T, G, P, G, P, 3).permute(1, 3, 0, 2, 4, 5).reshape(G * G, T, P * P * 3)
    return x


class Novelty:
    def __init__(self, train_eps: list[dict]):
        self.bank = torch.cat([patches(e["frames"]) for e in train_eps], 1)  # [G*G, N, d]

    def scores(self, frames: np.ndarray) -> np.ndarray:
        q = patches(frames)
        d = torch.stack([torch.cdist(q[i], self.bank[i]).min(1).values for i in range(G * G)], 1)  # [T, G*G]
        return d.topk(TOPK, 1).values.mean(1).numpy()


def main(npz_dir: str, raw_dir: str, out_dir: str) -> None:
    train, calib = load_split(npz_dir, raw_dir, "train"), load_split(npz_dir, raw_dir, "calibrate")
    clean, trap = load_split(npz_dir, raw_dir, "clean_test"), load_split(npz_dir, raw_dir, "trap_test")
    nov = Novelty(train)
    s_cal = np.concatenate([nov.scores(e["frames"]) for e in calib])
    s_trap = [nov.scores(e["frames"]) for e in trap]
    s_clean = [nov.scores(e["frames"]) for e in clean]

    def run(mask_fn):
        return evaluate([runs_to_events(mask_fn(i, e, s_trap)) for i, e in enumerate(trap)], trap,
                        [runs_to_events(mask_fn(i, e, s_clean)) for i, e in enumerate(clean)], clean)

    rows, curve = {}, {}
    for q in (0.99, 0.995, 0.999):
        thr = float(np.quantile(s_cal, q))
        nm = lambda i, e, S, thr=thr: S[i] > thr  # noqa: E731
        curve[f"Novelty (q={q})"] = run(nm)
        curve[f"Novelty + screen-hash + repetition (q={q})"] = run(
            lambda i, e, S, nm=nm: nm(i, e, S) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4))
        if q == 0.995:
            rows["Novelty only (q=0.995)"] = curve[f"Novelty (q={q})"]
            rows["Novelty + screen-hash + repetition (q=0.995)"] = curve[f"Novelty + screen-hash + repetition (q={q})"]
    zero = lambda i, e, S: np.zeros(len(e["actions"]), bool)  # noqa: E731
    rows["Screen-hash (h=2, N=3)"] = run(lambda i, e, S: zero(i, e, S) | hash_mask(e, 2, 3))
    rows["Screen-hash + repetition"] = run(lambda i, e, S: hash_mask(e, 2, 3) | repeat_mask(e, 3, 4))

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = ["# Never-seen-before screen baseline", "", table(rows), "", "## All calibration quantiles", "", table(curve)]
    (out / "novelty.md").write_text("\n".join(txt) + "\n")
    (out / "novelty.json").write_text(json.dumps({"main": rows, "curve": curve}, indent=1, default=float))
    print(table(rows))
    print(table(curve))


if __name__ == "__main__":
    main(*sys.argv[1:4])
