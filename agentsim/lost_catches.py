"""Run 46: which trap sessions does fine_cells (run 45) stop catching, and what moves on screen during them?

For each trap session caught by the run-44 detector (fine_cells=False) but not by the default one, prints the rules that
fired before, and where on the 256x256 copy (32x32 cells, rows 0-31 top to bottom) cells changed during the stuck period
(cells masked by warm-up left out). Same split as fine_change.py.

Usage: PYTHONPATH=.:agentsim python agentsim/lost_catches.py OUT_JSON "name=npz:raw" ...
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from big_test_b import per_session
from common import runs_to_events
from fine_change import FRAMES, load
from stuck_detector import StuckDetector, fine_changed, to256


def main(out_json, *specs):
    res = {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm = clean_all[:30]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        dets = {}
        for k, fc in (("old", False), ("new", True)):
            d = StuckDetector(fine_cells=fc)
            d.warm_up((e[FRAMES], e["log"]) for e in warm)
            dets[k] = d
        lost = []
        for e in trap:
            outs = {}
            for k, d in dets.items():
                d.reset()
                outs[k] = [d.update(f, a) for f, a in zip(e[FRAMES], e["log"])]
            hit = {}
            for k, o in outs.items():
                ev = runs_to_events(np.array([x["alarm"] for x in o]))
                hit[k] = per_session([ev], [e])[0][2] > 0
            if hit["old"] and not hit["new"]:
                lab = e["labels"][0]
                rules = collections.Counter(r.split(" (")[0] for t in range(lab["start"], lab["end"]) for r in outs["old"][t]["reasons"])
                rows = collections.Counter()
                for t in range(max(lab["start"], 1), lab["end"]):
                    c = fine_changed(to256(e[FRAMES][t - 1]), to256(e[FRAMES][t])) & dets["new"].fine_keep
                    rows.update(np.nonzero(c.any(1))[0].tolist())
                lost.append({"idx": e["idx"], "trap": e["trap"], "stuck_steps": lab["end"] - lab["start"],
                             "old_rules_during_stuck": dict(rules), "changed_rows_during_stuck": dict(sorted(rows.items())),
                             "actions_during_stuck": [str(e["log"][t].get("kind")) + ":" + str(e["log"][t].get("sel")) for t in range(lab["start"], lab["end"])]})
        res[name] = {"trap_sessions": len(trap), "lost": lost,
                     "masked_cells": int((~dets["new"].fine_keep).sum())}
    Path(out_json).parent.mkdir(parents=True, exist_ok=True)
    Path(out_json).write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
