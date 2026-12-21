"""Run 101: where do the default detector's false alarms come from? For each recording: warm-up on the first 30 normal
sessions, then on the other normal sessions count alarm steps per rule (reason text up to "(") and the alarm-step
rate with rule 4 off (destination=False). Also prints the run-93 self-check share.

    PYTHONPATH=.:agentsim python agentsim/fa_reasons.py OUT_DIR "name=npz:raw" [...]
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

from common import evaluate, runs_to_events
from fine_change import FRAMES, load
from stuck_detector import StuckDetector

import numpy as np


def main(out_dir, *specs):
    out, lines = {}, ["# Where false alarms come from (run 101)", "",
                      "| recording | self-check share | rule 4 on | false alarms /100 (default) | rule 4 off | alarm steps by rule |",
                      "|---|---|---|---|---|---|"]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        r = {}
        for tag, kw in (("default", {}), ("rule4_off", {"destination": False})):
            det = StuckDetector(**kw)
            det.warm_up((e[FRAMES], e["log"]) for e in warm)
            reasons = collections.Counter()

            def run(e, count):
                det.reset()
                outs = [det.update(f, a) for f, a in zip(e[FRAMES], e["log"])]
                if count:
                    for o in outs:
                        for x in o["reasons"]:
                            reasons[x.split(" (")[0]] += 1
                return runs_to_events(np.array([o["alarm"] for o in outs]))
            ec = [run(e, True) for e in clean]
            et = [run(e, False) for e in trap]
            r[tag] = {"fa": evaluate(et, trap, ec, clean)["false_alarms_per_100_steps"], "reasons": dict(reasons),
                      "share": det.selfcheck_share, "rule4": det.destination}
        out[name] = r
        d = r["default"]
        lines.append(f"| {name} | {100 * (d['share'] or 0):.1f}% | {d['rule4']} | {d['fa']:.2f} | {r['rule4_off']['fa']:.2f} | "
                     + ", ".join(f"{k}: {v}" for k, v in sorted(d["reasons"].items(), key=lambda kv: -kv[1])) + " |")
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "fa_reasons.md").write_text("\n".join(lines) + "\n")
    (o / "fa_reasons.json").write_text(json.dumps(out, indent=1, default=str))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
