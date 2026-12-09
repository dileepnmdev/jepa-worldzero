"""Backlog item: combine all three simple rules (screen-hash, per-button, action repetition) with an OR.

Fixed settings, nothing tuned: screen-hash h 2, N 3; per-button ratio 0.5, k 2, W 5 (warm-up = 30 normal sessions of the
same recording, or the given warm-up recording); action repetition k 3, W 4 (baselines.py defaults). A stricter repetition
(k 4, W 5) is also shown. Scored on every site-B recording given (scripted robot and reader agent), with a bootstrap of the
three-rule OR minus per-button + screen-hash (paired, as in big_test_b.py).

Usage: PYTHONPATH=.:agentsim python agentsim/combo3.py reports/agent-combo3 "name=npz:raw[:warm_npz:warm_raw]" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from baselines import hash_mask, repeat_mask
from big_test_b import boot, per_session
from common import evaluate, load_range, runs_to_events, table
from effect_rule2 import DEFAULT, button_stats, mask as button_mask

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]


def main(out_dir, *specs):
    rows, cis, summary = {}, {}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        p = paths.split(":")
        eps = load_range(p[0], p[1], range(len(list(Path(p[0]).glob("ep_*.npz")))))
        clean = [e for e in eps if e["trap"] == "none"]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        unlabelled = sum(1 for e in eps if e["trap"] != "none" and not e["labels"])
        if len(p) == 4:
            warm = load_range(p[2], p[3], range(0, 30))
        else:
            warm, clean = clean[:30], clean[30:]
        st = button_stats(warm, "all")
        two = lambda e, st=st: button_mask(e, st, "all", R, K, W) | hash_mask(e, 2, 3)  # noqa: E731
        dets = {"per-button + screen-hash": two,
                "action repetition (k 3, W 4)": lambda e: repeat_mask(e, 3, 4),
                "all three (repetition k 3, W 4)": lambda e, two=two: two(e) | repeat_mask(e, 3, 4),
                "all three (repetition k 4, W 5)": lambda e, two=two: two(e) | repeat_mask(e, 4, 5)}
        evs = {}
        for dn, f in dets.items():
            et, ec = [runs_to_events(f(e)) for e in trap], [runs_to_events(f(e)) for e in clean]
            rows[f"{name}: {dn}"] = res = evaluate(et, trap, ec, clean)
            evs[dn] = (et, ec)
            summary.setdefault(name, {})[dn] = [round(100 * res["recall_hard"]), round(res["false_alarms_per_100_steps"], 2)]
        summary[name]["unlabelled trap sessions left out"] = unlabelled
        a, b = "per-button + screen-hash", "all three (repetition k 3, W 4)"
        cis[name] = boot(per_session(evs[a][0], trap), [len(x) for x in evs[a][1]],
                         per_session(evs[b][0], trap), [len(x) for x in evs[b][1]], len(clean[0]["actions"]))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda x: f"{100 * x[0]:.0f} to {100 * x[1]:.0f}"  # noqa: E731
    fa = lambda x: f"{x[0]:.2f} to {x[1]:.2f}"  # noqa: E731
    txt = ["# All three simple rules combined (fixed settings), site B recordings", "",
           "Trap sessions without any stuck label are left out (see the summary).", "", table(rows), "",
           "## Summary: [hard-case recall %, false alarms per 100 steps]", ""]
    txt += [f"* {n}: {s}" for n, s in summary.items()]
    txt += ["", "## 95% intervals: all three (k 3, W 4) minus per-button + screen-hash", ""]
    txt += [f"* {n}: hard-case recall {pct(c['diff_hard'])} points; false alarms {fa(c['diff_fa'])} per 100 steps" for n, c in cis.items()]
    (out / "combo3.md").write_text("\n".join(txt) + "\n")
    (out / "combo3.json").write_text(json.dumps({"rows": rows, "summary": summary, "ci95": cis}, indent=1, default=float))
    print("\n".join(txt[txt.index("## Summary: [hard-case recall %, false alarms per 100 steps]"):]))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
