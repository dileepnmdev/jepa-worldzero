"""Run 39 confirmation: V2 ("2 misses on the same button") was picked after seeing dest_fa.py's results, so it is checked here
on 7 recordings NOT used in that comparison (reader agents br, brz, brz10, brz25, s2rzf; "varied" agents bw, bz), against
the plain rule V0, each OR'd with the three rules, with a paired bootstrap. Decision rule written before running: adopt V2 if,
pooled over these recordings, its false alarms are lower and its hard-case recall is not lower by more than 3 points.

Usage: PYTHONPATH=.:agentsim python agentsim/dest_fa_confirm.py reports/agent-dest-fa-confirm "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from baselines import hash_mask, repeat_mask
from big_test_b import boot, per_session
from common import evaluate, load_range, runs_to_events, table
from dest_fa import VARIANTS, build, mask
from effect_rule2 import DEFAULT, button_stats, mask as button_mask

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]


def main(out_dir, *specs):
    rows, cis, pooled = {}, {}, {"V0": [0, 0, 0, 0], "V2": [0, 0, 0, 0]}  # hard caught, hard total, alarms, clean steps
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        st = button_stats(warm, "all")
        evs = {}
        for key, vn in (("V0", "V0 plain"), ("V2", "V2 same button")):
            pct, sb, kp = VARIANTS[vn]
            known, T = build(warm, pct)
            allk = np.concatenate(list(known.values()))
            f = lambda e: button_mask(e, st, "all", R, K, W) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4) | mask(e, known, T, sb, kp, allk)  # noqa: E731
            et, ec = [runs_to_events(f(e)) for e in trap], [runs_to_events(f(e)) for e in clean]
            r = evaluate(et, trap, ec, clean)
            rows[f"{name}: three rules + {vn}"] = r
            evs[key] = (et, ec)
            ps = [x for x in per_session(et, trap) if x[0]]
            pooled[key][0] += sum(x[2] for x in ps)
            pooled[key][1] += sum(x[1] for x in ps)
            pooled[key][2] += sum(len(x) for x in ec)
            pooled[key][3] += sum(len(e["actions"]) for e in clean)
        cis[name] = boot(per_session(evs["V0"][0], trap), [len(x) for x in evs["V0"][1]],
                         per_session(evs["V2"][0], trap), [len(x) for x in evs["V2"][1]], len(clean[0]["actions"]))
        print(name, flush=True)
    summ = {k: {"hard_recall": v[0] / v[1], "fa_per_100": 100 * v[2] / v[3]} for k, v in pooled.items()}
    adopt = summ["V2"]["fa_per_100"] < summ["V0"]["fa_per_100"] and summ["V2"]["hard_recall"] >= summ["V0"]["hard_recall"] - 0.03
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda x: f"{100 * x[0]:.0f} to {100 * x[1]:.0f}"  # noqa: E731
    fa = lambda x: f"{x[0]:.2f} to {x[1]:.2f}"  # noqa: E731
    txt = ["# Confirmation of V2 (same button) on unused recordings", "", table(rows), "", "## 95% intervals, V2 minus V0 (both with three rules)", ""]
    txt += [f"* {n}: hard-case recall {pct(c['diff_hard'])} points; false alarms {fa(c['diff_fa'])} per 100 steps" for n, c in cis.items()]
    txt += ["", f"Pooled: {summ}", f"Decision (written before running): adopt V2 = {adopt}"]
    (out / "confirm.md").write_text("\n".join(txt) + "\n")
    (out / "confirm.json").write_text(json.dumps({"rows": rows, "ci95": cis, "pooled": summ, "adopt": adopt}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
