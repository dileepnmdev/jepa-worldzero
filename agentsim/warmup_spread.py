"""Run 41 add-on: spread of warmup_size.py over WHICH normal sessions are used. For N in (5, 10, 20): 5 random subsets of the
30 warm-up sessions (numpy seed 0), same test sessions. Reports min / mean / max of hard-case catch rate and false alarms.

Usage: PYTHONPATH=.:agentsim python agentsim/warmup_spread.py reports/agent-warmup-size "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from common import evaluate, load_range, runs_to_events
from stuck_detector import StuckDetector
from warmup_size import online

NS, DRAWS = (5, 10, 20), 5


def main(out_dir, *specs):
    res = {}
    rng = np.random.default_rng(0)
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        clean = clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        res[name] = {}
        for n in NS:
            hs, fs = [], []
            for _ in range(DRAWS):
                idx = rng.choice(30, n, replace=False)
                det = StuckDetector(fine_cells=False)  # as shipped in run 41
                det.warm_up((clean_all[i]["frames"], clean_all[i]["log"]) for i in sorted(idx))
                r = evaluate([runs_to_events(online(det, e)) for e in trap], trap, [runs_to_events(online(det, e)) for e in clean], clean)
                hs.append(r["recall_hard"])
                fs.append(r["false_alarms_per_100_steps"])
            res[name][n] = {"hard": [min(hs), float(np.mean(hs)), max(hs)], "fa": [min(fs), float(np.mean(fs)), max(fs)]}
            print(name, n, res[name][n], flush=True)
    lines = ["# Spread over which warm-up sessions are used (5 random subsets each)", "",
             "Hard-case catch rate min / mean / max; false alarms per 100 steps min / mean / max.", "",
             "| Recording | N | hard caught | false alarms |", "|---|---|---|---|"]
    for name, d in res.items():
        for n, v in d.items():
            h, f = v["hard"], v["fa"]
            lines.append(f"| {name} | {n} | {100 * h[0]:.0f}% / {100 * h[1]:.0f}% / {100 * h[2]:.0f}% | {f[0]:.2f} / {f[1]:.2f} / {f[2]:.2f} |")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "warmup_spread.md").write_text("\n".join(lines) + "\n")
    (out / "warmup_spread.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
