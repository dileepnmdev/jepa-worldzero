"""Backlog item: choose the per-button effect mode (all / new / masked) per site from normal sessions only.

Only the 30 warm-up normal sessions of a site are used for the choice: for each mode, leave-one-out over those sessions
(typical button effects and the moving-area mask from the other 29, then the per-button rule run on the held-out one),
counting alarms (all are false, since these sessions are normal). The mode with the fewest such alarms is chosen
(ties: "all", then "masked", then "new"; order fixed in advance). The chosen mode is then scored once in the three-rule
detector on the site's 90 test normal sessions and its trap sessions (numbers from moving_areas.py's functions).

Usage: PYTHONPATH=.:agentsim python agentsim/pick_mode.py reports/agent-pick-mode "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from baselines import hash_mask, repeat_mask
from common import evaluate, load_range, runs_to_events, table
from moving_areas import MASK_SHARE, button, changed, stats

ORDER = ("all", "masked", "new")


def keep_mask(warm):
    return np.concatenate([changed(e["frames"])[1:] for e in warm]).mean(0) <= MASK_SHARE


def loo_alarms(warm, mode):
    n = 0
    for i, held in enumerate(warm):
        rest = warm[:i] + warm[i + 1:]
        keep = keep_mask(rest)
        n += len(runs_to_events(button(held, stats(rest, mode, keep), mode, keep)))
    return n


def main(out_dir, *specs):
    rows, choice = {}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        loo = {m: loo_alarms(warm, m) for m in ORDER}
        best = min(ORDER, key=lambda m: (loo[m], ORDER.index(m)))
        choice[name] = {"warm_up_leave_one_out_alarms": loo, "chosen": best}
        keep = keep_mask(warm)
        for mode in ORDER:
            st = stats(warm, mode, keep)
            f = lambda e, st=st, mode=mode: button(e, st, mode, keep) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4)  # noqa: E731
            tag = " (chosen)" if mode == best else ""
            rows[f"{name}: three rules, per-button ({mode}){tag}"] = evaluate(
                [runs_to_events(f(e)) for e in trap], trap, [runs_to_events(f(e)) for e in clean], clean)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = ["# Choosing the effect mode per site from normal warm-up sessions only", "", f"Choices: {choice}", "", table(rows)]
    (out / "pick_mode.md").write_text("\n".join(txt) + "\n")
    (out / "pick_mode.json").write_text(json.dumps({"choice": choice, "rows": rows}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
