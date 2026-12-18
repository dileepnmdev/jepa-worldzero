"""Run 62: test the pre-registered address-bar destination option (setting nav_dest, BACKLOG item 5 of run 61) on real-app
recordings. Variants: the shipped default; default + nav_dest. Warm-up = first 30 normal sessions; test = the other 90
normal sessions + all trap sessions (as intent_score.py).

Usage: PYTHONPATH=.:agentsim python agentsim/nav_dest_score.py OUT_DIR "name=npz:raw" [...]
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from big_test_b import per_session
from circles import boot_all
from common import evaluate, runs_to_events
from fine_change import FRAMES, load
from stuck_detector import StuckDetector

VARIANTS = {"default": {}, "default + nav_dest": {"nav_dest": True}}


def score(eps):
    clean_all = [e for e in eps if e["trap"] == "none"]
    warm, clean = clean_all[:30], clean_all[30:]
    trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
    res, evs = {}, {}
    for v, kw in VARIANTS.items():
        det = StuckDetector(**kw)
        det.warm_up((e[FRAMES], e["log"]) for e in warm)

        def run(e):
            det.reset()
            return runs_to_events(np.array([det.update(f, a)["alarm"] for f, a in zip(e[FRAMES], e["log"])]))
        et, ec = [run(e) for e in trap], [run(e) for e in clean]
        r = evaluate(et, trap, ec, clean)
        per = collections.defaultdict(lambda: [0, 0])
        for e, h in zip(trap, per_session(et, trap)):
            per[e["trap"]][0] += h[2]
            per[e["trap"]][1] += h[1]
        res[v] = {"recall_all": r["recall_all"], "precision": r["precision"], "false_alarms_per_100_steps": r["false_alarms_per_100_steps"],
                  "median_delay_steps": r["median_delay_steps"], "per_trap": {t: a / b for t, (a, b) in sorted(per.items())},
                  "nav_paths_known": len(det.nav_known)}
        evs[v] = (et, ec)
    a, b = evs["default"], evs["default + nav_dest"]
    res["ci95_nav_dest_minus_default"] = boot_all(per_session(a[0], trap), [len(x) for x in a[1]],
                                                  per_session(b[0], trap), [len(x) for x in b[1]], len(clean[0]["actions"]))
    pa, pb = per_session(a[0], trap), per_session(b[0], trap)
    res["sessions_gained"] = collections.Counter(e["trap"] for e, x, y in zip(trap, pa, pb) if y[2] > x[2])
    res["sessions_lost"] = collections.Counter(e["trap"] for e, x, y in zip(trap, pa, pb) if y[2] < x[2])
    return res


def main(out_dir, *specs):
    out, lines = {}, ["# Address-bar destinations, setting nav_dest (run 62)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        res = out[name] = score(load(*paths.split(":")))
        faults = list(res["default"]["per_trap"])
        lines += [f"## {name}", "", "| Detector | " + " | ".join(faults) + " | All | Precision | False alarms /100 steps | Median delay | paths |",
                  "|" + "---|" * (len(faults) + 6)]
        for v in VARIANTS:
            x = res[v]
            lines.append(f"| {v} | " + " | ".join(f"{100 * x['per_trap'][t]:.0f}%" for t in faults) +
                         f" | **{100 * x['recall_all']:.0f}%** | {100 * x['precision']:.0f}% | {x['false_alarms_per_100_steps']:.2f} | "
                         f"{x['median_delay_steps']:.0f} | {x['nav_paths_known']} |")
        c = res["ci95_nav_dest_minus_default"]
        lines += ["", f"* nav_dest minus default, 95%: all-fault recall {100 * c['diff_all'][0]:.0f} to {100 * c['diff_all'][1]:.0f} points; "
                  f"false alarms {c['diff_fa'][0]:.2f} to {c['diff_fa'][1]:.2f} per 100 steps",
                  f"* sessions gained {dict(res['sessions_gained'])}, lost {dict(res['sessions_lost'])}", ""]
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "nav_dest_score.md").write_text("\n".join(lines) + "\n")
    (o / "nav_dest_score.json").write_text(json.dumps(out, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
