"""Check the packaged online detector (stuck_detector.py, with destination=False since run 40) against the offline three-rule detector of combo3.py.

For each recording: warm-up = first 30 normal sessions; then every test session is fed step by step. Checks that
(1) every online alarm step is also flagged offline (online can only be later, never different), and reports
(2) both detectors' scores with the same evaluation, (3) the time per step.

Usage: PYTHONPATH=.:agentsim python agentsim/check_stuck_detector.py reports/agent-stuck-detector "name=npz:raw" ...
Also checks the automatic effect-mode choice (run 27) against pick_mode.py.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

from baselines import hash_mask, repeat_mask
from common import evaluate, load_range, runs_to_events, table
from effect_rule2 import DEFAULT, button_stats, mask as button_mask
from moving_areas import button as ma_button, stats as ma_stats
from pick_mode import ORDER, keep_mask, loo_alarms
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
        det = StuckDetector(mode="all", destination=False, fine_cells=False)
        learned = det.warm_up((e["frames"], e["log"]) for e in warm)
        same_stats = set(learned) == set(st) and all(abs(learned[b] - st[b]) < 1e-6 for b in st)
        off_f = lambda e: button_mask(e, st, "all", R, K, W) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4)  # noqa: E731
        t0, steps, violations, extra_offline = time.time(), 0, 0, 0
        on_masks = {}
        for e in trap + clean:
            on, off = online(det, e), off_f(e)
            on_masks[id(e)] = on
            steps += len(on)
            violations += int((on & ~off).sum())
            extra_offline += int((off & ~on).sum())
        ms = 1000 * (time.time() - t0) / steps
        for label, f in (("offline three rules (combo3)", off_f), ("online StuckDetector", lambda e: on_masks[id(e)])):
            rows[f"{name}: {label}"] = evaluate([runs_to_events(f(e)) for e in trap], trap, [runs_to_events(f(e)) for e in clean], clean)
        # automatic mode choice (run 27) vs pick_mode.py's offline choice
        auto = StuckDetector(destination=False, fine_cells=False)
        auto.warm_up((e["frames"], e["log"]) for e in warm)
        loo = {m: loo_alarms(warm, m) for m in ORDER}
        off_mode = min(ORDER, key=lambda m: (loo[m], ORDER.index(m)))
        keep = keep_mask(warm)
        st_m = ma_stats(warm, off_mode, keep)
        off_auto = lambda e: ma_button(e, st_m, off_mode, keep) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4)  # noqa: E731
        auto_masks, auto_viol = {}, 0
        for e in trap + clean:
            on = online(auto, e)
            auto_masks[id(e)] = on
            auto_viol += int((on & ~off_auto(e)).sum())
        rows[f"{name}: offline, mode chosen by pick_mode ({off_mode})"] = evaluate(
            [runs_to_events(off_auto(e)) for e in trap], trap, [runs_to_events(off_auto(e)) for e in clean], clean)
        rows[f"{name}: online StuckDetector, automatic mode ({auto.mode})"] = evaluate(
            [runs_to_events(auto_masks[id(e)]) for e in trap], trap, [runs_to_events(auto_masks[id(e)]) for e in clean], clean)
        checks[name] = {"auto_mode": auto.mode, "auto_warm_up_alarms": auto.warm_up_alarms, "pick_mode_alarms": loo,
                        "auto_online_alarm_steps_not_flagged_offline": auto_viol,
                        "warm_up_stats_identical": same_stats, "online_alarm_steps_not_flagged_offline": violations,
                        "offline_steps_flagged_only_retroactively": extra_offline, "steps": steps, "ms_per_step": round(ms, 2)}
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = ["# Packaged online detector vs offline three-rule detector", "", table(rows), "", "## Checks", ""]
    txt += [f"* {n}: {c}" for n, c in checks.items()]
    (out / "check.md").write_text("\n".join(txt) + "\n")
    (out / "check.json").write_text(json.dumps({"rows": rows, "checks": {n: {k: v for k, v in c.items() if k != "ms_per_step"}
                                                                          for n, c in checks.items()}}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
