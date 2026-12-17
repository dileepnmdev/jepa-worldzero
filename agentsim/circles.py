"""Run 49: candidate rule 5, "going in circles" (no new screen in the last W steps; W = smallest of 6/8/10/12/16 with no
alarm on the warm-up sessions, T = rule 4's threshold). Default detector vs default + rule 5, per recording, with the
paired bootstrap. Warm-up = first 30 normal sessions, as everywhere.

Usage: PYTHONPATH=.:agentsim python agentsim/circles.py OUT_DIR OUT_NAME "name=npz:raw" ...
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

def boot_all(pa, ca, pb, cb, steps, n=2000, seed=0):
    """Paired bootstrap over sessions: all-trap recall difference and false-alarm difference (per 100 steps)."""
    rng = np.random.default_rng(seed)
    lab = np.array([x[1] for x in pa], float)
    da, db = np.array([x[2] for x in pa], float), np.array([x[2] for x in pb], float)
    ca, cb = np.array(ca, float), np.array(cb, float)
    d_all, d_fa = [], []
    for _ in range(n):
        ti, ci = rng.integers(0, len(lab), len(lab)), rng.integers(0, len(ca), len(ca))
        d_all.append((db[ti].sum() - da[ti].sum()) / lab[ti].sum())
        d_fa.append(100 * (cb[ci].sum() - ca[ci].sum()) / (len(ci) * steps))
    q = lambda v: [float(np.quantile(v, 0.025)), float(np.quantile(v, 0.975))]  # noqa: E731
    return {"diff_all": q(d_all), "diff_fa": q(d_fa)}


VARIANTS = {"default": {}, "default + rule 5": {"circles": True}}


def main(out_dir, out_name, *specs):
    res, lines = {}, ["# Rule 5 'going in circles' (run 49)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        evs, res[name] = {}, {}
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
            res[name][v] = {"recall_all": r["recall_all"], "recall_hard": r["recall_hard"], "precision": r["precision"],
                            "false_alarms_per_100_steps": r["false_alarms_per_100_steps"],
                            "median_delay_steps": r["median_delay_steps"], "per_trap": {t: a / b for t, (a, b) in per.items()},
                            "circle_W": getattr(det, "circle_W", None) if kw else None}
            evs[v] = (et, ec)
        c = boot_all(per_session(evs["default"][0], trap), [len(x) for x in evs["default"][1]],
                 per_session(evs["default + rule 5"][0], trap), [len(x) for x in evs["default + rule 5"][1]],
                 len(clean[0]["actions"]))
        res[name]["ci95_rule5_minus_default"] = c
        a, b = res[name]["default"], res[name]["default + rule 5"]
        lines.append(f"## {name} (rule 5 window W = {b['circle_W']})")
        for v in VARIANTS:
            x = res[name][v]
            lines.append(f"* {v}: all {100 * x['recall_all']:.0f}%, hard 3 "
                         + ("n/a" if x["recall_hard"] != x["recall_hard"] else f"{100 * x['recall_hard']:.0f}%")
                         + f", false alarms {x['false_alarms_per_100_steps']:.2f}/100 steps, delay {x['median_delay_steps']:.0f}; "
                         + ", ".join(f"{t} {100 * p:.0f}%" for t, p in sorted(x["per_trap"].items())))
        lines.append(f"* change: all {100 * (b['recall_all'] - a['recall_all']):+.1f} points, false alarms "
                     f"{b['false_alarms_per_100_steps'] - a['false_alarms_per_100_steps']:+.2f} (95%: all-recall "
                     f"{100 * c['diff_all'][0]:.0f} to {100 * c['diff_all'][1]:.0f}, false alarms {c['diff_fa'][0]:.2f} to {c['diff_fa'][1]:.2f})"
                     if "diff_all" in c else
                     f"* change: all {100 * (b['recall_all'] - a['recall_all']):+.1f} points, false alarms "
                     f"{b['false_alarms_per_100_steps'] - a['false_alarms_per_100_steps']:+.2f} (95% false alarms {c['diff_fa'][0]:.2f} to {c['diff_fa'][1]:.2f})")
        lines.append("")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{out_name}.md").write_text("\n".join(lines) + "\n")
    (out / f"{out_name}.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
