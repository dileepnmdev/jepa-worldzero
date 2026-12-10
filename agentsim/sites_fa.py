"""Backlog item: why do the false alarms of the simple rules differ so much between sites (C 0.06 vs E 1.08 per 100 steps)?

For each reader recording given (warm-up = first 30 normal sessions, test = the other 90 normal sessions, as in combo3.py):
  * false alarms of each rule on its own (screen-hash; per-button-only = per-button and not screen-hash; repetition-only),
    with the cause labels and pages of false_alarms.py;
  * how "lively" the site is in normal use: share of steps whose screen counts as unchanged for screen-hash (<= 2 bits),
    share of steps changing < 5% of the screen, and per-button typical click effects from the warm-up.

Usage: PYTHONPATH=.:agentsim python agentsim/sites_fa.py reports/agent-sites-fa "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

from baselines import ahash, hash_mask, repeat_mask
from common import load_range, runs_to_events
from effect_rule2 import DEFAULT, button_stats, effects, mask as button_mask
from false_alarms import cause, page

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]


def main(out_dir, *specs):
    res = {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        st = button_stats(warm, "all")
        rules = {"screen-hash": lambda e: hash_mask(e, 2, 3),
                 "per-button only": lambda e: button_mask(e, st, "all", R, K, W) & ~hash_mask(e, 2, 3),
                 "repetition only": lambda e: repeat_mask(e, 3, 4) & ~hash_mask(e, 2, 3) & ~button_mask(e, st, "all", R, K, W)}
        steps = sum(len(e["actions"]) for e in clean)
        r = {"normal_test_steps": steps}
        for rn, f in rules.items():
            causes, pages, n = Counter(), Counter(), 0
            for e in clean:
                for ev in runs_to_events(f(e)):
                    b, en = ev["start_frame"], ev["end_frame"]
                    causes[cause(e, b, en)] += 1
                    pages[page(e, b)] += 1
                    n += 1
            r[rn] = {"false_alarms": n, "per_100_steps": round(100 * n / steps, 2), "causes": dict(causes.most_common()),
                     "pages": dict(pages.most_common())}
        unchanged, small = [], []
        for e in clean:
            b = ahash(e["frames"])
            unchanged += list((b[1:] != b[:-1]).sum(1) <= 2)
            small += list(effects(e, "all")[1:] < 0.05)
        r["share_steps_screen_unchanged"] = round(float(np.mean(unchanged)), 3)
        r["share_steps_changing_under_5pct"] = round(float(np.mean(small)), 3)
        weak = [effects(e, "all")[t] < R * st[x["sel"]] for e in clean for t, x in enumerate(e["log"])
                if x.get("kind") == "click" and x.get("sel") in st and st[x["sel"]] > 0]
        r["share_normal_clicks_weak"] = round(float(np.mean(weak)), 3)
        r["button_typical_effect"] = {k: round(v, 3) for k, v in sorted(st.items())}
        res[name] = r
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    lines = ["# Why false alarms differ between sites (reader agent, 90 normal sessions each)", ""]
    for n, r in res.items():
        lines += [f"## {n}", "", f"* Screen unchanged (<= 2 hash bits) on {100 * r['share_steps_screen_unchanged']:.0f}% of normal steps; "
                  f"< 5% of the screen changes on {100 * r['share_steps_changing_under_5pct']:.0f}%"]
        for rn in ("screen-hash", "per-button only", "repetition only"):
            x = r[rn]
            lines.append(f"* {rn}: {x['false_alarms']} false alarms ({x['per_100_steps']} per 100 steps); causes {x['causes']}; pages {x['pages']}")
        lines.append(f"* Normal clicks that look 'ineffective' to the per-button rule (< {R} x typical): {100 * r['share_normal_clicks_weak']:.1f}%")
        lines += [f"* Typical click effect per button (warm-up): {r['button_typical_effect']}", ""]
    (out / "sites_fa.md").write_text("\n".join(lines) + "\n")
    (out / "sites_fa.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
