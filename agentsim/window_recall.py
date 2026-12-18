"""Run 71: are the remaining misses just very short stuck periods? Shipped detector, per seed warm-up = first 30 normal
sessions, test = all labelled trap sessions (as real_summary.py). Each stuck label is matched to alarms as in the headline
numbers (big_test_b.match, same tolerance) and grouped by its length in steps (end - start): 1-2, 3-4, 5+.
Pooled over all given seeds; per fault and all faults, with 95% bootstrap intervals (labels resampled).

Usage: PYTHONPATH=.:agentsim python agentsim/window_recall.py OUT_DIR "app=npz:raw" ...   (same app name = pooled)
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from big_test_b import TOL, match
from common import runs_to_events
from dead_miss import trace
from fine_change import FRAMES, load
from real_summary import ci
from stuck_detector import StuckDetector

BUCKETS = (("1-2", 1, 2), ("3-4", 3, 4), ("5+", 5, 10 ** 6))


def bucket(n):
    return next(b for b, lo, hi in BUCKETS if lo <= n <= hi)


def main(out_dir, *specs):
    rows = collections.defaultdict(list)          # (app, fault, bucket) -> [caught 0/1]
    for spec in specs:
        app, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean = [e for e in eps if e["trap"] == "none"]
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in clean[:30])
        for e in (e for e in eps if e["trap"] != "none" and e["labels"]):
            ev = runs_to_events(np.array([r["alarm"] for r in trace(det, e)]))
            hit, _ = match(ev, e["labels"], TOL)
            for lab, h in zip(e["labels"], hit):
                b = bucket(lab["end"] - lab["start"])
                for f in (e["trap"], "all"):
                    rows[(app, f, b)].append(int(h))
                    rows[(app, f, "any")].append(int(h))
    lines = ["# Catch rate by length of the stuck period (run 71)", "",
             "| app | fault | " + " | ".join(f"{b} steps" for b, _, _ in BUCKETS) + " | any |", "|---|---|---|---|---|---|"]
    out = {}
    for app in dict.fromkeys(k[0] for k in rows):
        faults = sorted({k[1] for k in rows if k[0] == app and k[1] != "all"}) + ["all"]
        for f in faults:
            cells = []
            for b in [b for b, _, _ in BUCKETS] + ["any"]:
                v = rows.get((app, f, b), [])
                out[f"{app}|{f}|{b}"] = {"n": len(v), "caught": float(np.mean(v)) if v else None, "ci95": ci(v) if v else None}
                cells.append(f"{100 * np.mean(v):.0f}% of {len(v)} ({100 * ci(v)[0]:.0f}-{100 * ci(v)[1]:.0f})" if v else "-")
            lines.append(f"| {app} | {f} | " + " | ".join(cells) + " |")
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "window_recall.md").write_text("\n".join(lines) + "\n")
    (o / "window_recall.json").write_text(json.dumps(out, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
