"""Run 115: what the agent was doing when a given rule raised a false alarm on normal sessions (generalises run 107's
unchanged_fa.py to any rule). Warm-up = first 30 normal sessions, default detector. Per alarm step with a reason that
starts with PREFIX: the last 3 actions (kind:sel). Also counts the clicked button of the alarm step and, for rule 4,
whether that button had few warm-up clicks (< 10).

    PYTHONPATH=.:agentsim python agentsim/rule_fa.py OUT_DIR "PREFIX" "name=npz:raw" [...]
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

from fine_change import FRAMES, load
from stuck_detector import StuckDetector


def main(out_dir, prefix, *specs):
    out, lines = {}, [f"# False alarms with reason '{prefix}...': the 3 actions before each alarm step (run 115)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        clean = [e for e in load(*paths.split(":")) if e["trap"] == "none"]
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in clean[:30])
        warm_clicks = collections.Counter(a.get("sel") for e in clean[:30] for a in e["log"] if a.get("kind") == "click")
        pats, sels, n, sessions = collections.Counter(), collections.Counter(), 0, set()
        for i, e in enumerate(clean[30:]):
            det.reset()
            for t, (f, a) in enumerate(zip(e[FRAMES], e["log"])):
                o = det.update(f, a)
                if any(r.startswith(prefix) for r in o["reasons"]):
                    n += 1
                    sessions.add(i)
                    pats[" > ".join(f"{x.get('kind')}:{x.get('sel')}" for x in e["log"][max(0, t - 2):t + 1])] += 1
                    sels[f"{a.get('kind')}:{a.get('sel')} (warm-up clicks {warm_clicks.get(a.get('sel'), 0)})"] += 1
        out[name] = {"alarm_steps": n, "sessions": len(sessions), "of_sessions": len(clean) - 30,
                     "patterns": dict(pats.most_common()), "alarm_step_action": dict(sels.most_common())}
        lines += [f"## {name}: {n} alarm steps in {len(sessions)} of {len(clean) - 30} normal test sessions", "",
                  "| last 3 actions | steps |", "|---|---|"]
        lines += [f"| {p} | {c} |" for p, c in pats.most_common(10)] + ["", "| action at the alarm step | steps |", "|---|---|"]
        lines += [f"| {p} | {c} |" for p, c in sels.most_common(8)] + [""]
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "rule_fa.md").write_text("\n".join(lines))
    (o / "rule_fa.json").write_text(json.dumps(out, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
