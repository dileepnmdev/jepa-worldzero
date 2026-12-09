"""Backlog item: what causes the false alarms of screen-hash and per-button + screen-hash on site B?

For every alarm in the 90 normal site-B sessions (runs/agent_*_b2), record the actions during the
alarm (and the step before it), the page (from the logged URL), and sort it into a cause:
  * typing        most actions in the window type into a field (typing changes only a few pixels)
  * waiting       waits / scrolls only (the agent itself does nothing visible)
  * repeat click  a click on the same button as the step before (the "double-click habit"), or a
                  click on a button that is no longer there (fails, nothing changes)
  * popup close   clicking Close / pressing Escape (small change when there is nothing to close)
  * other         anything else
Settings exactly as in big_test_b.py (no tuning). Writes a table of causes, the full list, and a
contact sheet of example alarms (64x64 frames) for a visual check.

Usage: PYTHONPATH=.:agentsim python agentsim/false_alarms.py runs/agent_npz_b runs/agent_raw_b \
           runs/agent_npz_b2 runs/agent_raw_b2 reports/agent-false-alarms
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from baselines import hash_mask  # noqa: E402
from common import load_range, runs_to_events  # noqa: E402
from effect_rule2 import DEFAULT, button_stats, mask as button_mask  # noqa: E402


def cause(ep: dict, b: int, e: int) -> str:
    win = ep["log"][max(0, b - 1): e]
    kinds = [x.get("kind") for x in win]
    if sum(k == "type" for k in kinds) >= max(1, len(kinds) // 2):
        return "typing"
    if all(k in ("wait", "scroll", "start") for k in kinds):
        return "waiting"
    for i, x in enumerate(win):
        if x.get("kind") == "click" and (x.get("sel") == "#overlay-close" or not x.get("ok", True) and x.get("sel") == "#overlay-close"):
            return "popup close"
        if x.get("kind") == "key":
            return "popup close"
    for i, x in enumerate(win):
        if x.get("kind") == "click" and (not x.get("ok", True) or (i > 0 and win[i - 1].get("sel") == x.get("sel"))):
            return "repeat click"
    return "other"


def page(ep, t):
    url = ep["log"][min(t, len(ep["log"]) - 1)].get("url") or ""
    return url.split("/")[-1].split("?")[0] or "index.html"


def main(warm_npz, warm_raw, b2_npz, b2_raw, out_dir):
    st = button_stats(load_range(warm_npz, warm_raw, range(30)), "all")
    n = len(list(Path(b2_npz).glob("ep_*.npz")))
    clean = [e for e in load_range(b2_npz, b2_raw, range(n)) if e["trap"] == "none"]
    r, k, w = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
    dets = {
        "screen-hash": lambda e: hash_mask(e, 2, 3),
        "per-button only (added by the combination)": lambda e: button_mask(e, st, "all", r, k, w) & ~hash_mask(e, 2, 3),
    }
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    report, rows, examples = {}, [], []
    for name, f in dets.items():
        causes, pages = Counter(), Counter()
        for ep in clean:
            for ev in runs_to_events(f(ep)):
                b, e = ev["start_frame"], ev["end_frame"]
                c = cause(ep, b, e)
                causes[c] += 1
                pages[page(ep, b)] += 1
                acts = [(x.get("kind"), x.get("sel") or x.get("val")) for x in ep["log"][max(0, b - 1): e]]
                rows.append({"detector": name, "session": ep["idx"], "start": b, "end": e, "cause": c, "page": page(ep, b), "actions": acts})
                if len(examples) < 12 and len([x for x in examples if x[0] == name]) < 6:
                    examples.append((name, ep, b, e, c))
        report[name] = {"total": sum(causes.values()), "causes": dict(causes.most_common()), "pages": dict(pages.most_common())}
    lines = ["# What causes the false alarms on site B (90 normal sessions, 3,600 steps)", ""]
    for name, rep in report.items():
        lines += [f"## {name}: {rep['total']} false alarms", "", "| Cause | Count |", "|---|---|"]
        lines += [f"| {c} | {v} |" for c, v in rep["causes"].items()]
        lines += ["", "Pages: " + ", ".join(f"{p} {v}" for p, v in rep["pages"].items()), ""]
    lines += ["## Every false alarm", "", "| Detector | Session | Steps | Cause | Page | Actions (from the step before) |", "|---|---|---|---|---|---|"]
    lines += [f"| {x['detector']} | {x['session']} | {x['start']}-{x['end']} | {x['cause']} | {x['page']} | "
              f"{', '.join(f'{a}:{s}' for a, s in x['actions'])} |" for x in rows]
    (out / "false_alarms.md").write_text("\n".join(lines) + "\n")
    (out / "false_alarms.json").write_text(json.dumps({"summary": report, "alarms": rows}, indent=1, default=str))

    fig, ax = plt.subplots(len(examples), 5, figsize=(10, 2.1 * len(examples)), squeeze=False)
    for row, (name, ep, b, e, c) in enumerate(examples):
        ts = list(range(max(0, b - 1), min(len(ep["frames"]), b - 1 + 5)))
        for j in range(5):
            a = ax[row][j]
            a.axis("off")
            if j < len(ts):
                t = ts[j]
                a.imshow(ep["frames"][t])
                x = ep["log"][t]
                a.set_title(f"{t}: {x.get('kind')} {x.get('sel') or x.get('val') or ''}"[:28], fontsize=6)
        ax[row][0].text(-8, 32, f"{name[:12]}\n{c}", fontsize=6, ha="right", va="center")
    plt.tight_layout()
    plt.savefig(out / "false_alarm_examples.png", dpi=80)
    print("\n".join(lines[: lines.index("## Every false alarm")]))


if __name__ == "__main__":
    main(*sys.argv[1:6])
