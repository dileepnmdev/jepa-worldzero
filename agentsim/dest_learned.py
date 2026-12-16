"""Backlog item (run 37): a tiny learned "where does this button lead?" model (JEPA-style), trained on CPU.

Train data: extra NORMAL-only sessions of the same site (recorded with another seed; no trap sessions, nothing from the test
recording). Model: a small CNN encoder (64x64 RGB -> 64-d), a target encoder = slow moving average of it (stop-gradient,
as in JEPA), a learned vector per button, and a predictor MLP([embedding before the click, button]) -> embedding after.
Loss: 1 - cosine(prediction, target embedding of the screen after the click) + variance/covariance terms (VICReg) on the
encoder's embeddings so it cannot collapse. All settings fixed before the first run (no tuning on test).

Use: a click's "surprise" = 1 - cosine(prediction, target embedding of the actual screen after it). A click "did not arrive"
when surprise > T, T = 95th percentile of surprise on the test recording's 30 warm-up normal sessions (not trained on).
Only buttons with >= 3 clicks in the training sessions are scored. Alarm when >= 2 of the last 6 actions were misses
(as dest_rule.py). Scored alone and with the three rules, against dest_rule.py (paired bootstrap).

Usage: PYTHONPATH=.:agentsim python agentsim/dest_learned.py reports/agent-dest-learned TRAIN_NPZ:TRAIN_RAW "name=npz:raw"
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from baselines import hash_mask, repeat_mask
from big_test_b import boot, per_session
from common import evaluate, load_range, runs_to_events, table
from dest_rule import build as build_plain, mask as plain_mask
from effect_rule2 import DEFAULT, button_stats, mask as button_mask

R, K, W = DEFAULT["ratio"], DEFAULT["k"], DEFAULT["w"]
DIM, STEPS, BATCH, LR, EMA, PCT, DK, DW, SEED = 64, 3000, 128, 1e-3, 0.99, 95, 2, 6, 0


class Enc(nn.Module):
    def __init__(self):
        super().__init__()
        self.c = nn.Sequential(nn.Conv2d(3, 16, 4, 2, 1), nn.GELU(), nn.Conv2d(16, 32, 4, 2, 1), nn.GELU(),
                               nn.Conv2d(32, 64, 4, 2, 1), nn.GELU(), nn.Conv2d(64, 64, 4, 2, 1), nn.GELU())
        self.fc = nn.Linear(64 * 4 * 4, DIM)

    def forward(self, x):
        return self.fc(self.c(x).flatten(1))


class Model(nn.Module):
    def __init__(self, n_buttons):
        super().__init__()
        self.enc, self.btn = Enc(), nn.Embedding(n_buttons, 32)
        self.pred = nn.Sequential(nn.Linear(DIM + 32, 256), nn.GELU(), nn.Linear(256, 256), nn.GELU(), nn.Linear(256, DIM))

    def predict(self, before, b):
        return self.pred(torch.cat([self.enc(before), self.btn(b)], 1))


def to_t(frames):
    return torch.from_numpy(np.asarray(frames)).permute(0, 3, 1, 2).float() / 255


def clicks(eps, vocab):
    """(episode index, step, button id) for clicks on known buttons; the screen before is frame t-1, after is frame t."""
    return [(i, t, vocab[x["sel"]]) for i, e in enumerate(eps) for t, x in enumerate(e["log"])
            if t >= 1 and x.get("kind") == "click" and x.get("sel") in vocab and t < len(e["frames"])]


def vicreg(z):
    z = z - z.mean(0)
    std = torch.sqrt(z.var(0) + 1e-4)
    cov = (z.T @ z) / (len(z) - 1)
    off = cov - torch.diag(torch.diag(cov))
    return F.relu(1 - std).mean() + (off ** 2).sum() / z.shape[1]


def train(train_eps, log):
    torch.manual_seed(SEED)
    np.random.seed(SEED)
    cnt = Counter(x["sel"] for e in train_eps for x in e["log"] if x.get("kind") == "click" and x.get("sel"))
    vocab = {b: i for i, b in enumerate(sorted(b for b, n in cnt.items() if n >= 3))}
    data = clicks(train_eps, vocab)
    frames = [to_t(e["frames"]) for e in train_eps]
    m = Model(len(vocab))
    tgt = Enc()
    tgt.load_state_dict(m.enc.state_dict())
    for p in tgt.parameters():
        p.requires_grad_(False)
    opt = torch.optim.AdamW(m.parameters(), lr=LR, weight_decay=1e-4)
    rng = np.random.default_rng(SEED)
    for step in range(STEPS):
        idx = rng.integers(0, len(data), BATCH)
        bef = torch.stack([frames[data[j][0]][data[j][1] - 1] for j in idx])
        aft = torch.stack([frames[data[j][0]][data[j][1]] for j in idx])
        b = torch.tensor([data[j][2] for j in idx])
        p = m.predict(bef, b)
        with torch.no_grad():
            zt = tgt(aft)
        za = m.enc(aft)
        loss = (1 - F.cosine_similarity(p, zt, 1)).mean() + vicreg(za)
        opt.zero_grad()
        loss.backward()
        opt.step()
        with torch.no_grad():
            for a, o in zip(tgt.parameters(), m.enc.parameters()):
                a.mul_(EMA).add_((1 - EMA) * o)
        if step % 500 == 0 or step == STEPS - 1:
            log(f"step {step} loss {loss.item():.4f}")
    m.eval()
    return m, tgt, vocab, len(data)


@torch.no_grad()
def surprises(m, tgt, vocab, ep):
    """Per step: surprise of the click (nan when not a scored click)."""
    out = np.full(len(ep["log"]), np.nan)
    cl = clicks([ep], vocab)
    if not cl:
        return out
    f = to_t(ep["frames"])
    ts = [t for _, t, _ in cl]
    p = m.predict(f[[t - 1 for t in ts]], torch.tensor([b for _, _, b in cl]))
    out[ts] = (1 - F.cosine_similarity(p, tgt(f[ts]), 1)).numpy()
    return out


def mask(s, T):
    miss = np.nan_to_num(s, nan=-1) > T
    return np.array([miss[max(0, t - DW + 1): t + 1].sum() >= DK for t in range(len(miss))])


def main(out_dir, train_spec, *specs):
    torch.set_num_threads(4)
    t0 = time.time()
    tn, tr = train_spec.split(":")
    train_eps = [e for e in load_range(tn, tr, range(len(list(Path(tn).glob("ep_*.npz"))))) if e["trap"] == "none"]
    log = lambda s: print(f"[{time.time() - t0:.0f}s] {s}", flush=True)  # noqa: E731
    m, tgt, vocab, n_train = train(train_eps, log)
    score(out_dir, m, tgt, vocab, specs, log, {"train_sessions": len(train_eps), "train_clicks": n_train})


def score(out_dir, m, tgt, vocab, specs, log, extra=None):
    """Score a trained model on test recordings ("name=npz:raw"); writes dest_learned.md/json into out_dir."""
    if isinstance(specs, str):
        specs = [specs]
    rows, cis, info = {}, {}, {}
    for spec in specs:
        name, paths = spec.split("=", 1)
        npz, raw = paths.split(":")
        eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
        clean_all = [e for e in eps if e["trap"] == "none"]
        warm, clean = clean_all[:30], clean_all[30:]
        trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
        ws = np.concatenate([surprises(m, tgt, vocab, e) for e in warm])
        T = float(np.nanpercentile(ws, PCT))
        st = button_stats(warm, "all")
        pk, pT = build_plain(warm)
        lm = {id(e): mask(surprises(m, tgt, vocab, e), T) for e in trap + clean}
        pm = {id(e): plain_mask(e, pk, pT) for e in trap + clean}
        info[name] = {"T": round(T, 4), **(extra or {}), "buttons": len(vocab)}
        three = lambda e, st=st: button_mask(e, st, "all", R, K, W) | hash_mask(e, 2, 3) | repeat_mask(e, 3, 4)  # noqa: E731
        evs = {}
        for dn, f in (("learned rule alone", lambda e: lm[id(e)]), ("plain destination rule alone (run 31)", lambda e: pm[id(e)]),
                      ("three rules", three), ("three rules + plain destination", lambda e, three=three: three(e) | pm[id(e)]),
                      ("three rules + learned rule", lambda e, three=three: three(e) | lm[id(e)])):
            et, ec = [runs_to_events(f(e)) for e in trap], [runs_to_events(f(e)) for e in clean]
            rows[f"{name}: {dn}"] = evaluate(et, trap, ec, clean)
            evs[dn] = (et, ec)
        n_steps = len(clean[0]["actions"])
        cis[name] = {f"{b_} minus {a}": boot(per_session(evs[a][0], trap), [len(x) for x in evs[a][1]],
                                             per_session(evs[b_][0], trap), [len(x) for x in evs[b_][1]], n_steps)
                     for a, b_ in (("plain destination rule alone (run 31)", "learned rule alone"),
                                   ("three rules + plain destination", "three rules + learned rule"))}
        log(f"{name} {info[name]}")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pct = lambda x: f"{100 * x[0]:.0f} to {100 * x[1]:.0f}"  # noqa: E731
    fa = lambda x: f"{x[0]:.2f} to {x[1]:.2f}"  # noqa: E731
    txt = ["# Tiny learned destination model (JEPA-style)", "", f"Per site: {info}", "", table(rows), "", "## 95% intervals", ""]
    for n, c in cis.items():
        txt += [f"* {n}, {k}: hard-case recall {pct(v['diff_hard'])} points; false alarms {fa(v['diff_fa'])} per 100 steps" for k, v in c.items()]
    (out / "dest_learned.md").write_text("\n".join(txt) + "\n")
    (out / "dest_learned.json").write_text(json.dumps({"rows": rows, "ci95": cis, "info": info}, indent=1, default=float))
    print("\n".join(txt))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], *sys.argv[3:])
