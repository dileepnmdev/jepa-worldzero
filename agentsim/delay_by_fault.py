"""Run 116: how many steps after the stuck period starts the first alarm comes, per fault and app (same delay
definition as common.evaluate: first matching alarm event's start minus the label start, floored at 0; only caught
labels). Warm-up = first 30 normal sessions per recording, default detector. Recordings with the same app name pool.

    PYTHONPATH=.:agentsim python agentsim/delay_by_fault.py OUT_DIR "app=npz:raw" ...
Run 118: an optional first argument --set=NAME (repeatable) turns that boolean detector setting on (--set=NAME=false: off).
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from common import match, runs_to_events
from dead_miss import trace
from fine_change import FRAMES, load
from stuck_detector import StuckDetector


def main(out_dir, *specs, tol=1):
    sets = {a[6:].split("=")[0]: (a[6:].split("=")[1:] or ["true"])[0].lower() == "true"
            for a in specs if a.startswith("--set=")}   # run 126: --set=NAME=false turns a setting off
    specs = [a for a in specs if not a.startswith("--set=")]
    d = collections.defaultdict(lambda: collections.defaultdict(list))   # app -> fault -> delays
    lens = collections.defaultdict(lambda: collections.defaultdict(list))
    for spec in specs:
        app, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean = [e for e in eps if e["trap"] == "none"]
        det = StuckDetector(**sets)
        det.warm_up((e[FRAMES], e["log"]) for e in clean[:30])
        for e in eps:
            if e["trap"] == "none" or not e["labels"]:
                continue
            evs = runs_to_events(np.array([r["alarm"] for r in trace(det, e)]))
            ok, _ = match(evs, e["labels"], tol)
            for lab, hit in zip(e["labels"], ok):
                lens[app][lab["type"]].append(lab["end"] - lab["start"])
                if hit:
                    first = min(v["start_frame"] for v in evs
                                if v["start_frame"] - tol < lab["end"] and lab["start"] < v["end_frame"] + tol)
                    d[app][lab["type"]].append(max(0, first - lab["start"]))
    out, lines = {}, ["# Steps from the start of being stuck to the first alarm, caught stuck periods only (run 116)", "",
                      "| app | fault | caught | median delay | 90th pct | caught within 3 steps | median stuck length |",
                      "|---|---|---|---|---|---|---|"]
    for app in d:
        for f in sorted(set(d[app]) | set(lens[app])):
            v, L = d[app][f], lens[app][f]
            r = {"caught": len(v), "labels": len(L), "median": float(np.median(v)) if v else None,
                 "p90": float(np.quantile(v, 0.9)) if v else None,
                 "within3": float(np.mean(np.array(v) <= 3)) if v else None, "median_len": float(np.median(L))}
            out.setdefault(app, {})[f] = r
            lines.append(f"| {app} | {f} | {r['caught']} of {r['labels']} | {r['median']:.0f} | {r['p90']:.0f} | "
                         f"{100 * r['within3']:.0f}% | {r['median_len']:.0f} |" if v else f"| {app} | {f} | 0 of {len(L)} | - | - | - | - |")
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "delay_by_fault.md").write_text("\n".join(lines) + "\n")
    (o / "delay_by_fault.json").write_text(json.dumps(out, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
