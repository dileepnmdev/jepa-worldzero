"""Backlog item: rules that know which actions should not change the screen (chosen on site A, tested on site B).

Run 13 (false_alarms.py) found that most screen-hash false alarms on site B follow actions that are not expected
to change the screen (Escape / Close with nothing open, waiting, scrolling, choosing from a list, typing), and that
many per-button extras are clicks whose effect is smaller than that button's overall typical effect.

Candidates (simple rules; the detector sees the agent's own action log, which a real monitor would too; the
recorder's 'ok' / 'progressed' fields are NOT used):
  * Action-aware screen-hash: a step whose action is in a "quiet" set is either
      - "neutral": it neither extends nor breaks a run of unchanged screens, or
      - "break":   it ends the run (only steps that should change the screen can start a stuck run).
    The alarm fires when >= n non-quiet unchanged steps occur in a row (quiet steps in between are skipped).
    Quiet sets: Q1 = Escape, Close button; Q2 = Q1 + wait, scroll, select; Q3 = Q2 + type.
  * Per-button rule (effect_rule2, ratio 0.5, k 2, W 5) with button statistics either "global" (one typical effect
    per button, as before) or "per-page" (one per (page before the click, button); falls back to global).
  * Combinations: any hash variant (plain or action-aware) OR none / global / per-page per-button.
Selection rule, fixed in advance, site A only (v3: warm-up = calibration sessions 90-119, scored on A's clean and
trap test sessions): highest hard-case recall whose false alarms on A are <= plain screen-hash's on A (ties: more
recall overall, then fewer false alarms). The chosen rule is run once on site B (warm-up b 0-29; b2 = 30 sessions
per trap + 90 normal; b3 = held-out traps), with the bootstrap of big_test_b.py against plain screen-hash.

Usage: PYTHONPATH=.:agentsim python agentsim/action_aware.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b \
           runs/agent_npz_b2 runs/agent_raw_b2 runs/agent_npz_b3 runs/agent_raw_b3 reports/agent-action-aware
"""
from __future__ import annotations

import itertools
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

import common
from baselines import ahash, hash_mask
from big_test_b import boot, per_session
from common import evaluate, load_range, load_split, runs_to_events, table
from effect_rule2 import DEFAULT, button_stats, effects, mask as button_mask

Q1 = {("key", "Escape"), ("click", "#overlay-close")}
Q2 = Q1 | {("wait", None), ("scroll", None), ("select", None)}
Q3 = Q2 | {("type", None)}
QUIET = {"Q1": Q1, "Q2": Q2, "Q3": Q3}


def is_quiet(x: dict, q: set) -> bool:
    k = x.get("kind")
    if k == "key":
        return ("key", x.get("val")) in q
    if k == "click":
        return ("click", x.get("sel")) in q
    return (k, None) in q


def aware_hash(ep: dict, q: set, mode: str, n: int, h: int = 2) -> np.ndarray:
    bits = ahash(ep["frames"])
    T = len(bits)
    same = np.zeros(T, bool)
    same[1:] = (bits[1:] != bits[:-1]).sum(1) <= h
    log = ep["log"]
    mask = np.zeros(T, bool)
    run, start = 0, None
    for t in range(T):
        quiet = t < len(log) and is_quiet(log[t], q)
        if quiet and mode == "neutral" and same[t]:
            continue  # neither extends nor breaks the run
        if quiet or not same[t]:
            run, start = 0, None
            continue
        run += 1
        start = t if start is None else start
        if run >= n:
            mask[start: t + 1] = True
    return mask


def page_before(ep: dict, t: int) -> str:
    for s in range(t - 1, -1, -1):
        url = ep["log"][s].get("url")
        if url:
            return url.split("/")[-1].split("?")[0] or "index.html"
    return "index.html"


def page_stats(warm: list[dict]) -> dict:
    per = defaultdict(list)
    for e in warm:
        eff = effects(e, "all")
        for t, x in enumerate(e["log"]):
            if x.get("kind") == "click" and x.get("sel"):
                per[(page_before(e, t), x["sel"])].append(eff[t])
    return {s: float(np.median(v)) for s, v in per.items() if len(v) >= 3}


def page_button_mask(ep, pstats, gstats, ratio, k, w):
    eff = effects(ep, "all")
    bad = np.zeros(len(eff), bool)
    for t, x in enumerate(ep["log"]):
        s = x.get("sel")
        if x.get("kind") != "click" or not s:
            continue
        typ = pstats.get((page_before(ep, t), s), gstats.get(s))
        if typ:
            bad[t] = eff[t] < ratio * typ
    m = np.zeros(len(bad), bool)
    for t in range(len(bad)):
        m[t] = bad[max(0, t - w + 1): t + 1].sum() >= k
    return m


def hash_variants():
    yield "plain n=3", None
    for qn, mode, n in itertools.product(QUIET, ("neutral", "break"), (2, 3, 4)):
        yield f"aware {qn} {mode} n={n}", (qn, mode, n)


def make(hv, bv, g, p):
    r, k, w = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
    hf = (lambda e: hash_mask(e, 2, 3)) if hv is None else (lambda e: aware_hash(e, QUIET[hv[0]], hv[1], hv[2]))
    if bv == "none":
        return hf
    if bv == "global":
        return lambda e: hf(e) | button_mask(e, g, "all", r, k, w)
    return lambda e: hf(e) | page_button_mask(e, p, g, r, k, w)


