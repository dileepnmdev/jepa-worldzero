"""Run 93 measurement (no detector change): how often does a click land somewhere rule 4 does not know?

Shipped detector, warm-up = first 30 normal sessions. For every session: clicks on buttons rule 4 knows, and how many of
them land on a screen farther than dest_T from every known destination of that button ("miss"), counting only steps
where no other rule fires. Per recording: the share in the last 15 warm-up sessions (scored by a detector warmed up on
the first 15, so the share is out-of-sample), in normal test sessions and in fault sessions; and the largest mean share
over any 10 consecutive sessions in recording order (all sessions, as a running detector would see them).

    PYTHONPATH=.:agentsim python agentsim/miss_share.py OUT_DIR "name=NPZ_DIR:RAW_DIR" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from fine_change import FRAMES, load
from stuck_detector import StuckDetector


def shares(det, e):
    det.reset()
    n = m = 0
    for f, a in zip(e[FRAMES], e["log"]):
        out = det.update(f, a)
        tag = det.miss[-1]
        known = a.get("kind") == "click" and det.dest_known.get(a.get("sel")) is not None
        others = [r for r in out["reasons"] if "lead anywhere" not in r]
        if known and not others:
            n += 1
            m += tag is not None
    return m, n


def main(out_dir, *specs):
    res, lines = {}, ["# Share of clicks landing on an unknown destination (run 93)", "",
                      "| recording | warm-up 16-30 (out of sample) | normal test | fault sessions | worst 10 in a row | order |",
                      "|---|---|---|---|---|---|"]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        order = json.loads((Path(paths.split(":")[1]) / "ep_0000" / "meta.json").read_text()).get("order", "normal-first")
        clean = [e for e in eps if e["trap"] == "none"]
        d15 = StuckDetector()
        d15.warm_up((e[FRAMES], e["log"]) for e in clean[:15])
        w = [shares(d15, e) for e in clean[15:30]]
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in clean[:30])
        warm_ids = {int(e["idx"]) for e in clean[:30]}
        per = {int(e["idx"]): (e["trap"], shares(det, e)) for e in eps if int(e["idx"]) not in warm_ids}
        tot = lambda xs: sum(m for m, _ in xs) / max(1, sum(n for _, n in xs))   # noqa: E731
        normal = [v for t, v in per.values() if t == "none"]
        fault = [v for t, v in per.values() if t != "none"]
        seq = [per[i][1] for i in sorted(per)]
        if order == "interleave":   # recording order: as record_wt.js --order interleave lays the jobs out
            c = sorted(i for i in per if per[i][0] == "none")
            t = sorted(i for i in per if per[i][0] != "none")
            mix = sorted([(k / len(c), i) for k, i in enumerate(c)] + [((k + 0.5) / len(t), i) for k, i in enumerate(t)])
            seq = [per[i][1] for _, i in mix]
        roll = max(tot(seq[k:k + 10]) for k in range(len(seq) - 9))
        r = {"warm_oos": tot(w), "normal": tot(normal), "fault": tot(fault), "worst10": roll, "order": order,
             "normal_sessions": [m / n if n else None for m, n in normal]}
        res[name] = r
        lines.append(f"| {name} | {100 * r['warm_oos']:.1f}% | {100 * r['normal']:.1f}% | {100 * r['fault']:.1f}% | "
                     f"{100 * roll:.1f}% | {order} |")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "miss_share.md").write_text("\n".join(lines) + "\n")
    (out / "miss_share.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
