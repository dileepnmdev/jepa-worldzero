"""Run 64 (BACKLOG item 5, slice 1, no adoption decision): the small world model trained and tested INSIDE one app.

cross_site.py showed it does not carry over to a new website. Here it is trained on normal sessions of the real app
(Datasette) from older recordings and tested on the honest-label recordings (`--goal-done 1`, seeds 56-58) of the same app.
Same model and settings as cross_site.py / world_model.py (tiny encoder, conv predictor, calibration quantile 0.995).

Training: normal sessions 0-89 of each TRAIN recording; the model's own calibration: normal sessions 90-119 of the first.
Test per recording: thresholds from its normal sessions 0-29 ("warm-up", as the shipped detector), false alarms on its
normal sessions 30-119, recall on its trap sessions 120-239. Also the prediction error on held-out normal sessions.

Usage: PYTHONPATH=.:agentsim python agentsim/inapp_world.py OUT_DIR TRAIN1[,TRAIN2...] TEST1[,TEST2...] [steps pred_steps]
       (each recording given as NPZ_DIR:RAW_DIR)
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import collections

from big_test_b import per_session
from common import evaluate, load_range
from jepa_worldzero.config import Config
from jepa_worldzero.pipeline import score_frames
from jepa_worldzero.scoring.scorer import calibrate, detect
from jepa_worldzero.train import evaluate_prediction, train_predictor_frozen, train_tiny_jepa

SIGNALS = ("surprise", "stagnation", "unresponsive")
Q = 0.995


def table(rows):
    faults = sorted({t for r in rows.values() for t in r["recall"]})
    pct = lambda x: "n/a" if x != x else f"{100 * x:.0f}%"  # noqa: E731
    out = ["| Detector | " + " | ".join(faults) + " | All | Precision | False alarms /100 steps | Median delay |",
           "|" + "---|" * (len(faults) + 5)]
    for name, r in rows.items():
        out.append(f"| {name} | " + " | ".join(pct(r["recall"].get(t, float("nan"))) for t in faults) +
                   f" | **{pct(r['recall_all'])}** | {pct(r['precision'])} | {r['false_alarms_per_100_steps']:.2f} | "
                   f"{r['median_delay_steps']:.0f} |")
    return "\n".join(out)


def main(out_dir, trains, tests, steps=3000, pred_steps=1500):
    t0 = time.time()
    trains, tests = trains.split(","), tests.split(",")
    train = [e for spec in trains for e in load_range(*spec.split(":"), range(0, 90))]
    calib = load_range(*trains[0].split(":"), range(90, 120))
    print(f"training sessions: {len(train)}", flush=True)
    cfg = Config(encoder="tiny", predictor="conv", steps=steps, predictor_steps=pred_steps, fps=1, tolerance=1,
                 merge_gap=1, stagnation_min_len=3, unresp_window=3, seed=0, cut_threshold=0.5, calib_cut_threshold=0.5)
    log = lambda m: print(m, flush=True)  # noqa: E731
    enc, init_pred, _ = train_tiny_jepa(cfg, train, calib, log)
    lat = [(z, e["actions"][f]) for e in train for z, f in [enc.encode_episode(e["frames"])]]
    pred, _ = train_predictor_frozen(cfg, lat, log, init=init_pred, steps=pred_steps)
    K = cfg.context
    res = {"train": trains, "train_sessions": len(train), "tests": {}}
    lines = ["# Small world model trained and tested inside one app (run 64)", "",
             f"Trained on normal sessions 0-89 of {', '.join(trains)} ({len(train)} sessions). Calibration quantile {Q}.", ""]
    for spec in tests:
        warm, clean, trap = (load_range(*spec.split(":"), r) for r in (range(0, 30), range(30, 120), range(120, 240)))
        trap = [e for e in trap if e["labels"]]
        pe = evaluate_prediction(enc, pred, clean, cfg.context, cfg.device)
        rows = {}
        for act, tag in ((False, "screen only"), (True, "+ actions")):
            S = lambda eps: [score_frames(cfg, enc, pred, e["frames"], e["actions"] if act else None) for e in eps]  # noqa: E731
            cal = calibrate(S(warm), Q, cfg.cut_threshold, K, cfg.stagnation_min_len, cfg.calib_cut_threshold)
            d = lambda ss: [detect(s, cal, K, SIGNALS, True, cfg.merge_gap, cfg.fps) for s in ss]  # noqa: E731
            et = d(S(trap))
            r = evaluate(et, trap, d(S(clean)), clean)
            per = collections.defaultdict(lambda: [0, 0])   # per real-app fault (evaluate's dict only knows the practice faults)
            for e, h in zip(trap, per_session(et, trap)):
                per[e["trap"]][0] += h[2]
                per[e["trap"]][1] += h[1]
            r["recall"] = {t: a / b for t, (a, b) in sorted(per.items())}
            rows[f"World model, {tag} (warm-up)"] = r
        res["tests"][spec] = {"rows": rows, "prediction_clean": pe}
        lines += [f"## {spec}", "", f"Prediction error, held-out normal sessions: {json.dumps(pe)}", "", table(rows), ""]
    res["runtime_min"] = (time.time() - t0) / 60
    lines.append(f"Runtime {res['runtime_min']:.0f} min.")
    o = Path(out_dir)
    o.mkdir(parents=True, exist_ok=True)
    (o / "inapp_world.md").write_text("\n".join(lines) + "\n")
    (o / "inapp_world.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(lines))


if __name__ == "__main__":
    a = sys.argv[1:]
    main(*a[:3], *(int(x) for x in a[3:5]))
