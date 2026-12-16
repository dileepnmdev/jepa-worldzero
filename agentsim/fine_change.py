"""Run 45: fix "screen unchanged" (rule 1) false alarms on small in-place changes (site3, run 44).

Variants of the shipped StuckDetector (destination on, automatic effect mode), all settings fixed in advance:
  shipped      (as shipped in run 44) rule 1 = 16x16 hash of the 64x64 copy changed by <= 2 bits for >= 3 steps
  a_patches    as shipped, but a step only counts as unchanged if also no 8x8 patch changed (rule 2's grid)
  b_hash32     rule 1 uses a 32x32 hash (2x2-pixel cells), <= 8 bits
  ab           both
  c_fine256    a step only counts as unchanged if also no 8x8 cell of a 256x256 copy changed by > 8/255, ignoring cells
               that change in more than half of the warm-up steps (the clock); default since run 45
  d_fine_clicks  as c, but the 256x256 check only applies to steps whose action was a click (run 46 candidate)
Split as in run 40: warm-up = first 30 normal sessions, test = the other normal sessions + trap sessions.

Usage: PYTHONPATH=.:agentsim python agentsim/fine_change.py OUT_DIR OUT_NAME "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from big_test_b import boot, per_session
from common import evaluate, load_range, runs_to_events, table
import numpy as np
from stuck_detector import StuckDetector

def online(det, ep):
    det.reset()
    return np.array([det.update(f, a)["alarm"] for f, a in zip(ep[FRAMES], ep["log"])])


def load(npz, raw):
    eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
    for e in eps:
        e[FRAMES] = np.load(Path(npz) / f"ep_{e['idx']:04d}.npz")[FRAMES]
    return eps


VARIANTS = {"shipped": {"fine_cells": False}, "a_patches": {"still_patches": True, "fine_cells": False}, "b_hash32": {"unchanged_hash": 32, "fine_cells": False},
            "ab": {"still_patches": True, "unchanged_hash": 32, "fine_cells": False}, "c_fine256": {"fine_cells": True, "fine_clicks_only": False},
            "d_fine_clicks": {"fine_cells": True, "fine_clicks_only": True}}
FRAMES = "frames256"   # all variants get the 256x256 copies (the shipped rules shrink them to 64x64 themselves)


def main(out_dir, out_name, *specs):
    rows, res = {}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load(npz, raw)
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        evs = {}
        for v, kw in VARIANTS.items():
            det = StuckDetector(**kw)
            det.warm_up((e[FRAMES], e["log"]) for e in warm)
            et = [runs_to_events(online(det, e)) for e in trap]
            ec = [runs_to_events(online(det, e)) for e in clean]
            r = evaluate(et, trap, ec, clean)
            rows[f"{name}: {v}"] = r
            evs[v] = (et, ec, r)
        res[name] = {}
        for v in VARIANTS:
            if v == "shipped":
                continue
            c = boot(per_session(evs["shipped"][0], trap), [len(x) for x in evs["shipped"][1]],
                     per_session(evs[v][0], trap), [len(x) for x in evs[v][1]], len(clean[0]["actions"]))
            res[name][v] = {"hard_points": 100 * (evs[v][2]["recall_hard"] - evs["shipped"][2]["recall_hard"]),
                            "fa_change": evs[v][2]["false_alarms_per_100_steps"] - evs["shipped"][2]["false_alarms_per_100_steps"],
                            "ci95": c}
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = ["# Rule 1 on small in-place changes (run 45)", "", table(rows), "", "## Variant minus shipped (95% intervals)", ""]
    for n, d in res.items():
        for v, x in d.items():
            c = x["ci95"]
            txt.append(f"* {n}, {v}: hard-case recall {x['hard_points']:+.1f} points ({100 * c['diff_hard'][0]:.0f} to "
                       f"{100 * c['diff_hard'][1]:.0f}); false alarms {x['fa_change']:+.2f} per 100 steps "
                       f"({c['diff_fa'][0]:.2f} to {c['diff_fa'][1]:.2f})")
    (out / f"{out_name}.md").write_text("\n".join(txt) + "\n")
    (out / f"{out_name}.json").write_text(json.dumps({"rows": rows, "vs_shipped": res}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(*sys.argv[1:])
