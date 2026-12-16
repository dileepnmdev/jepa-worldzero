"""Run 44: why does the shipped detector raise so many false alarms on site3 (Field Office)?

For normal test sessions (same split as default_dest.py: warm-up = first 30 normal sessions), counts the start of every
alarm by the rule that raised it and by the action taken at that step. Runs the same count on an earlier site for
comparison.

Usage: PYTHONPATH=.:agentsim python agentsim/site3_fa.py reports/agent-site3 "name=npz:raw" ...
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

from common import load_range
from stuck_detector import StuckDetector


def rule_of(reason: str) -> str:
    return re.sub(r"\s*\(.*\)$", "", reason)


def main(out_dir, *specs):
    res = {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        det = StuckDetector(fine_cells=False)  # detector as shipped in run 44
        det.warm_up((e["frames"], e["log"]) for e in warm)
        by_rule, by_action, steps, starts = collections.Counter(), collections.Counter(), 0, 0
        for e in clean:
            det.reset()
            prev = False
            for f, a in zip(e["frames"], e["log"]):
                out = det.update(f, a)
                steps += 1
                if out["alarm"] and not prev:
                    starts += 1
                    for r in out["reasons"]:
                        by_rule[rule_of(r)] += 1
                    sel = a.get("sel") if isinstance(a, dict) else None
                    by_action[re.sub(r"-\w+$", "-*", str(sel)) if sel else (a.get("kind") if isinstance(a, dict) else str(a))] += 1
                prev = out["alarm"]
        res[name] = {"normal_test_sessions": len(clean), "steps": steps, "alarm_starts": starts,
                     "alarm_starts_per_100_steps": round(100 * starts / steps, 2), "mode": det.mode,
                     "by_rule": dict(by_rule.most_common()), "by_action_at_alarm": dict(by_action.most_common(12))}
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "site3_fa.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
