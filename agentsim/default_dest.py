"""Run 40: should the packaged detector use the destination rule by default?

Scores StuckDetector(destination=False) (automatic effect mode, as shipped) against StuckDetector(destination=True) on a NEW
recording (site C, "varied" agent, seed 48, zoom 1.25; not used by any earlier run) with a paired bootstrap.
Decision rule written before recording (docs/BACKLOG.md, run 39): turn it on by default if hard-case recall improves by
>= 5 points and false alarms rise by <= 0.1 per 100 steps.

Usage: PYTHONPATH=.:agentsim python agentsim/default_dest.py reports/agent-default-dest "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from big_test_b import boot, per_session
from common import evaluate, load_range, runs_to_events, table
from stuck_detector import StuckDetector


def online(det, ep):
    det.reset()
    return np.array([det.update(f, a)["alarm"] for f, a in zip(ep["frames"], ep["log"])])


def main(out_dir, *specs):
    rows, cis, dec = {}, {}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        evs = {}
        for label, dest in (("detector, destination off", False), ("detector, destination on", True)):
            det = StuckDetector(destination=dest, fine_cells=False)  # as shipped in run 40
            det.warm_up((e["frames"], e["log"]) for e in warm)
            et = [runs_to_events(online(det, e)) for e in trap]
            ec = [runs_to_events(online(det, e)) for e in clean]
            r = evaluate(et, trap, ec, clean)
            rows[f"{name}: {label} (mode {det.mode})"] = r
            evs[dest] = (et, ec, r)
        c = boot(per_session(evs[False][0], trap), [len(x) for x in evs[False][1]],
                 per_session(evs[True][0], trap), [len(x) for x in evs[True][1]], len(clean[0]["actions"]))
        cis[name] = c
        on, off = evs[True][2], evs[False][2]
        d_hard = on["recall_hard"] - off["recall_hard"]
        d_fa = on["false_alarms_per_100_steps"] - off["false_alarms_per_100_steps"]
        dec[name] = {"hard_gain_points": 100 * d_hard, "fa_change": d_fa, "turn_on": bool(d_hard >= 0.05 and d_fa <= 0.1)}
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda x: f"{100 * x[0]:.0f} to {100 * x[1]:.0f}"  # noqa: E731
    fa = lambda x: f"{x[0]:.2f} to {x[1]:.2f}"  # noqa: E731
    txt = ["# Destination rule on by default?", "", table(rows), "", "## 95% intervals, on minus off", ""]
    txt += [f"* {n}: hard-case recall {pct(c['diff_hard'])} points; false alarms {fa(c['diff_fa'])} per 100 steps" for n, c in cis.items()]
    txt += ["", f"Decision (rule written before recording): {dec}"]
    (out / "default_dest.md").write_text("\n".join(txt) + "\n")
    (out / "default_dest.json").write_text(json.dumps({"rows": rows, "ci95": cis, "decision": dec}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
