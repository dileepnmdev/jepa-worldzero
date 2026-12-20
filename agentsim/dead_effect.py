"""Run 87 diagnosis: why are dead-button sessions on Datasette missed?

For every click inside a dead_clicks stuck window (missed vs caught sessions) and every click in normal test sessions,
record the click's measured screen change, the button's typical change learned in warm-up and the ratio of the two.
Rule 2 ("clicks did nothing") counts a click as bad when ratio < SETTINGS["ratio"] (0.5) and needs 2 bad clicks among the
last 5 steps. Also: which buttons the dead clicks hit, and whether the button was known from warm-up.

Shipped detector (default settings), warm-up = first 30 normal sessions of each seed (as everywhere).

    PYTHONPATH=.:agentsim python agentsim/dead_effect.py OUT_DIR "name=NPZ_DIR:RAW_DIR" ...
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import numpy as np

from big_test_b import per_session
from common import runs_to_events
from fine_change import FRAMES, load
from stuck_detector import SETTINGS, StuckDetector

BINS = [0, 0.25, 0.5, 1.0, 2.0, np.inf]   # ratio buckets; < 0.5 = counted as "did nothing"


def clicks(det, e, lo=0, hi=None):
    det.reset()
    out, alarms = [], []
    for t, (f, a) in enumerate(zip(e[FRAMES], e["log"])):
        r = det.update(f, a)
        alarms.append(r["alarm"])
        if a.get("kind") == "click" and lo <= t < (hi if hi is not None else 10 ** 9):
            typ = det.last_typ
            out.append({"t": t, "sel": a.get("sel"), "known": bool(typ), "effect": det.last_effect,
                        "typ": typ, "ratio": det.last_effect / typ if typ else None, "bad": bool(det.bad[-1])})
    return out, alarms


def bucket(rs):
    c = collections.Counter()
    for r in rs:
        if r is None:
            c["unknown button"] += 1
        else:
            c[next(f"{BINS[i]}-{BINS[i + 1]}" for i in range(len(BINS) - 1) if r < BINS[i + 1])] += 1
    return c


def main(out_dir, *specs):
    res, lines = {}, ["# Dead-button clicks: measured screen change vs the button's typical change (run 87)", "",
                      f"Rule 2 counts a click as 'did nothing' when ratio < {SETTINGS['ratio']} and needs "
                      f"{SETTINGS['bad_clicks']} such clicks in the last {SETTINGS['click_window']} steps.", ""]
    pooled = collections.defaultdict(list)
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in warm)
        dead = [e for e in eps if e["trap"] == "dead_clicks" and e["labels"]]
        per = {"missed": [], "caught": [], "normal": []}
        sess = []
        for e in dead:
            lab = e["labels"][0]
            cs, al = clicks(det, e, lab["start"], lab["end"])
            hit = per_session([runs_to_events(np.array(al))], [e])[0][2]
            g = "caught" if hit else "missed"
            per[g] += cs
            sess.append({"group": g, "steps": lab["end"] - lab["start"], "clicks": len(cs),
                         "bad": sum(c["bad"] for c in cs), "unknown": sum(not c["known"] for c in cs),
                         "buttons": sorted({c["sel"] for c in cs})})
        for e in clean:
            per["normal"] += clicks(det, e)[0]
        res[name] = {"clicks": per, "sessions": sess}
        for g, v in per.items():
            pooled[g] += v
        pooled["sessions"] += sess
    lines += ["## Pooled over all seeds", "", "| clicks in | n | unknown button | " +
              " | ".join(f"ratio {BINS[i]}-{BINS[i + 1]}" for i in range(len(BINS) - 1)) + " | counted bad |",
              "|" + "---|" * (len(BINS) + 3)]
    for g in ("missed", "caught", "normal"):
        v = pooled[g]
        b = bucket([c["ratio"] for c in v])
        lines.append(f"| {g} {'dead-click windows' if g != 'normal' else 'sessions'} | {len(v)} | {b['unknown button']} | " +
                     " | ".join(str(b[f'{BINS[i]}-{BINS[i + 1]}']) for i in range(len(BINS) - 1)) +
                     f" | {sum(c['bad'] for c in v)} ({100 * np.mean([c['bad'] for c in v]) if v else 0:.0f}%) |")
    ss = pooled["sessions"]
    for g in ("missed", "caught"):
        x = [s for s in ss if s["group"] == g]
        if x:
            lines += ["", f"**{g} sessions ({len(x)})**: mean stuck steps {np.mean([s['steps'] for s in x]):.1f}, clicks "
                      f"{np.mean([s['clicks'] for s in x]):.1f}, counted bad {np.mean([s['bad'] for s in x]):.1f}; with 0 clicks "
                      f"{sum(s['clicks'] == 0 for s in x)}, 1 click {sum(s['clicks'] == 1 for s in x)}, 2+ clicks but <2 bad "
                      f"{sum(s['clicks'] >= 2 and s['bad'] < 2 for s in x)}"]
    bt = collections.Counter(c["sel"] for c in pooled["missed"])
    bb = collections.Counter(c["sel"] for c in pooled["missed"] if not c["bad"])
    lines += ["", "Buttons clicked in missed windows (clicks / not counted bad): " +
              ", ".join(f"{k} {n}/{bb[k]}" for k, n in bt.most_common())]
    nb = collections.defaultdict(list)
    for c in pooled["normal"]:
        if c["ratio"] is not None:
            nb[c["sel"]].append(c["ratio"] < SETTINGS["ratio"])
    lines += ["", "Share of normal clicks counted 'did nothing', per button: " +
              ", ".join(f"{k} {100 * np.mean(v):.0f}% of {len(v)}" for k, v in sorted(nb.items(), key=lambda kv: -len(kv[1])))]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "dead_effect.md").write_text("\n".join(lines) + "\n")
    (out / "dead_effect.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
