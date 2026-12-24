"""Run 134 (BACKLOG item 0, pre-registered): the deciding world-model test on frozen screenshot features.

World model: MLP predicts the next step's feature vector from (this step's vector, action). Surprise = cosine distance
between prediction and the real next vector. Alarm when surprise > 99th percentile of warm-up surprise (warm-up only).
Compared with the default StuckDetector (rules) on the same test sessions.

    PYTHONPATH=.:agentsim python agentsim/feat_world.py OUT --feat=pixels|vjepa2 TRAIN=npz:raw TARGET=npz:raw [--max-eps N]
      --feat=pixels : 16x16 grey screens (plumbing only, NOT a result)
      --feat=vjepa2 : features from agentsim/vjepa2_feats.py encode, in runs/vjepa2_<npz name>/<episode>.npy
    TRAIN == TARGET gives the "same app" setting.
"""
from __future__ import annotations

import json
import sys
import zlib
from pathlib import Path

import numpy as np
import torch

from big_test_b import per_session
from common import evaluate, runs_to_events
from fine_change import FRAMES, load
from stuck_detector import StuckDetector

_ENC: dict = {}
KINDS = ["start", "click", "key", "type", "scroll", "wait", "navigate", "other"]


def act_vec(a):
    v = np.zeros(len(KINDS) + 32, np.float32)
    k = a.get("kind")
    v[KINDS.index(k) if k in KINDS else len(KINDS) - 1] = 1
    v[len(KINDS) + zlib.crc32(str(a.get("sel")).encode()) % 32] = 1
    return v


