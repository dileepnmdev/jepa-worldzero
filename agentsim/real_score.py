"""Run 47: how does the stuck detector do on a REAL web app (Datasette) with realistic faults? A measurement, no decision.

Detectors (no settings changed for this app): default StuckDetector() (run 45), the run-44 version (fine_cells=False), and
the default without rule 4 (destination=False). Warm-up = first 30 normal sessions; test = the other 90 normal sessions +
all trap sessions with a stuck label. Detection = an alarm event matching the stuck period (same tolerance as everywhere).
Also: how many caught sessions per fault, the false-alarm rate, the median delay, and which rules fired first on catches.

Usage: PYTHONPATH=.:agentsim python agentsim/real_score.py OUT_DIR npz_dir raw_dir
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
from stuck_detector import StuckDetector

FAULTS = ["request_hangs", "server_error", "slow_then_error", "dead_clicks", "blocking_modal", "bounce_back"]
DETECTORS = {"default (run 45)": {}, "run 44 (fine_cells off)": {"fine_cells": False},
             "default, rule 4 off": {"destination": False}}


def main(out_dir, npz, raw):
    eps = load(npz, raw)
    clean_all = [e for e in eps if e["trap"] == "none"]
    warm, clean = clean_all[:30], clean_all[30:]
    trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
    res = {"sessions": {"warm_up": len(warm), "normal_test": len(clean), "trap_with_label": len(trap),
                        "trap_without_label": sum(1 for e in eps if e["trap"] != "none" and not e["labels"])}}
    lines = ["# Stuck detector on a real web app (Datasette, run 47)", "",
             "| Detector | " + " | ".join(FAULTS) + " | All | Precision | False alarms /100 steps | Median delay |",
             "|" + "---|" * (len(FAULTS) + 5)]
    for name, kw in DETECTORS.items():
        det = StuckDetector(**kw)
        det.warm_up((e[FRAMES], e["log"]) for e in warm)
        outs_t, et = [], []
        for e in trap:
            det.reset()
            o = [det.update(f, a) for f, a in zip(e[FRAMES], e["log"])]
            outs_t.append(o)
            et.append(runs_to_events(np.array([x["alarm"] for x in o])))
        ec = []
        for e in clean:
            det.reset()
            ec.append(runs_to_events(np.array([det.update(f, a)["alarm"] for f, a in zip(e[FRAMES], e["log"])])))
        r = evaluate(et, trap, ec, clean)
        hits = per_session(et, trap)
        per = {f: [0, 0] for f in FAULTS}
        first_rules = collections.Counter()
        for e, h, o in zip(trap, hits, outs_t):
            per[e["trap"]][0] += h[2]
            per[e["trap"]][1] += h[1]
            if h[2]:
                lab = e["labels"][0]
                t = next((t for t in range(max(0, lab["start"] - 1), len(o)) if o[t]["alarm"]), None)
                if t is not None:
                    first_rules.update(x.split(" (")[0] for x in o[t]["reasons"])
        rec = {f: per[f][0] / per[f][1] if per[f][1] else float("nan") for f in FAULTS}
        res[name] = {"recall": rec, "recall_all": r["recall_all"], "precision": r["precision"],
                     "false_alarms_per_100_steps": r["false_alarms_per_100_steps"], "median_delay_steps": r["median_delay_steps"],
                     "rules_at_first_alarm_on_catches": dict(first_rules.most_common()), "mode": det.mode}
        pct = lambda x: "n/a" if x != x else f"{100 * x:.0f}%"  # noqa: E731
        lines.append(f"| {name} | " + " | ".join(pct(rec[f]) for f in FAULTS) + f" | **{pct(r['recall_all'])}** | "
                     f"{pct(r['precision'])} | {r['false_alarms_per_100_steps']:.2f} | {r['median_delay_steps']:.0f} |")
    lines += ["", f"Sessions: {res['sessions']}", ""]
    lines += [f"* {n}: rules at the first alarm of caught stuck periods: {res[n]['rules_at_first_alarm_on_catches']}" for n in DETECTORS]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "real_score.md").write_text("\n".join(lines) + "\n")
    (out / "real_score.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
