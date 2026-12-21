"""Run 94 measurement: how firm is dest_selfcheck's 10% line? Warm-up self-check share (learn destinations on the first
half of the warm-up sessions, score the second half; run 93) for warm-ups of N = 20, 30, 40 normal sessions (the first
N of each recording). One recording loaded at a time (memory).
Run 95: also the averaged share: clicks pooled over four splits (learn first half / score second, the reverse, learn
even sessions / score odd, the reverse), columns "avg".

    PYTHONPATH=.:agentsim python agentsim/selfcheck_size.py OUT_DIR [--thirds] "name=NPZ_DIR:RAW_DIR" ...
--thirds (run 96): only the share when destinations are learned on the first third of the first N sessions and judged
on the last third (middle skipped), N = 30 and 40; written to selfcheck_thirds.md/json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from fine_change import FRAMES, load
from stuck_detector import StuckDetector

SIZES = (20, 30, 40)


def split_share(learn, score):
    """Clicks and misses when destinations are learned on `learn` and judged on `score` (as dest_selfcheck)."""
    sub = StuckDetector(dest_selfcheck=False)
    sub.warm_up(learn)
    n = m = 0
    for frames, actions in score:
        sub.reset()
        for f, a in zip(frames, actions):
            out = sub.update(f, a)
            if a.get("kind") == "click" and sub.dest_known.get(a.get("sel")) is not None and \
                    not [r for r in out["reasons"] if "lead anywhere" not in r]:
                n += 1
                m += sub.miss[-1] is not None
    return m, n


def avg_share(sessions):
    h = len(sessions) // 2
    splits = [(sessions[:h], sessions[h:]), (sessions[h:], sessions[:h]), (sessions[0::2], sessions[1::2]),
              (sessions[1::2], sessions[0::2])]
    mn = [split_share(a, b) for a, b in splits]
    return sum(m for m, _ in mn) / max(1, sum(n for _, n in mn))


def thirds(out_dir, specs):
    res, sizes = {}, (30, 40)
    lines = ["# Warm-up self-check share, first third vs last third (run 96)", "",
             "| recording | " + " | ".join(f"thirds N = {n}" for n in sizes) + " |", "|---|" + "---|" * len(sizes)]
    for spec in specs:
        name, paths = spec.split("=", 1)
        clean = [(e[FRAMES], e["log"]) for e in load(*paths.split(":")) if e["trap"] == "none"]
        res[name] = {}
        for n in sizes:
            k = n // 3
            m, c = split_share(clean[:k], clean[n - k:n])
            res[name][n] = m / c if c else 0.0
        lines.append(f"| {name} | " + " | ".join(f"{100 * res[name][n]:.1f}%" for n in sizes) + " |")
        del clean
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "selfcheck_thirds.md").write_text("\n".join(lines) + "\n")
    (out / "selfcheck_thirds.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


def main(out_dir, *specs):
    if specs and specs[0] == "--thirds":
        return thirds(out_dir, specs[1:])
    res = {}
    lines = ["# Warm-up self-check share by warm-up size (run 94)", "",
             "| recording | " + " | ".join(f"N = {n}" for n in SIZES) + " | " + " | ".join(f"avg N = {n}" for n in SIZES) +
             " |", "|---|" + "---|" * 2 * len(SIZES)]
    for spec in specs:
        name, paths = spec.split("=", 1)
        clean = [e for e in load(*paths.split(":")) if e["trap"] == "none"]
        res[name] = {}
        for n in SIZES:
            d = StuckDetector()
            d.warm_up((e[FRAMES], e["log"]) for e in clean[:n])
            res[name][n] = d.selfcheck_share
            res[name][f"avg{n}"] = avg_share([(e[FRAMES], e["log"]) for e in clean[:n]])
        lines.append(f"| {name} | " + " | ".join(f"{100 * res[name][n]:.1f}%" for n in SIZES) + " | " +
                     " | ".join(f"{100 * res[name][f'avg{n}']:.1f}%" for n in SIZES) + " |")
        del clean
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "selfcheck_size.md").write_text("\n".join(lines) + "\n")
    (out / "selfcheck_size.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
