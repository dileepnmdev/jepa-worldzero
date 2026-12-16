"""Run 41: how many normal sessions does the packaged detector need before it works on a new website?

For each recording, StuckDetector() (defaults: automatic effect mode, destination rule on) is warmed up on the first N normal
sessions, N in (0, 3, 5, 10, 20, 30); the test sessions are the same for every N (normal sessions 30-119 and all trap
sessions), so the numbers differ only by how much warm-up the detector had. N = 0 means no warm-up (only the screen and
repetition rules work). Nothing is tuned.

Usage: PYTHONPATH=.:agentsim python agentsim/warmup_size.py reports/agent-warmup-size "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from common import evaluate, load_range, runs_to_events, table
from stuck_detector import StuckDetector

NS = (0, 3, 5, 10, 20, 30)


def online(det, ep):
    det.reset()
    return np.array([det.update(f, a)["alarm"] for f, a in zip(ep["frames"], ep["log"])])


def main(out_dir, *specs):
    rows, curve = {}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        clean = clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        curve[name] = {}
        for n in NS:
            det = StuckDetector(fine_cells=False)  # as shipped in run 41
            if n:
                det.warm_up((e["frames"], e["log"]) for e in clean_all[:n])
            r = evaluate([runs_to_events(online(det, e)) for e in trap], trap, [runs_to_events(online(det, e)) for e in clean], clean)
            rows[f"{name}: warm-up {n} sessions (mode {det.mode})"] = r
            curve[name][n] = {"hard": r["recall_hard"], "all": r["recall_all"], "fa": r["false_alarms_per_100_steps"]}
            print(name, n, curve[name][n], flush=True)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    head = "| Recording | " + " | ".join(f"N={n}" for n in NS) + " |"
    lines = [head, "|" + "---|" * (len(NS) + 1)]
    for name, c in curve.items():
        lines.append(f"| {name} | " + " | ".join(f"{100 * c[n]['hard']:.0f}% / {c[n]['fa']:.2f}" for n in NS) + " |")
    txt = ["# How much warm-up does the detector need?", "", "Hard-case catch rate / false alarms per 100 steps, by number of normal warm-up sessions N:", "",
           *lines, "", "## Full table", "", table(rows)]
    (out / "warmup_size.md").write_text("\n".join(txt) + "\n")
    (out / "warmup_size.json").write_text(json.dumps({"rows": rows, "curve": curve}, indent=1, default=float))
    print("\n".join(txt[:6 + len(lines)]))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
