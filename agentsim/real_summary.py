"""Run 63: real-app results of the shipped detector on honest labels (recordings made with `record_real.js --goal-done 1`).
Per seed: warm-up = first 30 normal sessions of that seed, test = the other 90 normal sessions + all trap sessions (as
intent_score.py). Pooled over seeds: per-fault recall with 95% bootstrap intervals (sessions resampled within each fault),
false alarms per 100 steps with a 95% interval (normal sessions resampled). Also: missed dead-click sessions with no
failed click at all in their stuck window (dead_miss.py's "clicks_low_effect" == 0).

Usage: PYTHONPATH=.:agentsim python agentsim/real_summary.py OUT_DIR "name=npz:raw" ...
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from big_test_b import per_session
from common import evaluate, runs_to_events
from dead_miss import summarise, trace
from fine_change import FRAMES, load
from stuck_detector import StuckDetector


def ci(values, n=2000, seed=0):
    rng = np.random.default_rng(seed)
    v = np.asarray(values, float)
    m = [v[rng.integers(0, len(v), len(v))].mean() for _ in range(n)]
    return [float(np.quantile(m, 0.025)), float(np.quantile(m, 0.975))]


def main(out_dir, *specs):
    hits, fa_sessions, steps, per_seed, dead_info = collections.defaultdict(list), [], None, {}, []
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in warm)
        traces = {id(e): trace(det, e) for e in trap + clean}
        ev = lambda e: runs_to_events(np.array([r["alarm"] for r in traces[id(e)]]))  # noqa: E731
        et, ec = [ev(e) for e in trap], [ev(e) for e in clean]
        r = evaluate(et, trap, ec, clean)
        per_seed[name] = {k: r[k] for k in ("recall_all", "precision", "false_alarms_per_100_steps", "median_delay_steps")}
        for e, h in zip(trap, per_session(et, trap)):
            hits[e["trap"]].append(h[2] / h[1])
            hits["all"].append(h[2] / h[1])
            if e["trap"] == "dead_clicks":
                for lab in e["labels"]:
                    dead_info.append({"seed": name, "caught": bool(h[2]), **summarise(traces[id(e)], lab, det.intent_K)})
        fa_sessions += [len(x) for x in ec]
        steps = len(clean[0]["actions"])
    faults = [f for f in sorted(hits) if f != "all"] + ["all"]
    pooled = {f: {"recall": float(np.mean(hits[f])), "ci95": ci(hits[f]), "n": len(hits[f])} for f in faults}
    fa = [100 * x / steps for x in fa_sessions]
    pooled["false_alarms_per_100_steps"] = {"value": float(np.mean(fa)), "ci95": ci(fa), "n_normal_sessions": len(fa)}
    missed = [d for d in dead_info if not d["caught"]]
    no_fail = [d for d in missed if d["clicks_low_effect"] == 0]
    lines = ["# Real app, shipped detector, honest labels (run 63)", "", "## Per seed", "",
             "| seed | all faults | precision | false alarms /100 steps | median delay |", "|---|---|---|---|---|"]
    lines += [f"| {k} | {100 * v['recall_all']:.0f}% | {100 * v['precision']:.0f}% | {v['false_alarms_per_100_steps']:.2f} | "
              f"{v['median_delay_steps']:.0f} |" for k, v in per_seed.items()]
    lines += ["", "## Pooled", "", "| fault | sessions | caught | 95% interval |", "|---|---|---|---|"]
    lines += [f"| {f} | {pooled[f]['n']} | {100 * pooled[f]['recall']:.0f}% | {100 * pooled[f]['ci95'][0]:.0f}-{100 * pooled[f]['ci95'][1]:.0f}% |"
              for f in faults]
    x = pooled["false_alarms_per_100_steps"]
    lines += ["", f"False alarms per 100 steps on {x['n_normal_sessions']} normal sessions: {x['value']:.2f} "
              f"(95%: {x['ci95'][0]:.2f}-{x['ci95'][1]:.2f})", "",
              f"Missed dead-click sessions: {len(missed)} of {len(dead_info)}; with no failed click in the stuck window: "
              f"{len(no_fail)}; their mean stuck window: {np.mean([d['steps'] for d in missed]):.1f} steps "
              f"(caught: {np.mean([d['steps'] for d in dead_info if d['caught']]):.1f})"]
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "real_summary.md").write_text("\n".join(lines) + "\n")
    (o / "real_summary.json").write_text(json.dumps({"per_seed": per_seed, "pooled": pooled, "dead_clicks": dead_info}, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
