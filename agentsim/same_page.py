"""Run 96, first no-training check of the pretrained encoders: do they tell "same page" from "different page" better
than the screen hash rule 4 uses (16x16 average hash)?

Screens right after a successful click in normal test sessions (warm-up sessions excluded), labelled by the page address
the recorder logged (`url`). For a random sample of screens, every pair is "same page" if the addresses are equal.
Score = similarity (minus Hamming distance for the hash, cosine for encoders); reported as AUC (chance 0.5) over all
pairs and over pairs from sessions at least 60 sessions apart (drift).

    PYTHONPATH=.:agentsim python agentsim/same_page.py OUT_DIR [--n=400] "name=NPZ_DIR:RAW_DIR" ...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from fine_change import load
from pretrained import Encoder
from stuck_detector import ahash, to64


def auc(score, same):
    s, y = np.asarray(score, float), np.asarray(same, bool)
    order = np.argsort(s, kind="mergesort")
    ranks = np.empty(len(s))
    ranks[order] = np.arange(1, len(s) + 1)
    for v in np.unique(s):   # average ranks for ties
        m = s == v
        ranks[m] = ranks[m].mean()
    npos, nneg = y.sum(), (~y).sum()
    return float((ranks[y].sum() - npos * (npos + 1) / 2) / (npos * nneg)) if npos and nneg else float("nan")


def main(out_dir, *specs):
    n = 400
    if specs and specs[0].startswith("--n="):
        n, specs = int(specs[0][4:]), specs[1:]
    encs = {k: Encoder(k) for k in ("mobilenetv3", "resnet50")}
    res, lines = {}, ["# Same page or not: screen hash vs pretrained encoders (run 96)", "",
                      "| recording | screens | pairs same / all | hash AUC | mobilenetv3 AUC | resnet50 AUC | "
                      "far-apart pairs | hash | mobilenetv3 | resnet50 |", "|---|---|---|---|---|---|---|---|---|---|"]
    for spec in specs:
        name, paths = spec.split("=", 1)
        eps = load(*paths.split(":"))
        clean = [e for e in eps if e["trap"] == "none"][30:]
        items = [(int(e["idx"]), e["frames256"][t], a["url"]) for e in clean for t, a in enumerate(e["log"])
                 if a.get("kind") == "click" and a.get("progressed") and a.get("url")]
        rng = np.random.default_rng(0)
        pick = rng.choice(len(items), size=min(n, len(items)), replace=False)
        sess = np.array([items[i][0] for i in pick])
        imgs = [items[i][1] for i in pick]
        urls = [items[i][2] for i in pick]
        iu = np.triu_indices(len(pick), 1)
        same = (np.array(urls)[:, None] == np.array(urls)[None, :])[iu]
        far = (np.abs(sess[:, None] - sess[None, :]) >= 60)[iu]
        h = np.array([ahash(to64(im)) for im in imgs])
        scores = {"hash": -(h[:, None, :] != h[None, :, :]).sum(-1)[iu]}
        for k, enc in encs.items():
            z = enc(imgs)
            scores[k] = (z @ z.T)[iu]
        r = {"screens": len(pick), "pairs": int(len(same)), "same_pairs": int(same.sum()),
             **{f"auc_{k}": auc(v, same) for k, v in scores.items()},
             "far_pairs": int(far.sum()), **{f"auc_far_{k}": auc(v[far], same[far]) for k, v in scores.items()}}
        res[name] = r
        lines.append(f"| {name} | {r['screens']} | {r['same_pairs']} / {r['pairs']} | {r['auc_hash']:.3f} | "
                     f"{r['auc_mobilenetv3']:.3f} | {r['auc_resnet50']:.3f} | {r['far_pairs']} | {r['auc_far_hash']:.3f} | "
                     f"{r['auc_far_mobilenetv3']:.3f} | {r['auc_far_resnet50']:.3f} |")
        del eps, clean, items
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "same_page.md").write_text("\n".join(lines) + "\n")
    (out / "same_page.json").write_text(json.dumps(res, indent=1))
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