def feats(e, kind, npz_dir):
    if kind == "pixels":
        f = np.asarray(e[FRAMES], np.float32)
        g = f.mean(-1) if f.ndim == 4 else f
        n, h, w = g.shape
        return g[:, :h - h % 16, :w - w % 16].reshape(n, 16, h // 16, 16, w // 16).mean((2, 4)).reshape(n, -1) / 255.0
    if kind in ("mobilenetv3", "resnet50"):   # run 135: photo-trained encoders, cached on disk per episode
        c = Path("runs") / f"feat_{kind}_{Path(npz_dir).name}" / f"ep_{e['idx']:04d}.npy"
        if not c.exists():
            global _ENC
            if _ENC.get(kind) is None:
                from pretrained import Encoder
                _ENC[kind] = Encoder(kind)
            c.parent.mkdir(parents=True, exist_ok=True)
            np.save(c, _ENC[kind](list(e[FRAMES])).astype(np.float16))
        return np.load(c).astype(np.float32)
    return np.load(Path("runs") / f"vjepa2_{Path(npz_dir).name}" / f"ep_{e['idx']:04d}.npy").astype(np.float32)


def split(eps):
    clean = [e for e in eps if e["trap"] == "none"]
    return clean[:30], clean[30:], [e for e in eps if e["trap"] != "none" and e["labels"]]


def pairs(sessions, F):
    X, Y = [], []
    for e in sessions:
        f = F(e)
        for t in range(1, len(f)):
            X.append(np.concatenate([f[t - 1], act_vec(e["log"][t])]))
            Y.append(f[t])
    return torch.tensor(np.array(X)), torch.tensor(np.array(Y))


def train(X, Y, steps=3000):
    torch.manual_seed(0)
    mu, sd = Y.mean(0), Y.std(0) + 1e-6
    net = torch.nn.Sequential(torch.nn.Linear(X.shape[1], 512), torch.nn.GELU(), torch.nn.Linear(512, Y.shape[1]))
    opt = torch.optim.Adam(net.parameters(), 1e-3)
    for i in range(steps):
        idx = torch.randint(0, len(X), (256,))
        loss = ((net(X[idx]) - (Y[idx] - mu) / sd) ** 2).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    return lambda x: net(x) * sd + mu


@torch.no_grad()
def surprise(model, e, F):
    f = F(e)
    x = torch.tensor(np.array([np.concatenate([f[t - 1], act_vec(e["log"][t])]) for t in range(1, len(f))]))
    p = model(x).numpy()
    y = f[1:]
    cos = (p * y).sum(1) / (np.linalg.norm(p, axis=1) * np.linalg.norm(y, axis=1) + 1e-9)
    return np.concatenate([[0.0], 1 - cos])


def main(out_dir, *args):
    kind = next(a.split("=")[1] for a in args if a.startswith("--feat="))
    mx = int(next((a.split("=")[1] for a in args if a.startswith("--max-eps=")), 0))
    specs = [a for a in args if "=" in a and not a.startswith("--")]
    (tn, tp), (gn, gp) = [s.split("=", 1) for s in specs]
    tr_eps, tg_eps = load(*tp.split(":")), load(*gp.split(":"))
    if mx:   # plumbing only: keep the first mx episodes of each kind
        cut = lambda eps: [e for k in sorted({x["trap"] for x in eps}) for e in [x for x in eps if x["trap"] == k][:max(mx, 31 if k == "none" else 0)]]
        tr_eps, tg_eps = cut(tr_eps), cut(tg_eps)
    Ftr = lambda e: feats(e, kind, tp.split(":")[0])
    Ftg = lambda e: feats(e, kind, gp.split(":")[0])
    warm_tr, _, _ = split(tr_eps)
    warm, clean, trap = split(tg_eps)
    model = train(*pairs(warm_tr, Ftr))
    T = float(np.percentile(np.concatenate([surprise(model, e, Ftg) for e in warm]), 99))
    wm = lambda e: runs_to_events(surprise(model, e, Ftg) > T)
    r_wm = evaluate([wm(e) for e in trap], trap, [wm(e) for e in clean], clean)
    det = StuckDetector()
    det.warm_up((e[FRAMES], e["log"]) for e in warm)

    def rules(e):
        det.reset()
        return runs_to_events(np.array([det.update(f, a)["alarm"] for f, a in zip(e[FRAMES], e["log"])]))
    ru_t, ru_c = [rules(e) for e in trap], [rules(e) for e in clean]
    r_ru = evaluate(ru_t, trap, ru_c, clean)

    def mask(evs, n):   # events -> per-step alarm mask
        m = np.zeros(n, bool)
        for ev in evs:
            m[ev["start"]:ev["end"] + 1] = True
        return m
    wm_t, wm_c = [wm(e) for e in trap], [wm(e) for e in clean]
    hy = lambda e, a, b: runs_to_events(mask(a, len(e["log"])) | mask(b, len(e["log"])))   # run 136: rules OR world model
    hy_t, hy_c = [hy(e, a, b) for e, a, b in zip(trap, ru_t, wm_t)], [hy(e, a, b) for e, a, b in zip(clean, ru_c, wm_c)]
    r_hy = evaluate(hy_t, trap, hy_c, clean)
    per = {}
    for name, ev in (("rules", ru_t), ("world_model", wm_t), ("hybrid", hy_t)):
        hits = per_session(ev, trap)
        per[name] = {k: sum(h[2] for e, h in zip(trap, hits) if e["trap"] == k) / max(1, sum(h[1] for e, h in zip(trap, hits) if e["trap"] == k))
                     for k in sorted({e["trap"] for e in trap})}
    res = {"features": kind, "train": tn, "target": gn, "threshold": T, "plumbing_only": kind == "pixels" or bool(mx),
           "world_model": {k: r_wm[k] for k in ("recall_all", "false_alarms_per_100_steps", "precision")},
           "rules": {k: r_ru[k] for k in ("recall_all", "false_alarms_per_100_steps", "precision")},
           "hybrid": {k: r_hy[k] for k in ("recall_all", "false_alarms_per_100_steps", "precision")}, "per_fault": per}
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / f"feat_world_{tn}_to_{gn}.json".replace(" ", "_")).write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
