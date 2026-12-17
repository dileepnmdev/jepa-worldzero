"""Run 53: test the optional intent input (rule I1, docs/INTENT_SIGNAL.md) on a recording made with
`record_real.js --intent 1`. Variants: the default detector; default + I1; default + I1 with every intent removed
(sanity check: must equal the default exactly); since run 54 also I1 matching only the first 3 words of each intent. Warm-up = first 30 normal sessions; K for I1 is set there.

"default" is the detector as shipped before run 53 (intent off).

Usage: PYTHONPATH=.:agentsim python agentsim/intent_score.py OUT_DIR "name=npz:raw"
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

VARIANTS = {"default": ({"intent": False}, False), "default + I1": ({"intent": True, "intent_match": "exact"}, False), "default + I1, intents removed": ({"intent": True}, True),
            "default + I1, first 3 words": ({"intent": True, "intent_match": "prefix3"}, False),   # run 54 row
            "default + I1, word overlap": ({"intent": True, "intent_match": "jaccard"}, False),   # run 55 row
            "default + I1, word overlap or letter groups": ({"intent": True, "intent_match": "jaccard_tri"}, False)}   # run 57 row


def strip(log):
    return [{k: v for k, v in a.items() if k != "intent"} for a in log]


def main(out_dir, spec):
    name, paths = spec.split("=", 1)
    eps = load(*paths.split(":"))
    clean_all = [e for e in eps if e["trap"] == "none"]
    warm, clean = clean_all[:30], clean_all[30:]
    trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
    res, evs = {"name": name}, {}
    for v, (kw, rm) in VARIANTS.items():
        det = StuckDetector(**kw)
        det.warm_up((e[FRAMES], strip(e["log"]) if rm else e["log"]) for e in warm)

        def run(e):
            det.reset()
            log = strip(e["log"]) if rm else e["log"]
            return runs_to_events(np.array([det.update(f, a)["alarm"] for f, a in zip(e[FRAMES], log)]))
        et, ec = [run(e) for e in trap], [run(e) for e in clean]
        r = evaluate(et, trap, ec, clean)
        per = collections.defaultdict(lambda: [0, 0])
        for e, h in zip(trap, per_session(et, trap)):
            per[e["trap"]][0] += h[2]
            per[e["trap"]][1] += h[1]
        res[v] = {"recall_all": r["recall_all"], "precision": r["precision"], "false_alarms_per_100_steps": r["false_alarms_per_100_steps"],
                  "median_delay_steps": r["median_delay_steps"], "per_trap": {t: a / b for t, (a, b) in sorted(per.items())},
                  "intent_K": det.intent_K}
        evs[v] = (et, ec)
    c = boot_all(per_session(evs["default"][0], trap), [len(x) for x in evs["default"][1]],
                 per_session(evs["default + I1"][0], trap), [len(x) for x in evs["default + I1"][1]], len(clean[0]["actions"]))
    dead = [i for i, e in enumerate(trap) if e["trap"] == "dead_clicks"]
    pa, pb = per_session([evs["default"][0][i] for i in dead], [trap[i] for i in dead]), per_session([evs["default + I1"][0][i] for i in dead], [trap[i] for i in dead])
    res["ci95_I1_minus_default"] = c
    res["dead_clicks_points"] = 100 * (res["default + I1"]["per_trap"]["dead_clicks"] - res["default"]["per_trap"]["dead_clicks"])
    res["dead_clicks_sessions_gained"] = sum(b[2] > a[2] for a, b in zip(pa, pb))
    res["dead_clicks_sessions_lost"] = sum(b[2] < a[2] for a, b in zip(pa, pb))
    res["sanity_removed_equals_default"] = all(
        res["default + I1, intents removed"][k] == res["default"][k] for k in ("recall_all", "false_alarms_per_100_steps", "per_trap"))
    faults = list(res["default"]["per_trap"])
    lines = [f"# Optional intent input, rule I1 (run 53): {name}", "",
             "| Detector | " + " | ".join(faults) + " | All | Precision | False alarms /100 steps | Median delay | K |",
             "|" + "---|" * (len(faults) + 6)]
    for v in VARIANTS:
        x = res[v]
        lines.append(f"| {v} | " + " | ".join(f"{100 * x['per_trap'][t]:.0f}%" for t in faults) +
                     f" | **{100 * x['recall_all']:.0f}%** | {100 * x['precision']:.0f}% | {x['false_alarms_per_100_steps']:.2f} | "
                     f"{x['median_delay_steps']:.0f} | {x['intent_K']} |")
    lines += ["", f"* I1 minus default, 95%: all-fault recall {100 * c['diff_all'][0]:.0f} to {100 * c['diff_all'][1]:.0f} points; "
              f"false alarms {c['diff_fa'][0]:.2f} to {c['diff_fa'][1]:.2f} per 100 steps",
              f"* dead clicks: {res['dead_clicks_points']:+.0f} points ({res['dead_clicks_sessions_gained']} sessions gained, "
              f"{res['dead_clicks_sessions_lost']} lost)",
              f"* sanity, intents removed == default: {res['sanity_removed_equals_default']}"]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "intent_score.md").write_text("\n".join(lines) + "\n")
    (out / "intent_score.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
