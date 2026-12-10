"""Backlog item: why is site2 so easy for the simple rules? Look for a shortcut (run 28 follow-up).

Compares recordings made with the same reader agent settings (e.g. site2 vs site B at 125% zoom), using the logs and
64x64 frames only:
  * stuck steps: share whose screen is "unchanged" for screen-hash (<= 2 bits), overall and for scroll / wait steps;
    share that repeat the previous action exactly; number of different targets the agent clicks per stuck stretch;
  * normal steps: share "unchanged", share of scroll steps "unchanged" (does the page fit the window?);
  * per-rule hard-case recall is in the combo3 reports (not repeated here).

Usage: PYTHONPATH=.:agentsim python agentsim/why_easy.py reports/agent-why-easy "name=npz:raw" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from baselines import ahash, action_key
from common import load_range


def main(out_dir, *specs):
    res = {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        st = {"unch": [], "scroll_unch": [], "wait_unch": [], "repeat": [], "targets": []}
        nm = {"unch": [], "scroll_unch": []}
        for e in eps:
            b = ahash(e["frames"])
            unch = np.r_[False, (b[1:] != b[:-1]).sum(1) <= 2]
            log = e["log"]
            if e["trap"] == "none":
                for t in range(1, len(log)):
                    nm["unch"].append(unch[t])
                    if log[t].get("kind") == "scroll":
                        nm["scroll_unch"].append(unch[t])
                continue
            for lab in e["labels"]:
                clicked = set()
                for t in range(max(lab["start"], 1), min(lab["end"], len(log))):
                    k = log[t].get("kind")
                    st["unch"].append(unch[t])
                    if k == "scroll":
                        st["scroll_unch"].append(unch[t])
                    if k == "wait":
                        st["wait_unch"].append(unch[t])
                    st["repeat"].append(action_key(log[t]) == action_key(log[t - 1]))
                    if k == "click":
                        clicked.add(log[t].get("sel"))
                st["targets"].append(len(clicked))
        r = {"stuck_" + k: round(float(np.mean(v)), 3) for k, v in st.items()}
        r.update({"normal_" + k: round(float(np.mean(v)), 3) for k, v in nm.items()})
        r["stuck_steps"], r["normal_scroll_steps"] = len(st["unch"]), len(nm["scroll_unch"])
        res[name] = r
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    keys = list(next(iter(res.values())))
    lines = ["# Why is a site easy for the simple rules?", "", "| Measure | " + " | ".join(res) + " |", "|---|" + "---|" * len(res)]
    lines += [f"| {k} | " + " | ".join(str(res[n][k]) for n in res) + " |" for k in keys]
    (out / "why_easy.md").write_text("\n".join(lines) + "\n")
    (out / "why_easy.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1], *sys.argv[2:])
