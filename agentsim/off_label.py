"""Run 90 diagnosis: where do alarms in fault sessions fall when they match no stuck label (low precision)?

Shipped detector, warm-up = first 30 normal sessions (as everywhere). For every alarm event in a labelled fault session
that matches no label (same matching as common.evaluate, tol 1), report its place: before the first label, between
labels, or after the last label (how many steps after the label ended, and how that label ended: goal reached, gave up,
or still stuck at the end), the rules that fired at its first step and the agent's action there.

    PYTHONPATH=.:agentsim python agentsim/off_label.py OUT_DIR "name=NPZ_DIR:RAW_DIR" ...
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from common import match, runs_to_events
from fine_change import FRAMES, load
from stuck_detector import StuckDetector


def main(out_dir, *specs):
    res, lines = {}, ["# Alarms in fault sessions that match no stuck label (run 90)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean_all = [e for e in eps if e["trap"] == "none"]
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in clean_all[:30])
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        rows, n_ev = [], 0
        for e in trap:
            det.reset()
            outs = [det.update(f, a) for f, a in zip(e[FRAMES], e["log"])]
            evs = runs_to_events(np.array([o["alarm"] for o in outs]))
            _, hit = match(evs, e["labels"], 1)
            n_ev += len(evs)
            labs = sorted(e["labels"], key=lambda l: l["start"])
            for ev, h in zip(evs, hit):
                if h:
                    continue
                t = ev["start_frame"]
                before = [l for l in labs if l["end"] <= t]
                if not before:
                    place, gap, how = "before first label", labs[0]["start"] - t, None
                else:
                    l = before[-1]
                    nxt = [x for x in labs if x["start"] > t]
                    place = "between labels" if nxt else "after last label"
                    gap, how = t - l["end"], l.get("ended", "gave up or end")
                a = e["log"][t] if t < len(e["log"]) else {}
                rows.append({"idx": int(e["idx"]), "trap": e["trap"], "place": place, "gap": int(gap), "label_ended": how,
                             "len": ev["end_frame"] - ev["start_frame"], "reasons": outs[t]["reasons"],
                             "kind": a.get("kind"), "sel": a.get("sel"), "intent": a.get("intent")})
        res[name] = {"events": n_ev, "unmatched": rows}
        lines += [f"## {name}", "", f"Alarm events in {len(trap)} fault sessions: {n_ev}; matching no label: {len(rows)}", ""]
        c = collections.Counter((r["place"], r["label_ended"]) for r in rows)
        lines += ["| place | how the label before it ended | events | median steps from label |", "|---|---|---|---|"]
        for (p, h), n in c.most_common():
            g = [r["gap"] for r in rows if r["place"] == p and r["label_ended"] == h]
            lines.append(f"| {p} | {h or '-'} | {n} | {np.median(g):.0f} |")
        lines += ["", "By fault: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(r["trap"] for r in rows).most_common())]
        rs = collections.Counter(x.split(" (")[0] for r in rows for x in r["reasons"])
        lines += ["", "Rules at the first alarm step: " + ", ".join(f"{k} {v}" for k, v in rs.most_common())]
        ks = collections.Counter(f"{r['kind']}:{r['sel']}" for r in rows)
        lines += ["", "Agent action at that step: " + ", ".join(f"{k} {v}" for k, v in ks.most_common(10)), ""]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "off_label.md").write_text("\n".join(lines) + "\n")
    (out / "off_label.json").write_text(json.dumps(res, indent=1, default=str))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
