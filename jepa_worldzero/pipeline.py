"""End-to-end pipeline: simulate -> train -> calibrate -> evaluate -> report."""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import torch

from .config import Config, load_config
from .data.episodes import make_split
from .eval.metrics import summarize
from .eval.report import plot_timeline, plot_training, write_report
from .models.predictor import build_predictor
from .scoring.scorer import Calibration, calibrate, detect, pixel_baseline_scores, step_scores
from .train import evaluate_prediction, train_predictor_frozen, train_tiny_jepa

SEED_BASE = {"train": 0, "val": 100_000, "test_bug": 200_000, "test_clean": 300_000}


def build_data(cfg: Config) -> dict[str, list[dict]]:
    T = cfg.episode_len
    seeds = lambda split, n: [cfg.seed * 1_000_000 + SEED_BASE[split] + i for i in range(n)]  # noqa: E731
    return {
        "train": make_split(seeds("train", cfg.n_train), T),
        "val": make_split(seeds("val", cfg.n_val), T),
        "test_bug": make_split(seeds("test_bug", cfg.n_test_bug), T, n_bugs=cfg.bugs_per_episode),
        "test_clean": make_split(seeds("test_clean", cfg.n_test_clean), T),
    }


def load_encoder(cfg: Config, state: dict | None = None):
    if cfg.encoder == "tiny":
        from .encoders.tiny import TinyEncoder, TinyEncoderNet

        net = TinyEncoderNet(cfg.latent_dim)
        if state is not None:
            net.load_state_dict(state)
        return TinyEncoder(net, cfg.device)
    if cfg.encoder == "vjepa2":
        from .encoders.vjepa2 import VJEPA2Encoder

        return VJEPA2Encoder(cfg.vjepa_model, cfg.device, cfg.vjepa_clip_frames)
    raise ValueError(cfg.encoder)


def save_checkpoint(path: Path, cfg: Config, encoder, pred, cal: Calibration) -> None:
    torch.save({
        "config": cfg.to_dict(),
        "encoder": encoder.net.state_dict() if cfg.encoder == "tiny" else None,
        "predictor": pred.state_dict(),
        "calibration": cal.to_dict(),
    }, path)


def load_checkpoint(path: str, device: str = "cpu"):
    ck = torch.load(path, map_location=device, weights_only=False)
    cfg = load_config(**{**ck["config"], "device": device})
    encoder = load_encoder(cfg, ck["encoder"])
    pred = build_predictor(cfg.predictor, encoder.dim, cfg.context, cfg.hidden).to(device)
    pred.load_state_dict(ck["predictor"]); pred.eval()
    return cfg, encoder, pred, Calibration(**ck["calibration"])


def score_frames(cfg: Config, encoder, pred, frames: np.ndarray, actions: np.ndarray | None) -> dict:
    Z, fidx = encoder.encode_episode(frames)
    return step_scores(Z, fidx, actions, pred, cfg.context, frames, cfg.unresp_window, cfg.device)


def score_video(video: str, checkpoint: str, device: str = "cpu") -> dict:
    """Score a raw .mp4 (no input log) and return a JSON-able timeline."""
    from .data.video import read_video

    cfg, encoder, pred, cal = load_checkpoint(checkpoint, device)
    frames, fps = read_video(video, size=64 if cfg.encoder == "tiny" else 256, fps=cfg.fps)
    s = score_frames(cfg, encoder, pred, frames, None)
    events = detect(s, cal, cfg.context, merge_gap=cfg.merge_gap, fps=fps)
    return {"video": str(video), "fps": fps, "n_frames": int(len(frames)), "events": events}


