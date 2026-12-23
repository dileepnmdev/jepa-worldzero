"""Run 129 (BACKLOG item 15): how many sessions does the rule-4 gate (on by default since run 128) need before it
helps? Stream order as fa_fix_score.py STREAM=1. Normal test sessions are split into consecutive blocks of 10 (in the
order the detector sees them); per block: false-alarm events per 100 normal steps for the default (gate on) and for
dest_gate=False, plus how many buttons the gate has switched off at the block's end.

    PYTHONPATH=.:agentsim python agentsim/gate_speed.py OUT_DIR "name=npz:raw" [...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from common import runs_to_events
from fine_change import FRAMES, load
from stuck_detector import StuckDetector


def run(eps, **kw):
    clean_all = [e for e in eps if e["trap"] == "none"]
    warm, clean = clean_all[:30], clean_all[30:]
    trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
    det = StuckDetector(**kw)
    det.warm_up((e[FRAMES], e["log"]) for e in warm)
    order = [x for p in zip(clean, trap) for x in p] + clean[len(trap):] + trap[len(clean):]
    blocks, cur, steps, gated = [], 0, 0, []
    s = det.s
    for e in order:
        det.reset()
        ev = runs_to_events(np.array([det.update(f, a)["alarm"] for f, a in zip(e[FRAMES], e["log"])]))
        if e["trap"] == "none":
            cur += len(ev)
            steps += len(e["actions"])
            gated.append(sum(len(h) >= s["gate_min"] and sum(h) > s["gate_rate"] * len(h) for h in det.gate_hist.values()))
            if len(gated) % 10 == 0:
                blocks.append({"sessions": len(gated), "fa_per_100": 100 * cur / steps, "gated_buttons": gated[-1]})
                cur, steps = 0, 0
    return blocks, det.destination


def main(out_dir, *specs):
    out, lines = {}, ["# How fast the rule-4 gate helps (run 129)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        on, dest = run(eps)
        off, _ = run(eps, dest_gate=False)
        out[name] = {"rule4_on": dest, "gate_on": on, "gate_off": off}
        lines += [f"## {name} (rule 4 {'on' if dest else 'off by the self-check'})", "",
                  "| normal sessions seen | false alarms /100 steps, gate off | gate on | buttons switched off |", "|---|---|---|---|"]
        lines += [f"| {a['sessions'] - 9}-{a['sessions']} | {b['fa_per_100']:.2f} | {a['fa_per_100']:.2f} | {a['gated_buttons']} |"
                  for a, b in zip(on, off)] + [""]
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "gate_speed.md").write_text("\n".join(lines))
    (o / "gate_speed.json").write_text(json.dumps(out, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
