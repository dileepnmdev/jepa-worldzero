"""Run 91: does rule 4's destination check drift over a recording? (Turns run 90's inline checks into a script.)

For one button (default "section"), every successful click: Hamming distance of the screen after the click to the
nearest warm-up destination of that button (warm-up = first 30 normal sessions), and whether rule 4 fired at that step,
grouped by session number (bins of 30) and by normal vs fault session. Also the recording order, if the recorder
stored it (meta "order").

    PYTHONPATH=.:agentsim python agentsim/dest_drift.py OUT_DIR [--button=section] "name=NPZ_DIR:RAW_DIR" ...
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from fine_change import FRAMES, load
from stuck_detector import StuckDetector, ahash, to64


def main(out_dir, *specs):
    button = "section"
    if specs and specs[0].startswith("--button="):
        button, specs = specs[0].split("=", 1)[1], specs[1:]
    res, lines = {}, [f"# Drift of rule 4's destinations for '{button}' clicks (run 91)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        order = json.loads((Path(paths.split(":")[1]) / "ep_0000" / "meta.json").read_text()).get("order", "normal-first")
        clean = [e for e in eps if e["trap"] == "none"]
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in clean[:30])
        K = det.dest_known.get(button)
        b = collections.defaultdict(lambda: {"dist": [], "alarm": 0, "n": 0})
        for e in eps:
            if any(e is w for w in clean[:30]):
                continue
            det.reset()
            for t, (f, a) in enumerate(zip(e[FRAMES], e["log"])):
                o = det.update(f, a)
                if a.get("sel") == button and a.get("progressed"):
                    g = b[("normal" if e["trap"] == "none" else "fault", int(e["idx"]) // 30 * 30)]
                    g["n"] += 1
                    g["alarm"] += any("lead anywhere" in x for x in o["reasons"])
                    if K is not None:
                        g["dist"].append(int((K != ahash(to64(f))).sum(1).min()))
        rows = []
        lines += [f"## {name} (recording order: {order}; dest_T {det.dest_T:g}; warm-up destinations {0 if K is None else len(K)})", "",
                  "| sessions | kind | clicks | rule-4 alarm at click | median distance | share > dest_T |", "|---|---|---|---|---|---|"]
        for (kind, lo), g in sorted(b.items(), key=lambda kv: (kv[0][1], kv[0][0])):
            d = np.array(g["dist"]) if g["dist"] else np.array([np.nan])
            r = {"kind": kind, "from": lo, "clicks": g["n"], "alarms": g["alarm"], "median_dist": float(np.nanmedian(d)),
                 "share_far": float(np.nanmean(d > det.dest_T)) if g["dist"] else None}
            rows.append(r)
            far = "-" if r["share_far"] is None else f"{100 * r['share_far']:.0f}%"
            lines.append(f"| {lo}-{lo + 29} | {kind} | {g['n']} | {g['alarm']} | {r['median_dist']:.0f} | {far} |")
        lines.append("")
        res[name] = {"order": order, "dest_T": det.dest_T, "rows": rows}
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "dest_drift.md").write_text("\n".join(lines) + "\n")
    (out / "dest_drift.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
