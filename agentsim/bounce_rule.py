"""Backlog item: a simple rule for "bounce back" (the page quietly returns to an earlier state after a click).

Rule: a click at step t "returns" if the screen after it is close to a screen from 2..J steps earlier (average-hash
distance <= h bits; optionally only if the screen also changed from the step before, i.e. something happened). Alarm
when >= k returns happen within the last W steps.

Selection rule, fixed in advance, scripted site A only (v3 clean_test / trap_test): highest bounce_back recall with
false alarms on A <= 0.25 per 100 steps (ties: higher overall recall, then fewer false alarms). The chosen rule is then
added (OR) to the three-rule detector of combo3.py and tested once on site-B recordings, mainly the reader set with
correct labels (brzf).

Usage: PYTHONPATH=.:agentsim python agentsim/bounce_rule.py runs/agent_npz_v3 runs/agent_raw_v3 reports/agent-bounce-rule \
           "name=npz:raw[:warm_npz:warm_raw]" ...
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

from baselines import ahash, hash_mask, repeat_mask
from big_test_b import boot, per_session
from common import evaluate, load_range, load_split, runs_to_events, table
from effect_rule2 import DEFAULT, button_stats, mask as button_mask

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
BUDGET = 0.25


def bounce_mask(ep, h, J, k, w, need_change):
    b = ahash(ep["frames"])
    T = len(b)
    ret = np.zeros(T, bool)
    for t in range(2, T):
        if t >= len(ep["log"]) or ep["log"][t].get("kind") != "click":
            continue
        if need_change and (b[t] != b[t - 1]).sum() <= h:
            continue
        ret[t] = any((b[t] != b[t - j]).sum() <= h for j in range(2, min(J, t) + 1))
    m = np.zeros(T, bool)
    for t in range(T):
        m[t] = ret[max(0, t - w + 1): t + 1].sum() >= k
    return m


def ev(f, trap, clean):
    et, ec = [runs_to_events(f(e)) for e in trap], [runs_to_events(f(e)) for e in clean]
    return evaluate(et, trap, ec, clean), et, ec


def main(a_npz, a_raw, out_dir, *specs):
    clean_a, trap_a = load_split(a_npz, a_raw, "clean_test"), load_split(a_npz, a_raw, "trap_test")
    grid = {}
    for h, J, k, w, nc in itertools.product((2, 4, 8), (4, 8), (1, 2), (6, 10), (True, False)):
        p = {"h": h, "J": J, "k": k, "w": w, "need_change": nc}
        grid[json.dumps(p)] = (p, ev(lambda e, p=p: bounce_mask(e, p["h"], p["J"], p["k"], p["w"], p["need_change"]), trap_a, clean_a)[0])
    ok = {k_: v for k_, v in grid.items() if v[1]["false_alarms_per_100_steps"] <= BUDGET}
    best = max(ok, key=lambda k_: (ok[k_][1]["recall"]["bounce_back"], ok[k_][1]["recall_all"], -ok[k_][1]["false_alarms_per_100_steps"]))
    p = ok[best][0]
    bounce = lambda e: bounce_mask(e, p["h"], p["J"], p["k"], p["w"], p["need_change"])  # noqa: E731

    rows, cis = {f"Site A (selection): bounce rule {best}": ok[best][1]}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        q = paths.split(":")
        eps = load_range(q[0], q[1], range(len(list(Path(q[0]).glob("ep_*.npz")))))
        clean = [e for e in eps if e["trap"] == "none"]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        if len(q) == 4:
            warm = load_range(q[2], q[3], range(0, 30))
        else:
            warm, clean = clean[:30], clean[30:]
        st = button_stats(warm, "all")
        three = lambda e, st=st: button_mask(e, st, "all", R, K, W) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4)  # noqa: E731
        evs = {}
        for dn, f in {"bounce rule alone": bounce, "all three": three,
                      "all three + bounce rule": lambda e, three=three: three(e) | bounce(e)}.items():
            rows[f"{name}: {dn}"], et, ec = ev(f, trap, clean)
            evs[dn] = (et, ec)
        a, b_ = "all three", "all three + bounce rule"
        cis[name] = boot(per_session(evs[a][0], trap), [len(x) for x in evs[a][1]],
                         per_session(evs[b_][0], trap), [len(x) for x in evs[b_][1]], len(clean[0]["actions"]))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda x: f"{100 * x[0]:.0f} to {100 * x[1]:.0f}"  # noqa: E731
    fa = lambda x: f"{x[0]:.2f} to {x[1]:.2f}"  # noqa: E731
    txt = ["# A rule for 'bounce back' (screen returns to an earlier state after a click)", "",
           f"Chosen on scripted site A: {best} ({len(grid)} candidates, {len(ok)} within {BUDGET} false alarms per 100 steps on A).", "",
           table(rows), "", "## 95% intervals: all three + bounce rule minus all three", ""]
    txt += [f"* {n}: hard-case recall {pct(c['diff_hard'])} points; false alarms {fa(c['diff_fa'])} per 100 steps" for n, c in cis.items()]
    txt += ["", "## All candidates on site A", "", table({k_: v[1] for k_, v in grid.items()})]
    (out / "bounce_rule.md").write_text("\n".join(txt) + "\n")
    (out / "bounce_rule.json").write_text(json.dumps({"chosen": best, "rows": rows, "ci95": cis,
                                                      "grid_site_a": {k_: v[1] for k_, v in grid.items()}}, indent=1, default=float))
    print("\n".join(txt[: txt.index("## All candidates on site A")]))


if __name__ == "__main__":
    main(*sys.argv[1:4], *sys.argv[4:])
