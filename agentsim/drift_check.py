"""Run 68 (BACKLOG item 5, slice 1, measurement only): does rule 4 go stale when an app's content changes during a recording?

Normal sessions are numbered in recording order (record_tw.js / record_real.js hand them to workers in order), so later
numbers = later in time. For each recording:
  (a) default detector vs rule 4 off (destination=False), usual split (warm-up = normal 0-29, test = normal 30-119);
  (b) "spread" warm-up: every 4th normal session (0, 4, ..., 116) as warm-up, the other 90 as test, rule 4 on;
  (c) drift: with the usual warm-up, for every click on a rule-4 button in the 90 test normal sessions, the distance
      (differing bits of the 16x16 screen hash) to the nearest learned destination screen of that button, by thirds of
      the test sessions; and the share above the threshold dest_T (a rule-4 "miss").

Usage: PYTHONPATH=.:agentsim python agentsim/drift_check.py OUT_DIR "name=npz:raw" ...
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from big_test_b import per_session
from common import evaluate, runs_to_events
from fine_change import FRAMES, load
from stuck_detector import StuckDetector, ahash, to64


def run_eval(det, warm, clean, trap):
    det.warm_up((e[FRAMES], e["log"]) for e in warm)

    def ev(e):
        det.reset()
        return runs_to_events(np.array([det.update(f, a)["alarm"] for f, a in zip(e[FRAMES], e["log"])]))
    et, ec = [ev(e) for e in trap], [ev(e) for e in clean]
    r = evaluate(et, trap, ec, clean)
    per = collections.defaultdict(lambda: [0, 0])
    for e, h in zip(trap, per_session(et, trap)):
        per[e["trap"]][0] += h[2]
        per[e["trap"]][1] += h[1]
    return {"recall_all": r["recall_all"], "false_alarms_per_100_steps": r["false_alarms_per_100_steps"], "precision": r["precision"],
            "per_trap": {t: a / b for t, (a, b) in sorted(per.items())},
            "fa_events_by_third": [sum(len(x) for x in ec[i:i + len(ec) // 3]) for i in range(0, len(ec), len(ec) // 3)]}


def main(out_dir, *specs):
    res, lines = {}, ["# Rule 4 and content drift (run 68)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        normal = [e for e in eps if e["trap"] == "none"]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        out = {"default": run_eval(StuckDetector(), normal[:30], normal[30:], trap),
               "rule 4 off": run_eval(StuckDetector(destination=False), normal[:30], normal[30:], trap)}
        spread_w = [e for i, e in enumerate(normal) if i % 4 == 0]
        spread_t = [e for i, e in enumerate(normal) if i % 4 != 0]
        out["spread warm-up"] = run_eval(StuckDetector(), spread_w, spread_t, trap)
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in normal[:30])
        thirds = [[], [], []]
        for i, e in enumerate(normal[30:]):
            for f, a in zip(e[FRAMES], e["log"]):
                known = det.dest_known.get(a.get("sel")) if a.get("kind") == "click" else None
                if known is not None:
                    thirds[min(2, i // 30)].append(int((known != ahash(to64(f))).sum(1).min()))
        out["drift"] = {"dest_T": det.dest_T, "median_distance_by_third": [float(np.median(t)) if t else None for t in thirds],
                        "share_above_T_by_third": [float(np.mean(np.array(t) > det.dest_T)) if t else None for t in thirds],
                        "clicks_by_third": [len(t) for t in thirds]}
        res[name] = out
        faults = list(out["default"]["per_trap"])
        lines += [f"## {name}", "", "| Variant | " + " | ".join(faults) + " | All | Precision | False alarms /100 steps | FA events by third |",
                  "|" + "---|" * (len(faults) + 5)]
        for v in ("default", "rule 4 off", "spread warm-up"):
            x = out[v]
            lines.append(f"| {v} | " + " | ".join(f"{100 * x['per_trap'][t]:.0f}%" for t in faults) +
                         f" | **{100 * x['recall_all']:.0f}%** | {100 * x['precision']:.0f}% | {x['false_alarms_per_100_steps']:.2f} | "
                         f"{' / '.join(map(str, x['fa_events_by_third']))} |")
        d = out["drift"]
        lines += ["", f"Drift (usual warm-up, dest_T = {d['dest_T']:.0f} bits): rule-4 button clicks in test normal sessions by "
                  f"thirds {d['clicks_by_third']}; median distance to nearest learned destination "
                  f"{d['median_distance_by_third']}; share above dest_T {[round(x, 2) for x in d['share_above_T_by_third']]}.", ""]
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "drift_check.md").write_text("\n".join(lines) + "\n")
    (o / "drift_check.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
