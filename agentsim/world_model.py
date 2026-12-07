"""Step 4: the existing tiny JEPA world model on agent sessions, compared with the baselines.

Agent action tokens (0 wait, 1 click, 2 type, 3 scroll, 4 navigate, 5 key) already fit the
model's vocabulary (N_ACTION_TOKENS=7, 6 = unknown), so the game pipeline is unchanged.
"wait" (0) plays the role of NOOP for the "unresponsive" signal.

Split (agentsim/common.py): train on clean 0-89, calibrate on clean 90-119, false alarms on
clean 120-149, recall on trap 150-209. Thresholds come from clean calibration data only;
several calibration quantiles are reported (an operating curve), none chosen on test.

Usage: PYTHONPATH=.:agentsim python agentsim/world_model.py runs/agent_npz runs/agent_raw reports/agent-world-model
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import torch

from baselines import hash_mask, repeat_mask
from common import HARD, evaluate, load_split, runs_to_events, table
from jepa_worldzero.config import Config
from jepa_worldzero.pipeline import score_frames
from jepa_worldzero.scoring.scorer import calibrate, detect
from jepa_worldzero.train import evaluate_prediction, train_predictor_frozen, train_tiny_jepa

SIGNALS = ("surprise", "stagnation", "unresponsive")


def main(npz_dir: str, raw_dir: str, out_dir: str, steps: int = 3000, pred_steps: int = 1500) -> None:
    t0 = time.time()
    torch.set_num_threads(max(1, torch.get_num_threads()))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    cfg = Config(encoder="tiny", predictor="conv", steps=steps, predictor_steps=pred_steps, fps=1,
                 tolerance=1, merge_gap=1, stagnation_min_len=3, unresp_window=3, seed=0,
                 # Web pages always change a little (clock, banner); count only a change of more than
                 # half the screen as a page change. Chosen from clean calibration data, not test.
                 cut_threshold=0.5, calib_cut_threshold=0.5)
    train, calib = load_split(npz_dir, raw_dir, "train"), load_split(npz_dir, raw_dir, "calibrate")
    clean, trap = load_split(npz_dir, raw_dir, "clean_test"), load_split(npz_dir, raw_dir, "trap_test")

    log = lambda m: print(m, flush=True)  # noqa: E731
    encoder, init_pred, history = train_tiny_jepa(cfg, train, calib, log)
    lat = []
    for ep in train:
        Z, fidx = encoder.encode_episode(ep["frames"])
        lat.append((Z, ep["actions"][fidx]))
    pred, _ = train_predictor_frozen(cfg, lat, log, init=init_pred, steps=pred_steps)
    pred_eval = evaluate_prediction(encoder, pred, clean, cfg.context, cfg.device)
    log(f"prediction on clean test: {pred_eval}")

    K = cfg.context
    sc = lambda eps, act: [score_frames(cfg, encoder, pred, e["frames"], e["actions"] if act else None) for e in eps]  # noqa: E731
    s_cal, s_clean, s_trap = sc(calib, True), sc(clean, True), sc(trap, True)
    r_clean, r_trap = sc(clean, False), sc(trap, False)

    rows, curve = {}, {}
    for q in (0.99, 0.995, 0.999):
        cal = calibrate(s_cal, q, cfg.cut_threshold, K, cfg.stagnation_min_len, cfg.calib_cut_threshold)
        def run(st, scn, dets):
            et = [detect(s, cal, K, dets, True, cfg.merge_gap, cfg.fps) for s in st]
            ec = [detect(s, cal, K, dets, True, cfg.merge_gap, cfg.fps) for s in scn]
            return evaluate(et, trap, ec, clean, cfg.tolerance)
        variants = {
            f"World model, screen only (q={q})": run(r_trap, r_clean, SIGNALS),
            f"World model + actions (q={q})": run(s_trap, s_clean, SIGNALS),
            f"  surprise only (q={q})": run(s_trap, s_clean, ("surprise",)),
            f"  stagnation only (q={q})": run(s_trap, s_clean, ("stagnation",)),
            f"  unresponsive only (q={q})": run(s_trap, s_clean, ("unresponsive",)),
        }
        curve[q] = variants
        if q == 0.995:
            rows.update({k: v for k, v in variants.items() if not k.startswith("  ")})
            detail = variants

    base = lambda f: evaluate([runs_to_events(f(e)) for e in trap], trap, [runs_to_events(f(e)) for e in clean], clean)  # noqa: E731
    rows["Baseline: screen-hash (h=2, N=3)"] = base(lambda e: hash_mask(e, 2, 3))
    rows["Baseline: action repetition (k=3, W=4)"] = base(lambda e: repeat_mask(e, 3, 4))
    rows["Baseline: both combined"] = base(lambda e: hash_mask(e, 2, 3) | repeat_mask(e, 3, 4))

    runtime = (time.time() - t0) / 60
    txt = ["# Step 4: world model vs simple baselines", "",
           f"Calibration quantile 0.995 (fixed before looking at test). Hard cases: {', '.join(HARD)}.",
           f"Prediction quality on clean test: {json.dumps(pred_eval)}. Runtime {runtime:.0f} min.", "",
           table(rows), "", "## Signals separately (q=0.995, with actions)", "", table(detail), "",
           "## Operating curve (all calibration quantiles)", ""]
    for q, v in curve.items():
        txt += [f"### q={q}", "", table(v), ""]
    (out / "world_model.md").write_text("\n".join(txt) + "\n")
    (out / "world_model.json").write_text(json.dumps(
        {"main": rows, "curve": {str(q): v for q, v in curve.items()}, "prediction": pred_eval,
         "history": history, "config": cfg.to_dict(), "runtime_min": runtime}, indent=1, default=float))
    print(table(rows))
    print(f"runtime {runtime:.1f} min")


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], a[2], *(int(x) for x in a[3:5]))
