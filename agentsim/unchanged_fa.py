"""Run 107: what the agent was doing when rule 1 ("screen unchanged") raised a false alarm on normal sessions. For each
alarm step with that reason (warm-up = first 30 normal sessions, default detector): the last 3 actions (kind:sel,
progressed flag). Counts patterns per recording.

    PYTHONPATH=.:agentsim python agentsim/unchanged_fa.py OUT_DIR "name=npz:raw" [...]
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

from fine_change import FRAMES, load
from stuck_detector import StuckDetector


def main(out_dir, *specs):
    out, lines = {}, ["# Rule-1 false alarms: the 3 actions before each alarm step (run 107)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        clean = [e for e in load(*paths.split(":")) if e["trap"] == "none"]
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in clean[:30])
        pats, n = collections.Counter(), 0
        for e in clean[30:]:
            det.reset()
            for t, (f, a) in enumerate(zip(e[FRAMES], e["log"])):
                o = det.update(f, a)
                if any(r.startswith("screen unchanged") for r in o["reasons"]):
                    n += 1
                    pats[" > ".join(f"{x.get('kind')}:{x.get('sel')}{'' if x.get('progressed', True) else '(x)'}"
                                    for x in e["log"][max(0, t - 2):t + 1])] += 1
        out[name] = {"alarm_steps": n, "patterns": dict(pats.most_common())}
        lines += [f"## {name}: {n} rule-1 alarm steps", "", "| last 3 actions ((x) = no progress) | steps |", "|---|---|"]
        lines += [f"| {p} | {c} |" for p, c in pats.most_common(12)] + [""]
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "unchanged_fa.md").write_text("\n".join(lines))
    (o / "unchanged_fa.json").write_text(json.dumps(out, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
