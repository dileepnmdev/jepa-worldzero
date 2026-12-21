"""Run 98 (BACKLOG item 1, slice 3, pre-registered in commit 4de1c35): the held-out website test of cross_site.py with
a frozen pretrained encoder in place of the tiny one.

Encoder: MobileNetV3 (ImageNet, agentsim/pretrained.py) spatial feature map of the 256x256 screen -> [960, 8, 8];
channels reduced to 64 by PCA fitted on site A's training screens only. The conv predictor (context 2) is trained from
scratch on site A (3,000 steps). Scoring, quantile 0.995, zero-shot / warm-up-on-B thresholds exactly as cross_site.py.

    PYTHONPATH=.:agentsim python agentsim/cross_site_pretrained.py runs/agent_npz_v3 runs/agent_raw_v3 \
        runs/agent_npz_b runs/agent_raw_b reports/agent-cross-site-pretrained [3000] [--extra NPZ:RAW ...]
Run 100: --site-norm (BACKLOG item 1 slice 4): each PCA channel is standardised per site, site A (and --extra sites)
with the stats of the training screens, site B with the stats of its 30 warm-up sessions (normal use only).
Run 99: --extra adds every clean session of other sites to training (predictor and PCA), as cross_site.py --extra.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

from common import HARD, evaluate, load_range, runs_to_events, table
from jepa_worldzero.config import Config
from jepa_worldzero.pipeline import score_frames
from jepa_worldzero.scoring.scorer import calibrate, detect
from jepa_worldzero.train import evaluate_prediction, train_predictor_frozen
from pretrained import MEAN, STD, Encoder

SIGNALS = ("surprise", "stagnation", "unresponsive")
Q = 0.995


class FrozenSpatial:
    """encode_episode(frames64) -> (Z [T, 64, 8, 8], arange(T)); maps are precomputed from the 256x256 copies."""

    def __init__(self, dim: int = 64):
        self.net = Encoder("mobilenetv3").model
        self.dim, self.maps, self.pca = dim, {}, None

    @staticmethod
    def key(frames64):
        return hashlib.sha1(np.ascontiguousarray(frames64).tobytes()).digest()

    @torch.no_grad()
    def raw(self, f256, batch=64):
        out = []
        for i in range(0, len(f256), batch):
            x = (f256[i:i + batch].astype(np.float32) / 255 - MEAN) / STD
            out.append(self.net.forward_features(torch.from_numpy(x.transpose(0, 3, 1, 2).copy())).numpy())
        return np.concatenate(out).astype(np.float32)   # [T, 960, 8, 8]

    def fit_pca(self, raws):
        x = np.concatenate([r.transpose(0, 2, 3, 1).reshape(-1, r.shape[1]) for r in raws])
        self.mu = x.mean(0)
        _, _, vt = np.linalg.svd(x[np.random.default_rng(0).choice(len(x), min(len(x), 60000), replace=False)] - self.mu,
                                 full_matrices=False)
        self.pca = vt[:self.dim]

    def add(self, e, raw):
        z = np.einsum("tchw,dc->tdhw", raw - self.mu[None, :, None, None], self.pca).astype(np.float32)
        self.maps[self.key(e["frames"])] = z

    def encode_episode(self, frames):
        return self.maps[self.key(frames)], np.arange(len(frames))


def with256(npz, raw, idxs):
    eps = load_range(npz, raw, idxs)
    for e in eps:
        e["f256"] = np.load(Path(npz) / f"ep_{e['idx']:04d}.npz")["frames256"]
    return eps


def standardise(enc, src, dst):
    z = np.concatenate([enc.encode_episode(e["frames"])[0] for e in src])
    mu, sd = z.mean((0, 2, 3), keepdims=True)[0], z.std((0, 2, 3), keepdims=True)[0] + 1e-6
    for e in dst:
        k = enc.key(e["frames"])
        enc.maps[k] = ((enc.maps[k] - mu) / sd).astype(np.float32)


def main(a_npz, a_raw, b_npz, b_raw, out_dir, steps=3000, extra=(), site_norm=False):
    t0 = time.time()
    log = lambda m: print(m, flush=True)  # noqa: E731
    train, calib_a, test_a = (with256(a_npz, a_raw, r) for r in (range(0, 90), range(90, 120), range(120, 150)))
    for spec in extra:
        npz, raw = spec.split(":")
        train += [e for e in with256(npz, raw, range(len(list(Path(npz).glob("ep_*.npz"))))) if not e["labels"]]
    log(f"training sessions: {len(train)}")
    calib_b, clean_b, trap_b = (with256(b_npz, b_raw, r) for r in (range(0, 30), range(30, 60), range(60, 120)))
    enc = FrozenSpatial()
    raws = {id(e): enc.raw(e["f256"]) for e in train}
    enc.fit_pca(list(raws.values()))
    for e in train:
        enc.add(e, raws.pop(id(e)))
    for e in calib_a + test_a + calib_b + clean_b + trap_b:
        enc.add(e, enc.raw(e["f256"]))
        del e["f256"]
    for e in train:
        del e["f256"]
    log(f"encoded all screens in {(time.time() - t0) / 60:.1f} min")
    if site_norm:
        standardise(enc, calib_b, calib_b + clean_b + trap_b)   # B first: its stats come from B's warm-up only
        standardise(enc, train, train + calib_a + test_a)
    cfg = Config(encoder="tiny", predictor="conv", steps=steps, predictor_steps=steps, fps=1, tolerance=1,
                 merge_gap=1, stagnation_min_len=3, unresp_window=3, seed=0, cut_threshold=0.5, calib_cut_threshold=0.5)
    lat = [(z, e["actions"][f]) for e in train for z, f in [enc.encode_episode(e["frames"])]]
    pred, _ = train_predictor_frozen(cfg, lat, log, steps=steps)
    pred_a = evaluate_prediction(enc, pred, test_a, cfg.context, cfg.device)
    pred_b = evaluate_prediction(enc, pred, clean_b, cfg.context, cfg.device)
    K, rows = cfg.context, {}
    S = lambda eps, act: [score_frames(cfg, enc, pred, e["frames"], e["actions"] if act else None) for e in eps]  # noqa: E731
    for act, tag in ((False, "screen only"), (True, "+ actions")):
        s_t, s_c = S(trap_b, act), S(clean_b, act)
        for name, cal_eps in (("zero-shot", calib_a), ("warm-up on B", calib_b)):
            cal = calibrate(S(cal_eps, act), Q, cfg.cut_threshold, K, cfg.stagnation_min_len, cfg.calib_cut_threshold)
            d = lambda ss: [detect(s, cal, K, SIGNALS, True, cfg.merge_gap, cfg.fps) for s in ss]  # noqa: E731
            rows[f"Pretrained world model, {tag} ({name})"] = evaluate(d(s_t), trap_b, d(s_c), clean_b)
    runtime = (time.time() - t0) / 60
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = ["# Held-out website with a frozen pretrained encoder (MobileNetV3, ImageNet) + trained predictor (run 98)", "",
           f"Calibration quantile {Q} (fixed in advance). Hard cases: {', '.join(HARD)}. Same splits as reports/agent-cross-site.",
           f"Prediction error: site A clean test {json.dumps(pred_a)}; site B clean test {json.dumps(pred_b)}.",
           f"Training sessions: {len(train)} (site A + {len(extra)} other sites: {', '.join(extra) or 'none'}).",
           f"Per-site feature standardisation: {site_norm}. Predictor steps {steps}. Runtime {runtime:.0f} min.", "", table(rows)]
    (out / "cross_site_pretrained.md").write_text("\n".join(txt) + "\n")
    (out / "cross_site_pretrained.json").write_text(json.dumps({"main": rows, "prediction_site_a": pred_a,
                                                                "prediction_site_b": pred_b, "runtime_min": runtime,
                                                                "train_sessions": len(train), "extra_sites": list(extra), "site_norm": site_norm},
                                                               indent=1, default=float))
    print(table(rows))
    print(f"prediction A {pred_a}  B {pred_b}  runtime {runtime:.1f} min")


if __name__ == "__main__":
    a, extra, site_norm = [], [], False
    it = iter(sys.argv[1:])
    for x in it:
        if x == "--site-norm":
            site_norm = True
        elif x == "--extra":
            extra.append(next(it))
        else:
            a.append(x)
    main(*a[:5], *(int(x) for x in a[5:6]), extra=extra, site_norm=site_norm)
