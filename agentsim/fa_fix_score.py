"""Run 67 (run 68 adds the dest_online row): test the pre-registered false-alarm fixes (settings dest_consistent and repeat_learned; BACKLOG item 5 written
in run 66). Variants: the shipped default; each fix; both. Warm-up = first 30 normal sessions; test = the other 90 normal
sessions + all labelled trap sessions (as intent_score.py / nav_dest_score.py).

Usage: PYTHONPATH=.:agentsim python agentsim/fa_fix_score.py OUT_DIR [--only=default,look_guard] "name=npz:raw" [...]
(--only, run 76: score just these variants; "default" must be first)
"""
from __future__ import annotations

import collections
import json
import os
import sys
from pathlib import Path

import numpy as np

from big_test_b import per_session
from circles import boot_all
from common import evaluate, runs_to_events
from fine_change import FRAMES, load
from stuck_detector import StuckDetector

VARIANTS = {"default": {}, "dest_consistent": {"dest_consistent": True}, "repeat_learned": {"repeat_learned": True},
            "both": {"dest_consistent": True, "repeat_learned": True},
            "dest_online": {"dest_online": True},   # run 68 row
            "look_guard": {"look_guard": True},     # run 76 row
            "look_session": {"look_session": True},  # run 77 row
            "look_layout": {"look_layout": True},    # run 79 row
            "pause_grace": {"pause_grace": True},    # run 84 row
            "start_grace": {"start_grace": True},    # run 85 row
            "click_shift": {"click_shift": True},    # run 88 row
            "dest_confirm": {"dest_confirm": True},    # run 91 row
            "dest_selfcheck": {"dest_selfcheck": True},    # run 93 row
            "selfcheck_full_T": {"selfcheck_full_T": True},    # run 102 row
            "selfcheck_buttons": {"selfcheck_buttons": True},    # run 102 row 2
            "unknown_typ": {"unknown_typ": True},    # run 112 row
            "quiet_keys": {"quiet_keys": True},    # run 114 row
            "osc_learned": {"osc_learned": True},    # run 115 row
            "same_return": {"same_return": True},    # run 118 row
            "typing_judged": {"typing_judged": True},    # run 121 row
            "return_fallback": {"return_fallback": True},    # run 122 row
            "dest_gate": {"dest_gate": True},    # run 127 row
            "dest_gate_on": {"dest_gate": True, "dest_selfcheck": False},    # run 127 row
            "gate_clean": {"dest_gate": True, "gate_clean": True},    # run 127 variant row
            "gate_quiet": {"dest_gate": True, "gate_clean": True, "gate_quiet": True},    # run 128 variant row
            "gate_on_all": {"dest_selfcheck": False},    # run 130 row (gate on by default since run 128)
            "no_gate": {"dest_gate": False},    # run 131 row: settings before run 128
            "run121": {"return_fallback": False},    # run 123: settings before run 122
            "run111": {"unknown_typ": False, "quiet_keys": False, "same_return": False, "return_fallback": False}}    # run 119: settings before runs 112-118


def score(eps):
    clean_all = [e for e in eps if e["trap"] == "none"]
    warm, clean = clean_all[:30], clean_all[30:]
    trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
    res, evs = {}, {}
    for v, kw in VARIANTS.items():
        det = StuckDetector(**kw)
        det.warm_up((e[FRAMES], e["log"]) for e in warm)

        def run(e):
            det.reset()
            return runs_to_events(np.array([det.update(f, a)["alarm"] for f, a in zip(e[FRAMES], e["log"])]))
        if os.environ.get("STREAM") == "1":   # run 127: one detector, sessions in a fixed time order (normal/fault alternating)
            order = [x for pair in zip(clean, trap) for x in pair] + clean[len(trap):] + trap[len(clean):]
            got = {id(e): run(e) for e in order}
            et, ec = [got[id(e)] for e in trap], [got[id(e)] for e in clean]
        else:
            et, ec = [run(e) for e in trap], [run(e) for e in clean]
        r = evaluate(et, trap, ec, clean)
        per = collections.defaultdict(lambda: [0, 0])
        for e, h in zip(trap, per_session(et, trap)):
            per[e["trap"]][0] += h[2]
            per[e["trap"]][1] += h[1]
        res[v] = {"recall_all": r["recall_all"], "precision": r["precision"], "false_alarms_per_100_steps": r["false_alarms_per_100_steps"],
                  "median_delay_steps": r["median_delay_steps"], "per_trap": {t: a / b for t, (a, b) in sorted(per.items())},
                  "buttons_rule4": len(det.dest_known), "repeat_exempt": sorted(map(str, det.repeat_exempt))}
        evs[v] = (et, ec)
    a = evs["default"]
    for v in list(VARIANTS)[1:]:
        b = evs[v]
        res[f"ci95_{v}_minus_default"] = boot_all(per_session(a[0], trap), [len(x) for x in a[1]],
                                                  per_session(b[0], trap), [len(x) for x in b[1]], len(clean[0]["actions"]))
    return res


def main(out_dir, *specs):
    global VARIANTS
    if specs and specs[0].startswith("--only="):
        VARIANTS = {k: VARIANTS[k] for k in specs[0][7:].split(",")}
        specs = specs[1:]
    out, lines = {}, ["# False-alarm fixes dest_consistent and repeat_learned (run 67)", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        res = out[name] = score(load(*paths.split(":")))
        faults = list(res["default"]["per_trap"])
        lines += [f"## {name}", "", "| Detector | " + " | ".join(faults) +
                  " | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |",
                  "|" + "---|" * (len(faults) + 7)]
        for v in VARIANTS:
            x = res[v]
            lines.append(f"| {v} | " + " | ".join(f"{100 * x['per_trap'][t]:.0f}%" for t in faults) +
                         f" | **{100 * x['recall_all']:.0f}%** | {100 * x['precision']:.0f}% | {x['false_alarms_per_100_steps']:.2f} | "
                         f"{x['median_delay_steps']:.0f} | {x['buttons_rule4']} | {len(x['repeat_exempt'])} |")
        lines.append("")
        for v in list(VARIANTS)[1:]:
            c = res[f"ci95_{v}_minus_default"]
            lines.append(f"* {v} minus default, 95%: all-fault recall {100 * c['diff_all'][0]:.0f} to {100 * c['diff_all'][1]:.0f} points; "
                         f"false alarms {c['diff_fa'][0]:.2f} to {c['diff_fa'][1]:.2f} per 100 steps")
        if "repeat_learned" in res:
            lines.append(f"* exempt keys (repeat_learned): {', '.join(res['repeat_learned']['repeat_exempt']) or 'none'}")
        lines.append("")
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "fa_fix_score.md").write_text("\n".join(lines) + "\n")
    (o / "fa_fix_score.json").write_text(json.dumps(out, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
