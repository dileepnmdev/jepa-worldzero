"""Backlog item (run 38): second slice of the learned destination model. First make it PREDICT, judged on normal data only.

Data: runs/agent_npz_s2hd2train (200 normal-only sessions of the harsh site, seed 47). Sessions 0-159 train, 160-199 held out.
Prediction quality on held-out clicks = retrieval accuracy: for each held-out click, is the prediction closer (cosine) to the
target embedding of its own after-screen than to those of 63 other random held-out clicks? (Chance = 1/64. A collapsed model
that maps every screen to the same point cannot score above chance, unlike plain cosine.) Two controls with the same model:
  * "same as before": use the target embedding of the screen BEFORE the click as the prediction (no model, no button);
  * "button shuffled": the model's prediction with the button ids randomly permuted among the held-out clicks.
Three settings written before running (dest_learned.py otherwise unchanged):
  A = run 37 (3,000 steps, EMA 0.99, 64-d);  B = 10,000 steps, EMA 0.996;  C = B with 128-d embeddings.
The setting with the best held-out retrieval accuracy (its model, trained on sessions 0-159) is scored ONCE on the test recording (s2hd2rzf) exactly as in run 37 (T from its 30 warm-up sessions).

Usage: PYTHONPATH=.:agentsim python agentsim/dest_learned2.py reports/agent-dest-learned2
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

import dest_learned as d
from common import load_range

TRAIN = ("runs/agent_npz_s2hd2train", "runs/agent_raw_s2hd2train")
TEST = "site2 hard dynamic2=runs/agent_npz_s2hd2rzf:runs/agent_raw_s2hd2rzf"
SETTINGS = {"A (run 37)": dict(STEPS=3000, EMA=0.99, DIM=64), "B (longer, slower target)": dict(STEPS=10000, EMA=0.996, DIM=64),
            "C (B, 128-d)": dict(STEPS=10000, EMA=0.996, DIM=128)}
NEG, SEED = 63, 1


@torch.no_grad()
def retrieval(m, tgt, vocab, eps):
    cl = d.clicks(eps, vocab)
    fr = [d.to_t(e["frames"]) for e in eps]
    bef = torch.stack([fr[i][t - 1] for i, t, _ in cl])
    aft = torch.stack([fr[i][t] for i, t, _ in cl])
    b = torch.tensor([x for _, _, x in cl])
    za, zb = F.normalize(tgt(aft), dim=1), F.normalize(tgt(bef), dim=1)
    rng = np.random.default_rng(SEED)
    preds = {"model": F.normalize(m.predict(bef, b), dim=1), "same as before (control)": zb,
             "button shuffled (control)": F.normalize(m.predict(bef, b[torch.from_numpy(rng.permutation(len(b)))]), dim=1)}
    n = len(cl)
    negs = np.stack([rng.choice(np.delete(np.arange(n), i), NEG, replace=False) for i in range(n)])
    out = {}
    for k, p in preds.items():
        own = (p * za).sum(1)
        other = torch.einsum("nd,nkd->nk", p, za[torch.from_numpy(negs)])
        out[k] = float((own[:, None] > other).all(1).float().mean())
    out["mean cosine, model vs actual"] = float((preds["model"] * za).sum(1).mean())
    out["held_out_clicks"] = n
    return out


def main(out_dir):
    torch.set_num_threads(4)
    t0 = time.time()
    log = lambda s: print(f"[{time.time() - t0:.0f}s] {s}", flush=True)  # noqa: E731
    eps = [e for e in load_range(*TRAIN, range(len(list(Path(TRAIN[0]).glob("ep_*.npz"))))) if e["trap"] == "none"]
    tr, ho = eps[:160], eps[160:]
    res, models = {}, {}
    for name, s in SETTINGS.items():
        for k, v in s.items():
            setattr(d, k, v)
        m, tgt, vocab, n = d.train(tr, lambda x, name=name: log(f"{name}: {x}"))
        res[name] = {**s, "train_clicks": n, **retrieval(m, tgt, vocab, ho)}
        models[name] = (m, tgt, vocab, s)
        log(f"{name}: {res[name]}")
    best = max(SETTINGS, key=lambda k: (res[k]["model"], -list(SETTINGS).index(k)))
    log(f"chosen on held-out normal data: {best}")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "prediction.json").write_text(json.dumps({"settings": res, "chosen": best}, indent=1))
    # score the chosen model once on the test recording, as in run 37
    m, tgt, vocab, s = models[best]
    for k, v in s.items():
        setattr(d, k, v)
    torch.save({"model": m.state_dict(), "target": tgt.state_dict(), "vocab": vocab, "settings": s}, Path("runs") / "dest_learned2_chosen.pt")
    d.score(out, m, tgt, vocab, TEST, log, {"setting": best})
    lines = ["# Learned destination model, slice 2: prediction on held-out normal sessions", "",
             "Retrieval accuracy = share of held-out clicks whose prediction is closest to its own after-screen among 64 (chance 1.6%).", "",
             "| Setting | model | same as before (control) | button shuffled (control) | mean cosine | held-out clicks |", "|---|---|---|---|---|---|"]
    lines += [f"| {k} | {100 * r['model']:.1f}% | {100 * r['same as before (control)']:.1f}% | {100 * r['button shuffled (control)']:.1f}% | "
              f"{r['mean cosine, model vs actual']:.3f} | {r['held_out_clicks']} |" for k, r in res.items()]
    lines += ["", f"Chosen (best held-out retrieval): **{best}**. Test-site scores: `dest_learned.md` in this folder."]
    (out / "prediction.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1])