def run(cfg: Config, log=print) -> dict:
    t0 = time.time()
    out = Path(cfg.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    log(f"[1/6] simulating episodes -> {out}")
    data = build_data(cfg)

    log(f"[2/6] training ({cfg.encoder} encoder, {cfg.predictor} predictor)")
    init_pred = None
    if cfg.encoder == "tiny":
        encoder, init_pred, history = train_tiny_jepa(cfg, data["train"], data["val"], log)
        log(f"      stage 2: predictor fine-tune on frozen encoder latents ({cfg.predictor_steps} steps)")
    else:
        encoder, history = load_encoder(cfg), []
    lat = []
    for ep in data["train"]:
        Z, fidx = encoder.encode_episode(ep["frames"])
        lat.append((Z, ep["actions"][fidx]))
    pred, hist2 = train_predictor_frozen(cfg, lat, log, init=init_pred,
                                         steps=cfg.predictor_steps if cfg.encoder == "tiny" else cfg.steps)
    del lat
    log(f"      after stage 2: {evaluate_prediction(encoder, pred, data['val'][:8], cfg.context, cfg.device)}")

    log("[3/6] calibrating thresholds on clean footage")
    K = cfg.context
    val_s = [score_frames(cfg, encoder, pred, e["frames"], e["actions"]) for e in data["val"]]
    cal = calibrate(val_s, cfg.quantile, cfg.cut_threshold, K, cfg.stagnation_min_len, cfg.calib_cut_threshold)
    pix_cal = calibrate([pixel_baseline_scores(e["frames"]) for e in data["val"]], cfg.quantile,
                        cfg.cut_threshold, 1, cfg.stagnation_min_len, cfg.calib_cut_threshold)
    save_checkpoint(out / "checkpoint.pt", cfg, encoder, pred, cal)
    log(f"      surprise>{cal.surprise:.2f}  velocity<{cal.velocity:.2e} for >={cal.stagnation_len} steps  "
        f"unresponsive>{cal.unresponsive:.2e}")

    log("[4/6] scoring test episodes")
    bug = data["test_bug"]; clean = data["test_clean"]
    s_bug = [score_frames(cfg, encoder, pred, e["frames"], e["actions"]) for e in bug]
    s_clean = [score_frames(cfg, encoder, pred, e["frames"], e["actions"]) for e in clean]
    s_bug_raw = [score_frames(cfg, encoder, pred, e["frames"], None) for e in bug]
    s_clean_raw = [score_frames(cfg, encoder, pred, e["frames"], None) for e in clean]
    p_bug = [pixel_baseline_scores(e["frames"]) for e in bug]
    p_clean = [pixel_baseline_scores(e["frames"]) for e in clean]
    n_clean_frames = sum(len(e["frames"]) for e in clean)

    variants = {
        "Pixel-difference baseline (no learning)": (p_bug, p_clean, pix_cal, 1, ("surprise", "stagnation"), True),
        "Surprise only, no scene-cut suppression": (s_bug, s_clean, cal, K, ("surprise",), False),
        "Surprise only": (s_bug, s_clean, cal, K, ("surprise",), True),
        "Stagnation only": (s_bug, s_clean, cal, K, ("stagnation",), True),
        "Unresponsive only": (s_bug, s_clean, cal, K, ("unresponsive",), True),
        "Surprise + stagnation": (s_bug, s_clean, cal, K, ("surprise", "stagnation"), True),
        "Full model (with input log)": (s_bug, s_clean, cal, K, ("surprise", "stagnation", "unresponsive"), True),
        "Full model, raw video (no input log)": (s_bug_raw, s_clean_raw, cal, K,
                                                 ("surprise", "stagnation", "unresponsive"), True),
    }
    results, full_events = {}, None
    for name, (sb, sc, c, k, dets, sup) in variants.items():
        ev_b = [detect(s, c, k, dets, sup, cfg.merge_gap, cfg.fps) for s in sb]
        ev_c = [detect(s, c, k, dets, sup, cfg.merge_gap, cfg.fps) for s in sc]
        results[name] = summarize(list(zip(ev_b, [e["labels"] for e in bug])), ev_c, n_clean_frames,
                                  cfg.fps, cfg.tolerance)
        if name.startswith("Full model (with"):
            full_events = ev_b
        log(f"      {name:42s} recall {results[name]['recall_all']:.2f} precision "
            f"{results[name]['precision']:.2f} FA/min {results[name]['false_alarms_per_min_clean']:.2f}")
    pred_eval = evaluate_prediction(encoder, pred, clean, K, cfg.device)

    log("[5/6] demo: write a buggy episode to .mp4 and score it as a raw video")
    demo = None
    try:
        from .data.video import write_video

        write_video(bug[0]["frames"], str(out / "demo_bug.mp4"), cfg.fps)
        res = score_video(str(out / "demo_bug.mp4"), str(out / "checkpoint.pt"), cfg.device)
        res["ground_truth"] = bug[0]["labels"]
        (out / "demo_bug.json").write_text(json.dumps(res, indent=2))
        demo = {"command": f"jwz score {out / 'demo_bug.mp4'} --checkpoint {out / 'checkpoint.pt'}", "result": res}
    except Exception as exc:  # ffmpeg missing etc.
        log(f"      demo skipped: {exc}")

    log("[6/6] writing report")
    plot_training(history, out / "training.png")
    timelines = []
    for i in range(min(3, len(bug))):
        fn = f"timeline_{i}.png"
        types = ", ".join(lab["type"] for lab in bug[i]["labels"])
        plot_timeline(bug[i], s_bug[i], full_events[i], cal, out / fn, f"Test episode {i}: injected {types}")
        timelines.append(fn)
    runtime = time.time() - t0
    (out / "results.json").write_text(json.dumps(
        {"results": results, "prediction": pred_eval, "calibration": cal.to_dict(),
         "history": history, "config": cfg.to_dict(), "runtime_s": runtime}, indent=2))
    report = write_report(out, cfg, results, pred_eval, cal, history, timelines, demo, runtime)
    log(f"done in {runtime / 60:.1f} min -> {report}")
    return {"results": results, "prediction": pred_eval, "report": str(report)}
