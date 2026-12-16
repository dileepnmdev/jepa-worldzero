"""Check rule 4 of the packaged detector (StuckDetector(destination=True), runs 33/39) against the offline rule
(dest_fa.py V2 "same button" since run 39; dest_rule.py thresholds).

Per recording: warm-up = first 30 normal sessions. Compares the learned destinations and threshold T, then feeds every test
session step by step to StuckDetector(mode="all", destination=True) and to StuckDetector(mode="all") and compares with the
offline "three rules + destination rule" and "three rules" masks: online alarm steps must all be flagged offline.

Usage: PYTHONPATH=.:agentsim python agentsim/check_dest_online.py reports/agent-dest-online "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from baselines import hash_mask, repeat_mask
from common import evaluate, load_range, runs_to_events, table
from dest_fa import mask as fa_mask
from dest_rule import build
from effect_rule2 import DEFAULT, button_stats, mask as button_mask
from stuck_detector import StuckDetector

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]


def online(det, ep):
    det.reset()
    return np.array([det.update(f, a)["alarm"] for f, a in zip(ep["frames"], ep["log"])])


def main(out_dir, *specs):
    rows, checks = {}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        st = button_stats(warm, "all")
        known, T = build(warm)
        det = StuckDetector(mode="all", destination=True, fine_cells=False)
        det.warm_up((e["frames"], e["log"]) for e in warm)
        same_known = set(det.dest_known) == set(known) and all(np.array_equal(det.dest_known[b], known[b]) for b in known)
        three = lambda e: button_mask(e, st, "all", R, K, W) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4)  # noqa: E731
        allk = np.concatenate(list(known.values()))
        same = det.s["dest_same_button"]
        off = lambda e: three(e) | fa_mask(e, known, T, same, False, allk)  # noqa: E731
        on = {id(e): online(det, e) for e in trap + clean}
        viol = sum(int((on[id(e)] & ~off(e)).sum()) for e in trap + clean)
        retro = sum(int((off(e) & ~on[id(e)]).sum()) for e in trap + clean)
        for label, f in (("offline three rules + destination", off), ("online StuckDetector(destination=True)", lambda e: on[id(e)])):
            rows[f"{name}: {label}"] = evaluate([runs_to_events(f(e)) for e in trap], trap, [runs_to_events(f(e)) for e in clean], clean)
        checks[name] = {"T_offline": T, "T_online": det.dest_T, "destinations_identical": same_known,
                        "online_alarm_steps_not_flagged_offline": viol, "offline_steps_flagged_only_retroactively": retro}
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = ["# Packaged detector with the destination rule vs offline dest_rule.py", "", table(rows), "", "## Checks", ""]
    txt += [f"* {n}: {c}" for n, c in checks.items()]
    (out / "check_dest.md").write_text("\n".join(txt) + "\n")
    (out / "check_dest.json").write_text(json.dumps({"rows": rows, "checks": checks}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