def ev(f, trap, clean):
    et, ec = [runs_to_events(f(e)) for e in trap], [runs_to_events(f(e)) for e in clean]
    return evaluate(et, trap, ec, clean), et, ec


def main(a_npz, a_raw, bw_npz, bw_raw, b2_npz, b2_raw, b3_npz, b3_raw, out_dir):
    warm_a, clean_a, trap_a = (load_split(a_npz, a_raw, s) for s in ("calibrate", "clean_test", "trap_test"))
    g_a, p_a = button_stats(warm_a, "all"), page_stats(warm_a)
    hvs = list(hash_variants())
    grid = {}
    for (hn, hv), bv in itertools.product(hvs, ("none", "global", "per-page")):
        grid[f"{hn} + button {bv}"] = (hv, bv, ev(make(hv, bv, g_a, p_a), trap_a, clean_a)[0])
    base_a = grid["plain n=3 + button none"][2]
    limit = base_a["false_alarms_per_100_steps"]
    ok = {k: v for k, v in grid.items() if v[2]["false_alarms_per_100_steps"] <= limit}
    best = max(ok, key=lambda k: (ok[k][2]["recall_hard"], ok[k][2]["recall_all"], -ok[k][2]["false_alarms_per_100_steps"]))
    hv, bv, res_a = grid[best]

    warm_b = load_range(bw_npz, bw_raw, range(0, 30))
    g_b, p_b = button_stats(warm_b, "all"), page_stats(warm_b)
    b2 = load_range(b2_npz, b2_raw, range(len(list(Path(b2_npz).glob("ep_*.npz")))))
    clean_b = [e for e in b2 if e["trap"] == "none"]
    trap_b = [e for e in b2 if e["trap"] != "none"]
    trap_b3 = load_range(b3_npz, b3_raw, range(len(list(Path(b3_npz).glob("ep_*.npz")))))

    plain, run9 = (None, "none"), (None, "global")
    dets = {"screen-hash": plain, "run-9 combination (screen-hash + per-button)": run9, f"chosen on A: {best}": (hv, bv)}
    rows, evs = {}, {}
    for name, (h_, b_) in dets.items():
        rows[f"Site B (30/trap): {name}"], et, ec = ev(make(h_, b_, g_b, p_b), trap_b, clean_b)
        evs[name] = (et, ec)
    steps = len(clean_b[0]["actions"])
    a, c = "screen-hash", f"chosen on A: {best}"
    ci = boot(per_session(evs[a][0], trap_b), [len(x) for x in evs[a][1]],
              per_session(evs[c][0], trap_b), [len(x) for x in evs[c][1]], steps)
    orient = {k: ev(make(v[0], v[1], g_b, p_b), trap_b, clean_b)[0] for k, v in grid.items()
              if v[1] == "none" or k.startswith("plain")}

    saved = common.TRAPS, common.HARD
    common.TRAPS = common.HARD = ["wrong_page", "form_clears", "progress_forever"]
    rows_new = {f"Site B held-out traps: {name}": ev(make(h_, b_, g_b, p_b), trap_b3, clean_b)[0] for name, (h_, b_) in dets.items()}
    new_table = table(rows_new)
    common.TRAPS, common.HARD = saved

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda x: f"{100 * x[0]:.0f}% to {100 * x[1]:.0f}%"  # noqa: E731
    fa = lambda x: f"{x[0]:.2f} to {x[1]:.2f}"  # noqa: E731
    txt = ["# Action-aware rules: chosen on site A, tested once on site B", "",
           f"Selection on site A: highest hard-case recall with false alarms <= plain screen-hash on A ({limit:.2f} per 100 steps). "
           f"{len(grid)} candidates, {len(ok)} within the limit. Chosen: {best} "
           f"(on A: hard {100 * res_a['recall_hard']:.0f}% vs {100 * base_a['recall_hard']:.0f}%, "
           f"false alarms {res_a['false_alarms_per_100_steps']:.2f} vs {limit:.2f}).", "",
           table(rows), "",
           "## 95% intervals, chosen minus screen-hash on B (2,000 bootstrap resamples of sessions)", "",
           f"* Hard-case recall: screen-hash {pct(ci['recall_hard_a'])}, chosen {pct(ci['recall_hard_b'])}, difference {pct(ci['diff_hard'])} points",
           f"* False alarms per 100 steps: screen-hash {fa(ci['fa_a'])}, chosen {fa(ci['fa_b'])}, difference {fa(ci['diff_fa'])}", "",
           "## Held-out traps (columns = the three new traps; 'Hard 3' = all three)", "", new_table, "",
           "## Hash variants on site B (uses B's test data; for orientation only, not for choosing)", "", table(orient), "",
           "## All candidates on site A", "", table({k: v[2] for k, v in grid.items()})]
    (out / "action_aware.md").write_text("\n".join(txt) + "\n")
    (out / "action_aware.json").write_text(json.dumps({"chosen": best, "rows": rows, "ci95": ci, "rows_new_traps": rows_new,
                                                       "orientation_b": orient, "grid_site_a": {k: v[2] for k, v in grid.items()}},
                                                      indent=1, default=float))
    print("\n".join(txt[:15]))
    print(new_table)


if __name__ == "__main__":
    main(*sys.argv[1:10])
