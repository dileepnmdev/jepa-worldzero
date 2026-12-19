"""Run 75: does the warm-up have to match how the app looks? Shipped detector. For each row "name=WARM:TEST": warm up on
the first 30 normal sessions of WARM (npz:raw), test on all labelled trap sessions of TEST plus TEST's normal sessions
from index 30 on (so the test sessions are the same whatever the warm-up). Reports caught (all faults, per fault),
precision, which rules raised alarms in normal sessions, false alarms per 100 steps with 95% bootstrap intervals (as real_summary.py).

Usage: PYTHONPATH=.:agentsim python agentsim/look_shift.py OUT_DIR [--set=look_guard=1,...] "name=warm_npz:warm_raw=test_npz:test_raw" ...
(--set: detector settings for every row, integers; run 76)
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from big_test_b import per_session
from common import evaluate, runs_to_events
from dead_miss import trace
from fine_change import FRAMES, load
from real_summary import ci
from stuck_detector import StuckDetector


def score(warm_eps, test_eps, **settings):
    det = StuckDetector(**settings)
    det.warm_up((e[FRAMES], e["log"]) for e in [e for e in warm_eps if e["trap"] == "none"][:30])
    clean = [e for e in test_eps if e["trap"] == "none"][30:]
    trap = [e for e in test_eps if e["trap"] != "none" and e["labels"]]
    traces, off = {}, 0
    for e in trap + clean:
        traces[id(e)] = trace(det, e)
        off += bool(getattr(det, "look_off", False))   # run 78: sessions where look_session turned rule 4 off
    ev = lambda e: runs_to_events(np.array([r["alarm"] for r in traces[id(e)]]))  # noqa: E731
    et, ec = [ev(e) for e in trap], [ev(e) for e in clean]
    why = collections.Counter(x for e in clean for r in traces[id(e)] if r["alarm"] for x in (r["reasons"] or ["?"]))
    r = evaluate(et, trap, ec, clean)
    hits = collections.defaultdict(list)
    for e, h in zip(trap, per_session(et, trap)):
        hits[e["trap"]].append(h[2] / h[1])
        hits["all"].append(h[2] / h[1])
    steps = len(clean[0]["actions"])
    fa = [100 * len(x) / steps for x in ec]
    return {"caught": {f: float(np.mean(v)) for f, v in hits.items()}, "caught_ci95": ci(hits["all"]),
            "precision": r["precision"], "false_alarms_per_100_steps": float(np.mean(fa)), "fa_ci95": ci(fa),
            "normal_alarm_step_reasons": dict(why.most_common()), "n_trap": len(trap), "n_normal": len(clean),
            "look_off_sessions": off}


def main(out_dir, *specs):
    cache, res, settings = {}, {}, {}
    if specs and specs[0].startswith("--set="):
        settings = {k: int(v) for k, v in (x.split("=") for x in specs[0][6:].split(","))}
        specs = specs[1:]
    get = lambda p: cache.setdefault(p, load(*p.split(":")))  # noqa: E731
    for spec in specs:
        name, paths = spec.split("=", 1)
        warm, test = paths.split("=")
        res[name] = score(get(warm), get(test), **settings)
    faults = sorted({f for v in res.values() for f in v["caught"] if f != "all"})
    lines = ["# Warm-up look vs test look (run 75)" + (f", settings {settings}" if settings else ""), "",
             "| row | caught (95%) | " + " | ".join(faults) + " | precision | false alarms /100 steps (95%) |",
             "|---|---|" + "---|" * len(faults) + "---|---|"]
    for name, v in res.items():
        c = v["caught"]
        lines.append(f"| {name} | {100 * c['all']:.0f}% ({100 * v['caught_ci95'][0]:.0f}-{100 * v['caught_ci95'][1]:.0f}) | "
                     + " | ".join(f"{100 * c.get(f, float('nan')):.0f}%" for f in faults)
                     + f" | {100 * v['precision']:.0f}% | {v['false_alarms_per_100_steps']:.2f} ({v['fa_ci95'][0]:.2f}-{v['fa_ci95'][1]:.2f}) |")
    lines += ["", "Test sessions where the look check turned rule 4 off: " +
              ", ".join(f"{name} {v['look_off_sessions']} of {v['n_trap'] + v['n_normal']}" for name, v in res.items())]
    lines += ["", "Alarm steps in normal test sessions, by the rule that raised them (a step can have several):", ""]
    lines += [f"* {name}: " + ", ".join(f"{k} {n}" for k, n in v["normal_alarm_step_reasons"].items()) for name, v in res.items()]
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "look_shift.md").write_text("\n".join(lines) + "\n")
    (o / "look_shift.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
