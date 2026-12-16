"""Run 42: what if some warm-up sessions were secretly stuck ones?

Trap sessions are split per trap type into two halves by order (even positions -> warm-up pool, odd -> test). Warm-up = 20
sessions: k from the trap pool (k = 0, 2, 4, 6 = 0/10/20/30%) plus 20-k from the 30 normal warm-up sessions, 5 random draws
each (seed 0). Test = normal sessions 30-119 and the odd-position trap sessions (same for all settings).
Pre-written fix ("clean-up"): for each warm-up session, warm a detector on the other 19, run it on that session, count its
alarm events; drop sessions with >= 2 events, then warm up on the rest. Both reported. StuckDetector() defaults.

Usage: PYTHONPATH=.:agentsim python agentsim/warmup_dirty.py reports/agent-warmup-dirty "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from common import evaluate, load_range, runs_to_events
from stuck_detector import StuckDetector, count_runs

KS, DRAWS, N, DROP_AT = (0, 2, 4, 6), 5, 20, 2


def online(det, ep):
    det.reset()
    return [det.update(f, a)["alarm"] for f, a in zip(ep["frames"], ep["log"])]


def warm(sessions):
    det = StuckDetector(fine_cells=False)  # as shipped in run 42
    det.warm_up((e["frames"], e["log"]) for e in sessions)
    return det


def clean_up(sessions):
    keep = []
    for i, e in enumerate(sessions):
        det = warm(sessions[:i] + sessions[i + 1:])
        if count_runs(online(det, e)) < DROP_AT:
            keep.append(e)
    return keep


def main(out_dir, *specs):
    res = {}
    rng = np.random.default_rng(0)
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        by = defaultdict(list)
        for e in eps:
            if e["trap"] != "none" and e["labels"]:
                by[e["trap"]].append(e)
        pool = [e for v in by.values() for e in v[0::2]]
        trap = [e for v in by.values() for e in v[1::2]]
        clean = clean_all[30:]
        res[name] = {}
        for k in KS:
            out = {"plain": [], "clean-up": [], "dropped": [], "traps_dropped": []}
            for _ in range(DRAWS):
                ws = [clean_all[i] for i in rng.choice(30, N - k, replace=False)] + [pool[i] for i in rng.choice(len(pool), k, replace=False)]
                kept = clean_up(ws)
                out["dropped"].append(N - len(kept))
                out["traps_dropped"].append(sum(e["trap"] != "none" for e in ws) - sum(e["trap"] != "none" for e in kept))
                for lab, sess in (("plain", ws), ("clean-up", kept)):
                    det = warm(sess)
                    r = evaluate([runs_to_events(np.array(online(det, e))) for e in trap], trap,
                                 [runs_to_events(np.array(online(det, e))) for e in clean], clean)
                    out[lab].append((r["recall_hard"], r["false_alarms_per_100_steps"]))
            res[name][k] = {lab: {"hard_mean": float(np.mean([x[0] for x in v])), "hard_min": float(min(x[0] for x in v)),
                                  "fa_mean": float(np.mean([x[1] for x in v])), "fa_max": float(max(x[1] for x in v))}
                            for lab, v in out.items() if lab in ("plain", "clean-up")}
            res[name][k]["dropped_mean"] = float(np.mean(out["dropped"]))
            res[name][k]["traps_dropped_mean"] = float(np.mean(out["traps_dropped"]))
            print(name, k, res[name][k], flush=True)
    lines = ["# Warm-up with some stuck sessions mixed in", "",
             "20 warm-up sessions, k of them stuck ones; 5 random draws. Hard caught mean (min); false alarms per 100 steps mean (max).", "",
             "| Recording | stuck in warm-up | plain: hard | plain: false alarms | clean-up: hard | clean-up: false alarms | dropped (of which stuck) |",
             "|---|---|---|---|---|---|---|"]
    for name, d in res.items():
        for k, v in d.items():
            p, c = v["plain"], v["clean-up"]
            lines.append(f"| {name} | {k} of 20 | {100 * p['hard_mean']:.0f}% ({100 * p['hard_min']:.0f}%) | {p['fa_mean']:.2f} ({p['fa_max']:.2f}) | "
                         f"{100 * c['hard_mean']:.0f}% ({100 * c['hard_min']:.0f}%) | {c['fa_mean']:.2f} ({c['fa_max']:.2f}) | "
                         f"{v['dropped_mean']:.1f} ({v['traps_dropped_mean']:.1f}) |")
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "warmup_dirty.md").write_text("\n".join(lines) + "\n")
    (o / "warmup_dirty.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
