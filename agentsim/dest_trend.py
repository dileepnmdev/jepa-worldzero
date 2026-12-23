"""Run 124 (BACKLOG item 11, measurement): does a button's destination keep drifting during the warm-up? For each
recording: default detector warmed up on the first 30 normal sessions (gives dest_T and the buttons rule 4 keeps).
Then, in warm-up order, each click of a kept button is 'new' if its destination hash is more than dest_T from every
destination of that button in EARLIER warm-up sessions. Reported per button: share new in warm-up sessions 10-19 and
20-29 ('late novelty'), and the share of that button's clicks in normal sessions 30-59 that land on an unknown
destination (what rule 4 then sees). Also the self-check share and whether rule 4 stays on.

    PYTHONPATH=.:agentsim python agentsim/dest_trend.py OUT_DIR "name=npz:raw" [...]
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from fine_change import FRAMES, load
from stuck_detector import StuckDetector, ahash, to64


def dests(e):
    fr = e[FRAMES]
    return [(a.get("sel"), ahash(to64(fr[t]))) for t, a in enumerate(e["log"])
            if t < len(fr) and a.get("kind") == "click" and a.get("sel")]


def main(out_dir, *specs):
    out, lines = {}, ["# Destination novelty during warm-up, per button (run 124)", "",
                      "| recording | rule 4 on | self-check | dest_T | button | clicks (warm-up) | new in 10-19 | new in 20-29 | "
                      "unknown after warm-up (30-59) |", "|---|---|---|---|---|---|---|---|---|"]
    for spec in specs:
        name, paths = spec.split("=", 1)
        clean = [e for e in load(*paths.split(":")) if e["trap"] == "none"]
        chk = StuckDetector()   # default: self-check share and whether rule 4 stays on
        chk.warm_up((e[FRAMES], e["log"]) for e in clean[:30])
        det = StuckDetector(dest_selfcheck=False)   # same rule 4 learning, never switched off, so every button is listed
        det.warm_up((e[FRAMES], e["log"]) for e in clean[:30])
        T = det.dest_T
        known = getattr(det, "dest_known", {}) or {}
        buttons = sorted(known)
        seen = collections.defaultdict(list)
        new = collections.defaultdict(lambda: {"a": [0, 0], "b": [0, 0]})
        n_warm = collections.Counter()
        for i, e in enumerate(clean[:30]):
            ds = dests(e)
            for sel, h in ds:
                if sel not in buttons:
                    continue
                n_warm[sel] += 1
                part = "a" if 10 <= i < 20 else "b" if i >= 20 else None
                if part:
                    nv = not seen[sel] or int((np.array(seen[sel]) != h).sum(1).min()) > T
                    new[sel][part][0] += int(nv)
                    new[sel][part][1] += 1
            for sel, h in ds:   # add this session's destinations only after judging all of its clicks
                if sel in buttons:
                    seen[sel].append(h)
        after = collections.defaultdict(lambda: [0, 0])
        for e in clean[30:60]:
            for sel, h in dests(e):
                if sel in buttons:
                    after[sel][0] += int(int((known[sel] != h).sum(1).min()) > T)
                    after[sel][1] += 1
        rec = {"rule4_on": bool(chk.destination), "selfcheck_share": chk.selfcheck_share, "dest_T": T,
               "buttons": {}}
        pct = lambda x: f"{100 * x[0] / x[1]:.0f}% of {x[1]}" if x[1] else "-"  # noqa: E731
        for b in buttons:
            r = {"warm_clicks": n_warm[b], "new_10_19": new[b]["a"], "new_20_29": new[b]["b"], "unknown_after": after[b]}
            rec["buttons"][b] = r
            sc = rec["selfcheck_share"]
            lines.append(f"| {name} | {rec['rule4_on']} | {'-' if sc is None else f'{100 * sc:.1f}%'} | {T:.0f} | {b} | "
                         f"{n_warm[b]} | {pct(new[b]['a'])} | {pct(new[b]['b'])} | {pct(after[b])} |")
        out[name] = rec
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "dest_trend.md").write_text("\n".join(lines) + "\n")
    (o / "dest_trend.json").write_text(json.dumps(out, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
