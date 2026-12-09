"""Backlog item: fewer false alarms for per-button + screen-hash, chosen on site A, tested on site B.

Candidate combinations (all simple rules, no learning beyond the per-button warm-up):
  * OR:   screen-hash (h 2, run >= n) OR per-button (ratio, >= k ineffective clicks in last w)
  * AND:  short screen-hash run (>= 2) AND at least one ineffective click in the last w steps,
          OR a long screen-hash run (>= n) on its own
Selection rule, fixed in advance and applied on site A only (v3 data: warm-up = clean calibration
sessions 90-119, scored on A's clean and trap test sessions): the setting with the highest hard-case
recall whose false-alarm rate on A is at most plain screen-hash's on A. The chosen setting is then run
once on the unseen site B (warm-up = B sessions 0-29 of runs/agent_*_b; tests = the 30-per-trap set
runs/agent_*_b2 and the held-out traps runs/agent_*_b3; false alarms from b2's 90 normal sessions).

Usage: PYTHONPATH=.:agentsim python agentsim/fewer_alarms.py runs/agent_npz_v3 runs/agent_raw_v3 runs/agent_npz_b runs/agent_raw_b \
           runs/agent_npz_b2 runs/agent_raw_b2 runs/agent_npz_b3 runs/agent_raw_b3 reports/agent-fewer-alarms
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

import common
from baselines import hash_mask
from common import evaluate, load_range, load_split, runs_to_events, table
from effect_rule2 import button_stats, mask as button_mask


def recent(m: np.ndarray, w: int) -> np.ndarray:
    out = np.zeros_like(m)
    for t in range(len(m)):
        out[t] = m[max(0, t - w + 1): t + 1].any()
    return out


def bad_clicks(ep, st, ratio, k_unused=1, w_unused=1):
    """Per-step 'ineffective click at this step' (k=1, w=1 of the per-button rule)."""
    return button_mask(ep, st, "all", ratio, 1, 1)


def make(kind, st, p):
    if kind == "OR":
        return lambda e: hash_mask(e, 2, p["n"]) | button_mask(e, st, "all", p["ratio"], p["k"], p["w"])
    return lambda e: (hash_mask(e, 2, 2) & recent(bad_clicks(e, st, p["ratio"]), p["w"])) | hash_mask(e, 2, p["n"])


def candidates():
    for n, ratio, k, w in itertools.product((3, 4, 5), (0.3, 0.5), (2, 3), (4, 5, 6)):
        yield "OR", {"n": n, "ratio": ratio, "k": k, "w": w}
    for n, ratio, w in itertools.product((3, 4, 5, 6), (0.3, 0.5), (2, 3, 4, 6)):
        yield "AND", {"n": n, "ratio": ratio, "w": w}


def ev(f, trap, clean):
    return evaluate([runs_to_events(f(e)) for e in trap], trap, [runs_to_events(f(e)) for e in clean], clean)


def main(a_npz, a_raw, bw_npz, bw_raw, b2_npz, b2_raw, b3_npz, b3_raw, out_dir):
    warm_a, clean_a, trap_a = (load_split(a_npz, a_raw, s) for s in ("calibrate", "clean_test", "trap_test"))
    st_a = button_stats(warm_a, "all")
    base_a = ev(lambda e: hash_mask(e, 2, 3), trap_a, clean_a)
    grid = {}
    for kind, p in candidates():
        grid[f"{kind} {p}"] = (kind, p, ev(make(kind, st_a, p), trap_a, clean_a))
    ok = {k: v for k, v in grid.items() if v[2]["false_alarms_per_100_steps"] <= base_a["false_alarms_per_100_steps"]}
    best = max(ok, key=lambda k: (ok[k][2]["recall_hard"], ok[k][2]["recall_all"], -ok[k][2]["false_alarms_per_100_steps"]))
    kind, p, res_a = grid[best]
    orig = ("OR", {"n": 3, "ratio": 0.5, "k": 2, "w": 5})

    warm_b = load_range(bw_npz, bw_raw, range(0, 30))
    st_b = button_stats(warm_b, "all")
    n2 = len(list(Path(b2_npz).glob("ep_*.npz")))
    b2 = load_range(b2_npz, b2_raw, range(n2))
    clean_b = [e for e in b2 if e["trap"] == "none"]
    trap_b = [e for e in b2 if e["trap"] != "none"]
    n3 = len(list(Path(b3_npz).glob("ep_*.npz")))
    trap_b3 = load_range(b3_npz, b3_raw, range(n3))

    rows = {
        "Site A: screen-hash": base_a,
        f"Site A: run-9 combination {orig[0]} {orig[1]}": ev(make(*orig[:1], st_a, orig[1]), trap_a, clean_a),
        f"Site A: chosen {best}": res_a,
        "Site B (30/trap): screen-hash": ev(lambda e: hash_mask(e, 2, 3), trap_b, clean_b),
        "Site B (30/trap): run-9 combination": ev(make("OR", st_b, orig[1]), trap_b, clean_b),
        f"Site B (30/trap): chosen {best}": ev(make(kind, st_b, p), trap_b, clean_b),
    }
    common.TRAPS, common.HARD = ["wrong_page", "form_clears", "progress_forever"], ["wrong_page", "form_clears", "progress_forever"]
    rows_new = {
        "Site B held-out traps: screen-hash": ev(lambda e: hash_mask(e, 2, 3), trap_b3, clean_b),
        "Site B held-out traps: run-9 combination": ev(make("OR", st_b, orig[1]), trap_b3, clean_b),
        f"Site B held-out traps: chosen {best}": ev(make(kind, st_b, p), trap_b3, clean_b),
    }
    new_table = table(rows_new)
    common.TRAPS = ["dead_button", "blocking_modal", "infinite_spinner", "silent_fail_toast", "bounce_back", "busy_but_stuck"]
    common.HARD = ["busy_but_stuck", "silent_fail_toast", "bounce_back"]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    allowed = base_a["false_alarms_per_100_steps"]
    txt = ["# Fewer false alarms: chosen on site A, tested once on site B", "",
           f"Selection on site A: highest hard-case recall with false alarms <= plain screen-hash on A ({allowed:.2f} per 100 steps). "
           f"{len(grid)} candidates, {len(ok)} within the limit. Chosen: {best}.", "",
           table(rows), "", "## Held-out traps (columns = the three new traps; 'Hard 3' = all three)", "", new_table, "",
           "## All candidates on site A", "", table({k: v[2] for k, v in grid.items()})]
    (out / "fewer_alarms.md").write_text("\n".join(txt) + "\n")
    (out / "fewer_alarms.json").write_text(json.dumps({"chosen": best, "rows": rows, "rows_new_traps": rows_new,
                                                       "grid_site_a": {k: v[2] for k, v in grid.items()}}, indent=1, default=float))
    print("\n".join(txt[:6]))
    print(new_table)


if __name__ == "__main__":
    main(*sys.argv[1:10])
