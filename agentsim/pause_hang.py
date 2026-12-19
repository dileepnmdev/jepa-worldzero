"""Run 83 (diagnosis, no rule changes): how do hangs differ from harmless pauses? Shipped detector, per recording warm-up
= first 30 normal sessions. For each stuck label of a hang-type fault (HANGS), from the step-by-step trace:
  * what the agent did in the stuck window (share of wait/scroll steps, of reloads/Escape, of clicks/typing);
  * steps from the label start to the first alarm, and the rule(s) of that first alarm;
  * whether the label is caught by some alarm whose reasons are NOT only rule 1 ("screen unchanged") / rule 3 ("same
    action repeated", "going back and forth") -- i.e. would still be caught if rules 1 and 3 were silenced.
For normal test sessions (index 30+): every alarm step's reasons, and for "screen unchanged" steps the kinds of the 3
actions before it (were they waits/scrolls?).

Usage: PYTHONPATH=.:agentsim python agentsim/pause_hang.py OUT_DIR "name=npz:raw" ...
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from dead_miss import trace
from fine_change import FRAMES, load
from stuck_detector import StuckDetector

HANGS = ("request_hangs", "slow_then_error", "save_hangs", "infinite_spinner")
IDLE = ("wait", "scroll")
R13 = ("screen unchanged", "same action repeated", "going back and forth")


def only13(reasons):
    return all(r.startswith(R13) for r in reasons)


def main(out_dir, *specs):
    out, lines = {}, ["# Hangs vs harmless pauses (run 83, diagnosis)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean = [e for e in eps if e["trap"] == "none"]
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in clean[:30])
        hang = []
        for e in eps:
            if e["trap"] not in HANGS:
                continue
            rows = trace(det, e)
            for lab in e["labels"]:
                w = rows[lab["start"]:lab["end"]]
                kinds = collections.Counter(r["kind"] for r in w)
                first = next((i for i, r in enumerate(w) if r["alarm"]), None)
                hang.append({"fault": e["trap"], "steps": len(w),
                             "idle_share": sum(kinds[k] for k in IDLE) / max(len(w), 1),
                             "key_share": kinds["key"] / max(len(w), 1),
                             "first_alarm": first, "first_reasons": w[first]["reasons"] if first is not None else [],
                             "caught": first is not None,
                             "caught_without_r13": any(r["alarm"] and not only13(r["reasons"]) for r in w)})
        why, before = collections.Counter(), collections.Counter()
        for e in clean[30:]:
            rows = trace(det, e)
            for t, r in enumerate(rows):
                if not r["alarm"]:
                    continue
                for x in r["reasons"]:
                    why[x.split(" (")[0]] += 1
                if "screen unchanged" in r["reasons"]:
                    prev = [rows[j]["kind"] for j in range(max(0, t - 2), t + 1)]
                    before["all 3 idle" if all(k in IDLE for k in prev) else "some idle" if any(k in IDLE for k in prev)
                           else "no idle"] += 1
        res = out[name] = {"hang_labels": hang, "normal_alarm_reasons": dict(why), "unchanged_alarm_context": dict(before)}
        lines += [f"## {name}", ""]
        if hang:
            by = collections.defaultdict(list)
            for h in hang:
                by[h["fault"]].append(h)
            lines += ["| hang fault | labels | caught | caught without rules 1/3 | mean steps | idle share | Escape/reload share | "
                      "median steps to first alarm | first alarm only rules 1/3 |", "|---|---|---|---|---|---|---|---|---|"]
            for f, hs in sorted(by.items()):
                fa = [h["first_alarm"] for h in hs if h["caught"]]
                lines.append(f"| {f} | {len(hs)} | {sum(h['caught'] for h in hs)} | {sum(h['caught_without_r13'] for h in hs)} | "
                             f"{np.mean([h['steps'] for h in hs]):.1f} | {np.mean([h['idle_share'] for h in hs]):.2f} | "
                             f"{np.mean([h['key_share'] for h in hs]):.2f} | {np.median(fa) if fa else float('nan'):.0f} | "
                             f"{sum(h['caught'] and only13(h['first_reasons']) for h in hs)} |")
        else:
            lines.append("No hang-type faults in this recording.")
        lines += ["", "Normal test sessions, alarm steps by rule: " + ", ".join(f"{k} {v}" for k, v in why.most_common()),
                  "", "'Screen unchanged' alarm steps in normal sessions, the 3 actions up to it: " +
                  ", ".join(f"{k} {v}" for k, v in before.most_common()), ""]
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "pause_hang.md").write_text("\n".join(lines) + "\n")
    (o / "pause_hang.json").write_text(json.dumps(out, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
