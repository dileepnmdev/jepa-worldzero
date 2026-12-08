"""Held-out website test: train on website A, test on website B (never seen in training).

Website A = look-alike data v3 (`runs/agent_*_v3`), website B = theme "b" (`runs/agent_*_b`:
clean 0-59, traps 60-119). Two ways to set alarm thresholds, both without trap labels:
  * zero-shot:  thresholds from website A's clean calibration sessions (90-119), nothing from B;
  * warm-up:    thresholds from 30 normal sessions on website B (0-29), like watching a new site
                for a few minutes before switching alarms on.
Clean test on B = sessions 30-59 (false alarms); traps = 60-119. Novelty memorises website A's
screens; the world model is trained on website A (same settings as world_model.py).

Multi-site training: pass `--extra NPZ_DIR:RAW_DIR` (repeatable) to add every clean session in those
folders (other websites) to the training data of novelty and the world model. Site B stays held out.

Usage: PYTHONPATH=.:agentsim python agentsim/cross_site.py runs/agent_npz_v3 runs/agent_raw_v3 \
           runs/agent_npz_b runs/agent_raw_b reports/agent-cross-site [3000 1500] [--extra runs/agent_npz_c:runs/agent_raw_c ...]
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

from baselines import hash_mask, repeat_mask
from common import HARD, evaluate, load_range, load_split, runs_to_events, table
from jepa_worldzero.config import Config
from jepa_worldzero.pipeline import score_frames
from jepa_worldzero.scoring.scorer import calibrate, detect
from jepa_worldzero.train import evaluate_prediction, train_predictor_frozen, train_tiny_jepa
from novelty import Novelty

SIGNALS = ("surprise", "stagnation", "unresponsive")
Q = 0.995


def main(a_npz, a_raw, b_npz, b_raw, out_dir, steps=3000, pred_steps=1500, extra=()):
    t0 = time.time()
    train, calib_a = load_split(a_npz, a_raw, "train"), load_split(a_npz, a_raw, "calibrate")
    for spec in extra:
        npz, raw = spec.split(":")
        n = len(list(Path(npz).glob("ep_*.npz")))
        train += [e for e in load_range(npz, raw, range(n)) if not e["labels"]]
    print(f"training sessions: {len(train)} (site A 90 + {len(train) - 90} from other sites)", flush=True)
    calib_b, clean_b, trap_b = (load_range(b_npz, b_raw, r) for r in (range(0, 30), range(30, 60), range(60, 120)))
    ev = lambda mt, mc: evaluate([runs_to_events(m) for m in mt], trap_b, [runs_to_events(m) for m in mc], clean_b)  # noqa: E731
    rows = {}

    rows["Screen-hash (no training)"] = ev([hash_mask(e, 2, 3) for e in trap_b], [hash_mask(e, 2, 3) for e in clean_b])
    rows["Screen-hash + repetition (no training)"] = ev(
        [hash_mask(e, 2, 3) | repeat_mask(e, 3, 4) for e in trap_b], [hash_mask(e, 2, 3) | repeat_mask(e, 3, 4) for e in clean_b])

    nov = Novelty(train)
    st, sc = [nov.scores(e["frames"]) for e in trap_b], [nov.scores(e["frames"]) for e in clean_b]
    for name, cal in (("zero-shot", calib_a), ("warm-up on B", calib_b)):
        thr = float(np.quantile(np.concatenate([nov.scores(e["frames"]) for e in cal]), Q))
        rows[f"Novelty, memory of training sites ({name})"] = ev([s > thr for s in st], [s > thr for s in sc])

    cfg = Config(encoder="tiny", predictor="conv", steps=steps, predictor_steps=pred_steps, fps=1, tolerance=1,
                 merge_gap=1, stagnation_min_len=3, unresp_window=3, seed=0, cut_threshold=0.5, calib_cut_threshold=0.5)
    log = lambda m: print(m, flush=True)  # noqa: E731
    enc, init_pred, _ = train_tiny_jepa(cfg, train, calib_a, log)
    lat = [(z, e["actions"][f]) for e in train for z, f in [enc.encode_episode(e["frames"])]]
    pred, _ = train_predictor_frozen(cfg, lat, log, init=init_pred, steps=pred_steps)
    pred_a = evaluate_prediction(enc, pred, load_split(a_npz, a_raw, "clean_test"), cfg.context, cfg.device)
    pred_b = evaluate_prediction(enc, pred, clean_b, cfg.context, cfg.device)
    K = cfg.context
    S = lambda eps, act: [score_frames(cfg, enc, pred, e["frames"], e["actions"] if act else None) for e in eps]  # noqa: E731
    for act, tag in ((False, "screen only"), (True, "+ actions")):
        s_t, s_c = S(trap_b, act), S(clean_b, act)
        for name, cal_eps in (("zero-shot", calib_a), ("warm-up on B", calib_b)):
            cal = calibrate(S(cal_eps, act), Q, cfg.cut_threshold, K, cfg.stagnation_min_len, cfg.calib_cut_threshold)
            d = lambda ss: [detect(s, cal, K, SIGNALS, True, cfg.merge_gap, cfg.fps) for s in ss]  # noqa: E731
            rows[f"World model, {tag} ({name})"] = evaluate(d(s_t), trap_b, d(s_c), clean_b)

    runtime = (time.time() - t0) / 60
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt = ["# Held-out website: trained on site A, tested on site B", "",
           f"Calibration quantile {Q} (fixed in advance). Hard cases: {', '.join(HARD)}.",
           f"World-model prediction error: site A clean test {json.dumps(pred_a)}; site B clean test {json.dumps(pred_b)}.",
           f"Training sessions: {len(train)} (site A + {len(extra)} other sites: {', '.join(extra) or 'none'}).",
           f"Runtime {runtime:.0f} min.", "", table(rows)]
    (out / "cross_site.md").write_text("\n".join(txt) + "\n")
    (out / "cross_site.json").write_text(json.dumps({"main": rows, "prediction_site_a": pred_a, "prediction_site_b": pred_b,
                                                     "train_sessions": len(train), "extra_sites": list(extra),
                                                     "runtime_min": runtime}, indent=1, default=float))
    print(table(rows))
    print(f"prediction A {pred_a}  B {pred_b}  runtime {runtime:.1f} min")


if __name__ == "__main__":
    a, extra = [], []
    it = iter(sys.argv[1:])
    for x in it:
        if x == "--extra":
            extra.append(next(it))
        else:
            a.append(x)
    main(*a[:5], *(int(x) for x in a[5:7]), extra=extra)
