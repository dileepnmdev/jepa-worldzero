"""Run 97: score the pre-registered candidate dest_features (BACKLOG item 1, slice 2): rule 4 compares click destinations
by MobileNetV3 features (frozen, ImageNet weights, agentsim/pretrained.py) instead of the 16x16 screen hash. Same
protocol as fa_fix_score.py (warm-up = first 30 normal sessions; test = the rest + labelled fault sessions).
Features of screens right after clicks are cached per recording in runs/feat/<name>.npz.

    PYTHONPATH=.:agentsim python agentsim/dest_features_score.py OUT_DIR "name=npz:raw" [...]
Writes OUT_DIR/<name>.json (one file per recording, so the work can be split over several calls).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import fa_fix_score
from fine_change import FRAMES, load
from pretrained import CachedFeatures, Encoder


def main(out_dir, *specs):
    feats = CachedFeatures(Encoder("mobilenetv3"))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        feats.cache = {}
        cache = Path("runs/feat") / f"{name.replace(' ', '_')}.npz"
        if cache.exists():
            feats.load(cache)
        feats.precompute([e[FRAMES][t] for e in eps for t, a in enumerate(e["log"]) if a.get("kind") == "click"])
        cache.parent.mkdir(parents=True, exist_ok=True)
        feats.save(cache)
        fa_fix_score.VARIANTS = {"default": {}, "dest_features": {"dest_features": feats}}
        res = fa_fix_score.score(eps)
        (out / f"{name.replace(' ', '_')}.json").write_text(json.dumps(res, indent=1, default=str))
        for v in ("default", "dest_features"):
            x = res[v]
            print(f"{name} | {v} | caught {100 * x['recall_all']:.2f} | precision {100 * x['precision']:.1f} | "
                  f"FA/100 {x['false_alarms_per_100_steps']:.2f} | rule-4 buttons {x['buttons_rule4']}", flush=True)
        del eps


if __name__ == "__main__":
    main(*sys.argv[1:])
