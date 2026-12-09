"""Backlog item: do the simple rules survive a different window size or browser zoom?

Site B was re-recorded (new seeds) under two changed conditions, everything else as for runs/agent_*_b2:
  * bw: window 800x600 instead of 512x512 (screenshots area-resized to 64x64, so the picture is squashed);
  * bz: 512x512 window with the page zoomed to 125% (CSS zoom, like browser zoom).
Each recording: 120 normal sessions (the first 30 = warm-up for the per-button rule, the other 90 = false-alarm test)
and 120 trap sessions (20 per trap type). Settings are the fixed ones (screen-hash h 2, N 3; per-button ratio 0.5,
k 2, W 5); nothing is tuned. The per-button warm-up is either taken under the same condition ("own warm-up") or from
the original 512x512 site-B sessions 0-29 ("old warm-up": the monitor was set up on one screen size, then the
window changed). Reference: the 512x512 test set b2 with warm-up b 0-29 (as in big_test_b.py).

Usage: PYTHONPATH=.:agentsim python agentsim/robustness.py runs/agent_npz_b runs/agent_raw_b runs/agent_npz_b2 runs/agent_raw_b2 \
           runs/agent_npz_bw runs/agent_raw_bw runs/agent_npz_bz runs/agent_raw_bz reports/agent-robustness
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from baselines import hash_mask
from big_test_b import boot, per_session
from common import evaluate, load_range, runs_to_events, table
from effect_rule2 import DEFAULT, button_stats, mask as button_mask

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]


def load_all(npz, raw):
    return load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))


def ev(f, trap, clean):
    et, ec = [runs_to_events(f(e)) for e in trap], [runs_to_events(f(e)) for e in clean]
    return evaluate(et, trap, ec, clean), et, ec


def main(bw_npz, bw_raw, b2_npz, b2_raw, w_npz, w_raw, z_npz, z_raw, out_dir):
    st_old = button_stats(load_range(bw_npz, bw_raw, range(0, 30)), "all")
    b2 = load_all(b2_npz, b2_raw)
    conds = {"512x512 (reference, b2)": ([e for e in b2 if e["trap"] == "none"], [e for e in b2 if e["trap"] != "none"], None)}
    for name, (npz, raw) in {"800x600 window": (w_npz, w_raw), "zoom 125%": (z_npz, z_raw)}.items():
        eps = load_all(npz, raw)
        clean = [e for e in eps if e["trap"] == "none"]
        conds[name] = (clean[30:], [e for e in eps if e["trap"] != "none"], clean[:30])
    rows, info, cis = {}, {}, {}
    for name, (clean, trap, warm) in conds.items():
        st_own = button_stats(warm, "all") if warm is not None else st_old
        info[name] = {"clean_sessions": len(clean), "trap_sessions": len(trap),
                      "buttons_known_own": len(st_own), "buttons_known_old": len(st_old)}
        dets = {"screen-hash": lambda e: hash_mask(e, 2, 3),
                "per-button + screen-hash, own warm-up": lambda e, s=st_own: button_mask(e, s, "all", R, K, W) | hash_mask(e, 2, 3)}
        if warm is not None:
            dets["per-button + screen-hash, old 512x512 warm-up"] = lambda e: button_mask(e, st_old, "all", R, K, W) | hash_mask(e, 2, 3)
        evs = {}
        for dn, f in dets.items():
            rows[f"{name}: {dn}"], et, ec = ev(f, trap, clean)
            evs[dn] = (et, ec)
        a, b = "screen-hash", "per-button + screen-hash, own warm-up"
        cis[name] = boot(per_session(evs[a][0], trap), [len(x) for x in evs[a][1]],
                         per_session(evs[b][0], trap), [len(x) for x in evs[b][1]], len(clean[0]["actions"]))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda x: f"{100 * x[0]:.0f}% to {100 * x[1]:.0f}%"  # noqa: E731
    fa = lambda x: f"{x[0]:.2f} to {x[1]:.2f}"  # noqa: E731
    txt = ["# Robustness of the simple rules to window size and zoom (site B)", "",
           f"Fixed settings: screen-hash h 2, N 3; per-button {DEFAULT}. Sessions: {info}.", "", table(rows), "",
           "## 95% intervals per condition (2,000 bootstrap resamples of sessions)", ""]
    for name, ci in cis.items():
        txt.append(f"* {name}: hard-case recall screen-hash {pct(ci['recall_hard_a'])}, per-button + screen-hash {pct(ci['recall_hard_b'])}; "
                   f"false alarms {fa(ci['fa_a'])} vs {fa(ci['fa_b'])} per 100 steps")
    (out / "robustness.md").write_text("\n".join(txt) + "\n")
    (out / "robustness.json").write_text(json.dumps({"rows": rows, "ci95": cis, "info": info}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(*sys.argv[1:10])
