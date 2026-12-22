"""Run 117: why a fault is flagged late. For each caught stuck period of FAULT (default detector, warm-up = first 30
normal sessions): delay (as common.evaluate), the rule(s) of the first alarm, and the agent's first 3 actions in the
stuck period (kind:sel, with 'bad' = rule 2 counted the click as doing nothing, and the rule-1 unchanged run).

    PYTHONPATH=.:agentsim python agentsim/late_fault.py OUT_DIR FAULT "app=npz:raw" ...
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


def main(out_dir, fault, *specs, tol=1):
    res = collections.defaultdict(list)
    for spec in specs:
        app, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean = [e for e in eps if e["trap"] == "none"]
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in clean[:30])
        for e in eps:
            if e["trap"] != fault or not e["labels"]:
                continue
            rows = trace(det, e)
            evs = runs_to_events(np.array([r["alarm"] for r in rows]))
            ok, _ = match(evs, e["labels"], tol)
            for lab, hit in zip(e["labels"], ok):
                if lab["type"] != fault or not hit:
                    continue
                first = min(v["start_frame"] for v in evs
                            if v["start_frame"] - tol < lab["end"] and lab["start"] < v["end_frame"] + tol)
                s0 = lab["start"]
                res[app].append({"delay": max(0, first - s0),
                                 "first_rules": sorted({r.split(" (")[0] for r in rows[first]["reasons"]}),
                                 "first3": [f"{r['kind']}:{r['sel']}{' bad' if r['bad'] else ''} run={r['run']}"
                                            for r in rows[s0:s0 + 3]]})
    lines = [f"# Late alarms on {fault} (run 117)", ""]
    out = {}
    for app, v in res.items():
        late = [x for x in v if x["delay"] > 3]
        fr = collections.Counter(" + ".join(x["first_rules"]) for x in v)
        frl = collections.Counter(" + ".join(x["first_rules"]) for x in late)
        acts = collections.Counter(a.split(" run=")[0] for x in late for a in x["first3"])
        kinds = collections.Counter(a.split(":")[0] for x in late for a in x["first3"])
        out[app] = {"caught": len(v), "late": len(late), "first_rule_all": dict(fr), "first_rule_late": dict(frl),
                    "late_first3_actions": dict(acts.most_common()), "late_first3_kinds": dict(kinds), "items": v}
        lines += [f"## {app}: {len(late)} of {len(v)} caught periods flagged after more than 3 steps", "",
                  f"First alarm's rule, all: {dict(fr.most_common())}", "",
                  f"First alarm's rule, late ones: {dict(frl.most_common())}", "",
                  f"Kinds of the first 3 actions in late ones: {dict(kinds.most_common())}", "",
                  "| first-3 action in late ones | count |", "|---|---|"]
        lines += [f"| {a} | {c} |" for a, c in acts.most_common(10)] + [""]
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "late_fault.md").write_text("\n".join(lines))
    (o / "late_fault.json").write_text(json.dumps(out, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
