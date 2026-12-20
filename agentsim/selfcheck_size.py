"""Run 94 measurement: how firm is dest_selfcheck's 10% line? Warm-up self-check share (learn destinations on the first
half of the warm-up sessions, score the second half; run 93) for warm-ups of N = 20, 30, 40 normal sessions (the first
N of each recording). One recording loaded at a time (memory).

    PYTHONPATH=.:agentsim python agentsim/selfcheck_size.py OUT_DIR "name=NPZ_DIR:RAW_DIR" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from fine_change import FRAMES, load
from stuck_detector import StuckDetector

SIZES = (20, 30, 40)


def main(out_dir, *specs):
    res = {}
    lines = ["# Warm-up self-check share by warm-up size (run 94)", "",
             "| recording | " + " | ".join(f"N = {n}" for n in SIZES) + " |", "|---|" + "---|" * len(SIZES)]
    for spec in specs:
        name, paths = spec.split("=", 1)
        clean = [e for e in load(*paths.split(":")) if e["trap"] == "none"]
        res[name] = {}
        for n in SIZES:
            d = StuckDetector()
            d.warm_up((e[FRAMES], e["log"]) for e in clean[:n])
            res[name][n] = d.selfcheck_share
        lines.append(f"| {name} | " + " | ".join(f"{100 * res[name][n]:.1f}%" for n in SIZES) + " |")
        del clean
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "selfcheck_size.md").write_text("\n".join(lines) + "\n")
    (out / "selfcheck_size.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
