"""Run 58 diagnosis (goal_nav: offset in the stuck window of the first address-bar visit to a URL other than the start
page and the three plain table pages, i.e. the goal URL; there the dead-clicks fault no longer blocks the task).

Run 58 diagnosis: why are dead-button sessions missed on the real app?

For every dead_clicks session, run the shipped detector (default settings, warm-up = first 30 normal sessions, as in
intent_score.py) and summarise what happened inside the labelled stuck window: what the agent did, and how close each
rule came to firing. Also counts, on normal sessions, alarms from rule I1 with the default word-overlap match vs exact
match (does "open the products page" == "open the orders page" cause alarms?).

    PYTHONPATH=.:agentsim python agentsim/dead_miss.py OUT_DIR [--fault=blocking_modal] "name=NPZ_DIR:RAW_DIR" ...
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
from stuck_detector import SETTINGS, StuckDetector, key

OTHERS = {"/", "/data/staff", "/data/products", "/data/orders"}   # the stuck agent's non-goal address-bar targets
FIELDS = ["goal_nav", "caught_before_goal_nav", "steps", "clicks", "clicks_known", "clicks_low_effect", "waits_scrolls", "typing", "navigate", "distinct_buttons",
          "max_unchanged_run", "max_bad_clicks", "max_same_action", "max_intent_run", "K"]


def trace(det, e):
    det.reset()
    rows = []
    for f, a in zip(e[FRAMES], e["log"]):
        out = det.update(f, a)
        ks = list(det.keys)
        k = ks[-1]
        rows.append({"goal_nav": a.get("kind") == "navigate" and a.get("val") not in OTHERS, "alarm": out["alarm"], "reasons": out["reasons"], "kind": a.get("kind"), "sel": a.get("sel"),
                     "known": a.get("kind") == "click" and det.button_typical.get(a.get("sel")) is not None,
                     "bad": bool(det.bad[-1]), "run": det.run, "nbad": int(sum(det.bad)),
                     "same_action": ks[-SETTINGS["rep_w"]:].count(k), "intent_run": det.intent_run})
    return rows


def summarise(rows, lab, K):
    w = rows[lab["start"]:lab["end"]]
    kinds = collections.Counter(r["kind"] for r in w)
    g = next((i for i, r in enumerate(w) if r["goal_nav"]), None)   # first address-bar visit to a goal-like URL (a lower bound)
    return {"goal_nav": g, "caught_before_goal_nav": any(r["alarm"] for r in w[:g]) if g is not None else None,"steps": len(w), "clicks": kinds["click"], "clicks_known": sum(r["known"] for r in w),
            "clicks_low_effect": sum(r["bad"] for r in w), "waits_scrolls": kinds["wait"] + kinds["scroll"],
            "typing": kinds["type"] + kinds["select"], "navigate": kinds["navigate"],
            "distinct_buttons": len({r["sel"] for r in w if r["kind"] == "click"}),
            "max_unchanged_run": max(r["run"] for r in w), "max_bad_clicks": max(r["nbad"] for r in w),
            "max_same_action": max(r["same_action"] for r in w), "max_intent_run": max(r["intent_run"] for r in w), "K": K}


def main(out_dir, *specs):
    fault = "dead_clicks"   # run 61: --fault=NAME as first spec looks at another fault (same table)
    if specs and specs[0].startswith("--fault="):
        fault, specs = specs[0].split("=", 1)[1], specs[1:]
    title = "dead-button" if fault == "dead_clicks" else fault
    res, lines = {}, [f"# Why {title} sessions are missed (run {58 if fault == 'dead_clicks' else 61})", ""]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        det = StuckDetector()
        det.warm_up((e[FRAMES], e["log"]) for e in warm)
        dead = [e for e in trap if e["trap"] == fault]
        traces = [trace(det, e) for e in dead]
        hits = per_session([runs_to_events(np.array([r["alarm"] for r in t])) for t in traces], dead)
        groups = {"missed": [], "caught": []}
        for e, t, h in zip(dead, traces, hits):
            for lab in e["labels"]:
                groups["caught" if h[2] else "missed"].append(summarise(t, lab, det.intent_K))
        res[name] = {g: {"n": len(v), "mean": {f: float(np.mean([x[f] for x in v if x[f] is not None])) if any(x[f] is not None for x in v) else None
                                               for f in FIELDS}, "sessions": v} for g, v in groups.items()}
        # I1 alarms on normal test sessions: default (word overlap) vs exact matching
        i1 = {}
        for m in ("jaccard", "exact"):
            d = StuckDetector(intent_match=m)
            d.warm_up((e[FRAMES], e["log"]) for e in warm)
            n = 0
            for e in clean:
                t = trace(d, e)
                n += len(runs_to_events(np.array(["same goal for many steps" in r["reasons"] for r in t])))
            i1[m] = {"K": d.intent_K, "i1_alarm_events_on_normal": n}
        res[name]["i1_on_normal"] = i1
        lines += [f"## {name}", "", f"Rule I1 alarm events on {len(clean)} normal test sessions: word overlap "
                  f"{i1['jaccard']['i1_alarm_events_on_normal']} (K={i1['jaccard']['K']}), exact "
                  f"{i1['exact']['i1_alarm_events_on_normal']} (K={i1['exact']['K']})", "",
                  "| group | n | " + " | ".join(FIELDS) + " |", "|" + "---|" * (len(FIELDS) + 2)]
        for g in ("missed", "caught"):
            x = res[name][g]
            lines.append(f"| {g} | {x['n']} | " + " | ".join("-" if x["mean"][f] is None else f"{x['mean'][f]:.1f}" for f in FIELDS) + " |")
        lines += ["", "Missed sessions, one per row:", "", "| " + " | ".join(FIELDS) + " |", "|" + "---|" * len(FIELDS)]
        for x in res[name]["missed"]["sessions"]:
            lines.append("| " + " | ".join(str(x[f]) for f in FIELDS) + " |")
        lines.append("")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    stem = "dead_miss" if fault == "dead_clicks" else f"miss_{fault}"
    (out / f"{stem}.md").write_text("\n".join(lines) + "\n")
    (out / f"{stem}.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
