"""Run 128 (BACKLOG item 14): which fault sessions does `gate_clean` lose, and why? Stream mode as fa_fix_score.py
STREAM=1 (one detector per setting; test sessions normal/fault alternating). For each fault session caught by the
default but not by gate_clean: fault, stuck window, the clicks in it, and per clicked button whether the gate had
switched rule 4 off for it at that moment (with the gate's remembered unknown share).

    PYTHONPATH=.:agentsim python agentsim/gate_lost.py OUT_DIR "name=npz:raw" [...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from big_test_b import per_session
from common import runs_to_events
from fine_change import FRAMES, load
from stuck_detector import StuckDetector


def stream(eps, **kw):
    clean_all = [e for e in eps if e["trap"] == "none"]
    warm, clean = clean_all[:30], clean_all[30:]
    trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
    det = StuckDetector(**kw)
    det.warm_up((e[FRAMES], e["log"]) for e in warm)
    order = [x for pair in zip(clean, trap) for x in pair] + clean[len(trap):] + trap[len(clean):]
    got, gates = {}, {}
    for e in order:
        det.reset()
        rows, g = [], []
        for f, a in zip(e[FRAMES], e["log"]):
            sel = a.get("sel")
            h = det.gate_hist.get(sel) if a.get("kind") == "click" else None
            g.append(None if h is None else (len(h), float(np.mean(h)) if len(h) else 0.0))
            rows.append(det.update(f, a)["alarm"])
        got[id(e)], gates[id(e)] = runs_to_events(np.array(rows)), g
    return trap, got, gates


def main(out_dir, *specs):
    out, lines = {}, ["# Fault sessions lost by gate_clean (run 128)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        trap, a, _ = stream(eps)
        _, b, gates = stream(eps, dest_gate=True, gate_clean=True)
        ha = per_session([a[id(e)] for e in trap], trap)
        hb = per_session([b[id(e)] for e in trap], trap)
        lost = []
        for e, x, y in zip(trap, ha, hb):
            if x[2] > y[2]:
                for lab in e["labels"]:
                    w = range(lab["start"], lab["end"])
                    clicks = [f"{e['log'][t].get('sel')}" + ("" if gates[id(e)][t] is None else
                              f" (gate {gates[id(e)][t][0]} remembered, {100 * gates[id(e)][t][1]:.0f}% unknown)")
                              for t in w if t < len(e["log"]) and e["log"][t].get("kind") == "click"]
                    lost.append({"fault": e["trap"], "start": lab["start"], "end": lab["end"], "clicks": clicks})
        out[name] = lost
        lines += [f"## {name}: {len(lost)} stuck periods lost", ""]
        lines += [f"* {x['fault']} steps {x['start']}-{x['end']}: clicks " + "; ".join(x["clicks"]) for x in lost] + [""]
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "gate_lost.md").write_text("\n".join(lines))
    (o / "gate_lost.json").write_text(json.dumps(out, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
