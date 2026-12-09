"""Backlog item: re-test the simple rules with a less scripted agent ("reader", record.js --style reader).

The reader agent has a goal, reads the visible page (button texts, empty fields) and picks actions by keyword rules; when
a click changes nothing it retries, waits, scrolls, tries another button or presses Escape. The same rules run on broken
and working pages, so its stuck behaviour is not a separate script. Recorded on site B (120 normal + 120 trap sessions,
20 per trap), at 512x512 (br) and at 125% zoom (brz, pages taller than the window). Compared with the scripted robot on
the same site: b2 (512x512, warm-up b 0-29) and bz (125% zoom). Fixed settings, nothing tuned: screen-hash h 2, N 3;
per-button ratio 0.5, k 2, W 5, warm-up = first 30 normal sessions of the same recording (b for b2).
Also reports action repetition (k 3, W 4), which a text-reading agent that retries might trigger more.

Usage: PYTHONPATH=.:agentsim python agentsim/reader_test.py reports/agent-reader \
           "scripted 512x512=runs/agent_npz_b2:runs/agent_raw_b2:runs/agent_npz_b:runs/agent_raw_b" \
           "scripted zoom 125%=runs/agent_npz_bz:runs/agent_raw_bz" "reader 512x512=runs/agent_npz_br:runs/agent_raw_br" \
           "reader zoom 125%=runs/agent_npz_brz:runs/agent_raw_brz"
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


def load_all(npz, raw):
    return load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))


def main(out_dir, *specs):
    rows, cis, info = {}, {}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        p = paths.split(":")
        eps = load_all(p[0], p[1])
        clean = [e for e in eps if e["trap"] == "none"]
        trap = [e for e in eps if e["trap"] != "none"]
        if len(p) == 4:
            warm = load_range(p[2], p[3], range(0, 30))
        else:
            warm, clean = clean[:30], clean[30:]
        st = button_stats(warm, "all")
        info[name] = {"clean": len(clean), "trap": len(trap), "stuck_steps": sum(l["end"] - l["start"] for e in trap for l in e["labels"])}
        dets = {"screen-hash": lambda e: hash_mask(e, 2, 3),
                "per-button + screen-hash": lambda e, st=st: button_mask(e, st, "all", R, K, W) | hash_mask(e, 2, 3),
                "action repetition (k 3, W 4)": lambda e: repeat_mask(e, 3, 4)}
        evs = {}
        for dn, f in dets.items():
            et, ec = [runs_to_events(f(e)) for e in trap], [runs_to_events(f(e)) for e in clean]
            rows[f"{name}: {dn}"] = evaluate(et, trap, ec, clean)
            evs[dn] = (et, ec)
        a, b = "screen-hash", "per-button + screen-hash"
        cis[name] = boot(per_session(evs[a][0], trap), [len(x) for x in evs[a][1]],
                         per_session(evs[b][0], trap), [len(x) for x in evs[b][1]], len(clean[0]["actions"]))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda x: f"{100 * x[0]:.0f}% to {100 * x[1]:.0f}%"  # noqa: E731
    fa = lambda x: f"{x[0]:.2f} to {x[1]:.2f}"  # noqa: E731
    txt = ["# Scripted robot vs less scripted 'reader' agent (site B)", "", f"Sessions: {info}.", "", table(rows), "",
           "## 95% intervals (2,000 bootstrap resamples of sessions)", ""]
    for name, ci in cis.items():
        txt.append(f"* {name}: hard-case recall screen-hash {pct(ci['recall_hard_a'])}, per-button + screen-hash {pct(ci['recall_hard_b'])}; "
                   f"false alarms {fa(ci['fa_a'])} vs {fa(ci['fa_b'])} per 100 steps")
    (out / "reader.md").write_text("\n".join(txt) + "\n")
    (out / "reader.json").write_text(json.dumps({"rows": rows, "ci95": cis, "info": info}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
