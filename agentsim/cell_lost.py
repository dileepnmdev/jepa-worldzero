"""Run 103 (BACKLOG item 2): which stuck periods does the detector catch when buttons are named but miss when they are
known only by screen position (64-px cells, cell_keys.py)? For each such label: fault type, the rules that fired by
name inside the label window, the stuck actions (name and cell), and whether the cell-keyed detector had a learned
destination / typical effect for those cells.

    PYTHONPATH=.:agentsim python agentsim/cell_lost.py OUT_DIR "name=npz:raw"
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from cell_keys import to_cells
from common import runs_to_events
from fine_change import FRAMES, load
from jepa_worldzero.eval.metrics import match
from stuck_detector import StuckDetector


def run_all(eps, warm, trap):
    det = StuckDetector()
    det.warm_up((e[FRAMES], e["log"]) for e in warm)
    res = []
    for e in trap:
        det.reset()
        outs, known = [], []
        for f, a in zip(e[FRAMES], e["log"]):
            outs.append(det.update(f, a))
            s = a.get("sel")
            known.append((s in det.dest_known, bool(det.button_typical.get(s))))
        ev = runs_to_events(np.array([o["alarm"] for o in outs]))
        res.append((outs, known, match(ev, e["labels"], 1)[0]))
    return det, res


def main(out_dir, spec):
    name, paths = spec.split("=", 1)
    eps = load(*paths.split(":"))
    ceps = to_cells(eps)
    pick = lambda E: ([e for e in E if e["trap"] == "none"][:30], [e for e in E if e["trap"] != "none" and e["labels"]])  # noqa: E731
    dn, rn = run_all(eps, *pick(eps))
    dc, rc = run_all(ceps, *pick(ceps))
    trap, ctrap = pick(eps)[1], pick(ceps)[1]
    lost, kinds = [], collections.Counter()
    for e, ce, (on, _, hn), (oc, kc, hc) in zip(trap, ctrap, rn, rc):
        for lab, a, b in zip(e["labels"], hn, hc):
            if a and not b:
                s, t = max(0, lab["start"] - 1), min(len(on), lab["end"] + 1)
                rules = sorted({r.split(" (")[0] for o in on[s:t] for r in o["reasons"]})
                acts = [(x.get("kind"), x.get("sel"), y.get("sel"), kc[i]) for i, (x, y) in
                        enumerate(zip(e["log"], ce["log"])) if lab["start"] <= i < lab["end"] and x.get("kind") in ("click", "type")]
                lost.append({"session": e["idx"], "fault": lab["type"], "rules_by_name": rules,
                             "stuck_actions(kind,name,cell,[cell has destination, cell has typical effect])": acts[:8]})
                kinds[(lab["type"], ", ".join(rules))] += 1
    lines = [f"# Caught by name, missed by position: {name} (run 103)", "",
             f"Rule-4 buttons by name {len(dn.dest_known)}, by cell {len(dc.dest_known)}; rule-2 buttons by name "
             f"{sum(bool(v) for v in dn.button_typical.values())}, by cell {sum(bool(v) for v in dc.button_typical.values())}.", "",
             "| fault | rules that fired by name | labels |", "|---|---|---|"]
    lines += [f"| {f} | {r} | {n} |" for (f, r), n in sorted(kinds.items())]
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "cell_lost.md").write_text("\n".join(lines) + "\n")
    (o / "cell_lost.json").write_text(json.dumps(lost, indent=1, default=str))
    print("\n".join(lines))
    for x in lost:
        print(x)


if __name__ == "__main__":
    main(*sys.argv[1:])
