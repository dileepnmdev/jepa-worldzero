"""Summarise an agent-episode folder: counts, stuck-label lengths, action mix.

Usage: python agentsim/dataset_stats.py runs/agent_npz
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ACTION_NAMES = ["wait", "click", "type", "scroll", "navigate", "key"]

def main(folder: str) -> None:
    per_trap, lengths, acts, frames = Counter(), defaultdict(list), Counter(), 0
    bad = []
    for p in sorted(Path(folder).glob("*.npz")):
        d = np.load(p)
        meta = json.loads(str(d["meta"]))
        per_trap[meta["trap"]] += 1
        frames += len(d["actions"])
        acts.update(int(a) for a in d["actions"])
        if meta["trap"] != "none" and not meta["labels"]:
            bad.append(p.name)
        if meta["trap"] == "none" and meta["labels"]:
            bad.append(p.name)
        for lab in meta["labels"]:
            lengths[lab["type"]].append(lab["end"] - lab["start"])
    print(f"episodes: {sum(per_trap.values())}  frames: {frames}")
    print("episodes per trap:", dict(per_trap))
    for t, ls in sorted(lengths.items()):
        print(f"  stuck length {t:18s} n={len(ls):2d} mean={np.mean(ls):.1f} min={min(ls)} max={max(ls)}")
    tot = sum(acts.values())
    print("action mix:", {ACTION_NAMES[k]: f"{100 * v / tot:.0f}%" for k, v in sorted(acts.items())})
    print("label problems:", bad or "none")

if __name__ == "__main__":
    main(sys.argv[1])
