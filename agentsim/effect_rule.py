"""Backlog item: a no-training "did the page react to the click?" rule.

For each step, measure how much of the screen changed since the previous screenshot: the fraction of
8x8-pixel patches whose mean absolute colour change exceeds 8/255 ("effect"). A click (or Enter-like
key) is "ineffective" when its effect is at or below a threshold. The agent is flagged as stuck when at least
k of its last W actions were ineffective clicks.

The threshold is a low quantile of the effect of clicks in clean calibration sessions, so it adapts to
how lively a site is (clock, banners, carousels move a little all the time). It can be set from site A
(zero-shot on site B) or from a short warm-up on site B. The parameters below were fixed before looking
at test results; a small grid is also reported (it includes test-set information, flagged as such).

Usage: PYTHONPATH=.:agentsim python agentsim/effect_rule.py runs/agent_npz_v3 runs/agent_raw_v3 \
           runs/agent_npz_b runs/agent_raw_b reports/agent-effect-rule [all|new]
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
DEFAULT = {"q": 0.1, "k": 2, "w": 5}


MODE = {"v": "all"}  # "all": every changed patch counts; "new": ignore patches that were already moving


def effect(frames: np.ndarray) -> np.ndarray:
    """Fraction of screen patches that changed at this step. In "new" mode, patches that also changed at the
    previous step (clock, banner, carousel: things that move all the time) are ignored, so only fresh changes
    caused by the action count."""
    f = frames.astype(np.float32) / 255
    T, H, W, _ = f.shape
    e = np.ones(T, np.float32)  # the first frame counts as "changed"
    d = np.abs(f[1:] - f[:-1]).mean(-1).reshape(T - 1, G, H // G, G, W // G).mean((2, 4)) > PIX
    if MODE["v"] == "new":
        d[1:] &= ~d[:-1]
    e[1:] = d.mean((1, 2))
    return e


def is_click(entry: dict) -> bool:
    return entry.get("kind") == "click"


def click_effects(eps: list[dict]) -> np.ndarray:
    return np.concatenate([effect(e["frames"])[[is_click(x) for x in e["log"]]] for e in eps])


def mask(ep: dict, thr: float, k: int, w: int) -> np.ndarray:
    eff = effect(ep["frames"])
    bad = np.array([is_click(x) for x in ep["log"]]) & (eff <= thr)
    m = np.zeros(len(bad), bool)
    for t in range(len(bad)):
        if bad[max(0, t - w + 1): t + 1].sum() >= k:
            m[t] = True
    return m


def score(trap, clean, thr, k, w, extra=None):
    f = (lambda e: mask(e, thr, k, w) | extra(e)) if extra else (lambda e: mask(e, thr, k, w))
    return evaluate([runs_to_events(f(e)) for e in trap], trap, [runs_to_events(f(e)) for e in clean], clean)


def main(a_npz, a_raw, b_npz, b_raw, out_dir):
    calib_a, clean_a, trap_a = (load_split(a_npz, a_raw, s) for s in ("calibrate", "clean_test", "trap_test"))
    calib_b, clean_b, trap_b = (load_range(b_npz, b_raw, r) for r in (range(0, 30), range(30, 60), range(60, 120)))
    ce_a, ce_b = click_effects(calib_a), click_effects(calib_b)
    q, k, w = DEFAULT["q"], DEFAULT["k"], DEFAULT["w"]
    thr_a, thr_b = float(np.quantile(ce_a, q)), float(np.quantile(ce_b, q))
    hash_ = lambda e: hash_mask(e, 2, 3)  # noqa: E731
    rows = {
        "Site A: click-effect rule": score(trap_a, clean_a, thr_a, k, w),
        "Site A: screen-hash": evaluate([runs_to_events(hash_(e)) for e in trap_a], trap_a,
                                        [runs_to_events(hash_(e)) for e in clean_a], clean_a),
        "Site A: click-effect + screen-hash": score(trap_a, clean_a, thr_a, k, w, hash_),
        "Site B (unseen): click-effect rule, zero-shot": score(trap_b, clean_b, thr_a, k, w),
        "Site B (unseen): click-effect rule, warm-up on B": score(trap_b, clean_b, thr_b, k, w),
        "Site B (unseen): screen-hash": evaluate([runs_to_events(hash_(e)) for e in trap_b], trap_b,
                                                 [runs_to_events(hash_(e)) for e in clean_b], clean_b),
        "Site B (unseen): click-effect (zero-shot) + screen-hash": score(trap_b, clean_b, thr_a, k, w, hash_),
    }
    grid = {}
    for qq, kk, ww in itertools.product((0.05, 0.1, 0.2), (1, 2, 3), (4, 6)):
        ta = float(np.quantile(ce_a, qq))
        grid[f"A q={qq} k={kk} W={ww}"] = score(trap_a, clean_a, ta, kk, ww)
        grid[f"B zero-shot q={qq} k={kk} W={ww}"] = score(trap_b, clean_b, ta, kk, ww)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = [f"# Click-effect rule (no training), mode: {MODE['v']}", "",
           f"Settings fixed in advance: quantile {q}, at least {k} ineffective clicks in the last {w} actions. "
           f"Thresholds: site A {thr_a:.4f}, site B warm-up {thr_b:.4f} (fraction of screen patches changed).", "",
           table(rows), "", "## Parameter grid (uses test results; for orientation only)", "", table(grid)]
    (out / "effect_rule.md").write_text("\n".join(txt) + "\n")
    (out / "effect_rule.json").write_text(json.dumps({"main": rows, "grid": grid, "thr_a": thr_a, "thr_b": thr_b},
                                                     indent=1, default=float))
    print(table(rows))
    print(f"thr_a {thr_a:.4f} thr_b {thr_b:.4f}")


if __name__ == "__main__":
    MODE["v"] = sys.argv[6] if len(sys.argv) > 6 else "all"
    main(*sys.argv[1:6])
