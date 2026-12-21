"""Run 102 (BACKLOG item 0): why does Wagtail seed 94 pass the run-93 warm-up self-check? For each recording, compare the
self-check's view (rule 4 learned on warm-up sessions 0-14, scored on 15-29) with what happens after warm-up (rule 4
learned on 0-29, scored on normal sessions 30-59): threshold dest_T, number of buttons, and the share of known-button
clicks (no other rule firing) that land on an unknown destination, per button.

    PYTHONPATH=.:agentsim python agentsim/selfcheck_why.py OUT_DIR "name=npz:raw" [...]
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

from fine_change import FRAMES, load
from stuck_detector import StuckDetector


def share(learn, score):
    det = StuckDetector(destination=True, dest_selfcheck=False)
    det.warm_up([(e[FRAMES], e["log"]) for e in learn])
    per = collections.defaultdict(lambda: [0, 0])
    for e in score:
        det.reset()
        for f, a in zip(e[FRAMES], e["log"]):
            out = det.update(f, a)
            b = a.get("sel")
            if a.get("kind") == "click" and det.dest_known.get(b) is not None and \
                    not [r for r in out["reasons"] if "lead anywhere" not in r]:
                per[b][0] += 1
                per[b][1] += det.miss[-1] is not None
    n, m = sum(v[0] for v in per.values()), sum(v[1] for v in per.values())
    return {"dest_T": det.dest_T, "buttons": len(det.dest_known), "share": m / n if n else 0.0, "clicks": n,
            "per_button": {b: f"{v[1]}/{v[0]}" for b, v in sorted(per.items())}}


def main(out_dir, *specs):
    out, lines = {}, ["# Why the warm-up self-check passes or trips (run 102)", "",
                      "| recording | view | dest_T | buttons | share unknown | per button (unknown/clicks) |", "|---|---|---|---|---|---|"]
    for spec in specs:
        name, paths = spec.split("=", 1)
        clean = [e for e in load(*paths.split(":")) if e["trap"] == "none"]
        r = {"self-check (learn 0-14, score 15-29)": share(clean[:15], clean[15:30]),
             "after warm-up (learn 0-29, score 30-59)": share(clean[:30], clean[30:60]),
             "learn 0-14, score 30-59": share(clean[:15], clean[30:60])}
        out[name] = r
        for k, x in r.items():
            lines.append(f"| {name} | {k} | {x['dest_T']:.0f} | {x['buttons']} | {100 * x['share']:.1f}% ({x['clicks']}) | "
                         + ", ".join(f"{b} {v}" for b, v in x["per_button"].items()) + " |")
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "selfcheck_why.md").write_text("\n".join(lines) + "\n")
    (o / "selfcheck_why.json").write_text(json.dumps(out, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
