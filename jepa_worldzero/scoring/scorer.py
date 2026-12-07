"""Turn latents into bug events.

Per-step signals (step i compares latent i with the past):
  * ``surprise``   1 - cos(ẑ_i, z_i): the world did something the model did not
                   expect (teleports, clipping, broken visuals).
  * ``velocity``   1 - cos(z_{i-1}, z_i); long runs near zero = ``stagnation``
                   (freezes, hangs). Prediction error alone misses these: a frozen
                   screen is *easy* to predict.
  * ``unresponsive`` d(z_i, ẑ_i | a) - d(z_i, ẑ_i | noop), windowed: the outcome
                   looks like "no input" although the player pressed something the
                   model believes matters (input-ignored soft-locks). Needs actions.

Thresholds are calibrated per game on clean footage (:func:`calibrate`), and
steps around scene cuts (level loads, camera cuts) are suppressed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass

import numpy as np

from ..sim.platformer import NOOP, UNKNOWN
from ..train import cosine_error, predict_all

DETECTORS = ("surprise", "stagnation", "unresponsive")


# ----------------------------------------------------------------- signals
def color_hist_diff(frames: np.ndarray, frame_idx: np.ndarray, bins: int = 16) -> np.ndarray:
    """Per-step colour-histogram distance in [0, 1] between consecutive latents' frames."""
    f = frames[frame_idx]
    q = (f.astype(np.int32) * bins) // 256  # [N, H, W, 3]
    hists = np.stack([np.stack([np.bincount(q[i, ..., c].ravel(), minlength=bins) for c in range(3)])
                      for i in range(len(f))]).astype(np.float32)
    hists /= hists.sum(-1, keepdims=True)
    d = np.zeros(len(f), np.float32)
    d[1:] = 0.5 * np.abs(hists[1:] - hists[:-1]).sum(-1).mean(-1)
    return d


def _window_mean(x: np.ndarray, w: int) -> np.ndarray:
    if w <= 1:
        return x
    k = np.ones(w) / w
    return np.convolve(x, k, mode="same")


def step_scores(Z: np.ndarray, frame_idx: np.ndarray, actions: np.ndarray | None, pred, K: int,
                frames: np.ndarray | None = None, unresp_window: int = 6, device: str = "cpu") -> dict:
    N = len(Z)
    A = actions[frame_idx] if actions is not None else np.full(N, UNKNOWN)
    surprise = np.zeros(N, np.float32)
    velocity = np.zeros(N, np.float32)
    unresp = np.zeros(N, np.float32)
    if N > K:
        zh = predict_all(pred, Z, A, K, device=device)
        surprise[K:] = cosine_error(zh, Z[K:])
        if actions is not None:
            zn = predict_all(pred, Z, A, K, last_action=NOOP, device=device)
            raw = cosine_error(zh, Z[K:]) - cosine_error(zn, Z[K:])
            pressed = ~np.isin(A[K - 1:N - 1], [NOOP, UNKNOWN])
            unresp[K:] = np.where(pressed, np.maximum(raw, 0), 0)
            unresp = _window_mean(unresp, unresp_window).astype(np.float32)
    velocity[1:] = cosine_error(Z[:-1], Z[1:])
    cut = color_hist_diff(frames, frame_idx) if frames is not None else np.zeros(N, np.float32)
    valid = np.arange(N) >= K
    return {"surprise": surprise, "velocity": velocity, "unresponsive": unresp, "cut": cut,
            "valid": valid, "frame_idx": np.asarray(frame_idx), "has_actions": actions is not None}


def pixel_baseline_scores(frames: np.ndarray) -> dict:
    """Naive baseline: mean absolute pixel change between frames (no learning)."""
    f = frames.astype(np.float32) / 255
    d = np.zeros(len(f), np.float32)
    d[1:] = np.abs(f[1:] - f[:-1]).mean((1, 2, 3))
    idx = np.arange(len(f))
    return {"surprise": d, "velocity": d, "unresponsive": np.zeros_like(d),
            "cut": color_hist_diff(frames, idx), "valid": idx >= 1, "frame_idx": idx, "has_actions": False}


# ------------------------------------------------------------- calibration
@dataclass
class Calibration:
    surprise: float
    velocity: float
    stagnation_len: int
    unresponsive: float
    cut: float

    def to_dict(self) -> dict:
        return asdict(self)


def suppression_mask(s: dict, cut_threshold: float, K: int) -> np.ndarray:
    cuts = np.flatnonzero(s["cut"] > cut_threshold)
    m = np.zeros(len(s["cut"]), bool)
    for c in cuts:
        m[max(0, c - 1): c + K + 2] = True
    return m


def _runs(mask: np.ndarray) -> list[tuple[int, int]]:
    """Contiguous True runs as half-open (start, end)."""
    if not mask.any():
        return []
    d = np.diff(np.concatenate([[0], mask.astype(np.int8), [0]]))
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


def calibrate(clean: list[dict], quantile: float, cut_threshold: float, K: int, min_stag_len: int) -> Calibration:
    """Pick per-game thresholds from scores on bug-free footage."""
    keep = [s["valid"] & ~suppression_mask(s, cut_threshold, K) for s in clean]
    cat = lambda k: np.concatenate([s[k][m] for s, m in zip(clean, keep)])  # noqa: E731
    vel_thr = float(np.quantile(cat("velocity"), 0.01))
    runs = [e - b for s, m in zip(clean, keep) for b, e in _runs((s["velocity"] < vel_thr) & m)]
    stag_len = max(min_stag_len, int(np.quantile(runs, quantile)) + 1 if runs else min_stag_len)
    unr = cat("unresponsive")
    return Calibration(
        surprise=float(np.quantile(cat("surprise"), quantile)),
        velocity=vel_thr,
        stagnation_len=stag_len,
        unresponsive=float(np.quantile(unr, quantile)) if unr.any() else float("inf"),
        cut=cut_threshold,
    )


# --------------------------------------------------------------- detection
def detect(s: dict, cal: Calibration, K: int, detectors=DETECTORS, suppress_cuts: bool = True,
           merge_gap: int = 3, fps: float = 15.0) -> list[dict]:
    """Return merged bug events with frame ranges, timestamps and a suspected type."""
    valid = s["valid"].copy()
    if suppress_cuts:
        valid &= ~suppression_mask(s, cal.cut, K)
    segs = []  # (start_step, end_step, signal, severity)
    if "surprise" in detectors:
        m = (s["surprise"] > cal.surprise) & valid
        segs += [(b, e, "surprise", float(s["surprise"][b:e].max() / cal.surprise)) for b, e in _runs(m)]
    if "stagnation" in detectors:
        m = (s["velocity"] < cal.velocity) & valid
        for b, e in _runs(m):
            if e - b >= cal.stagnation_len:
                segs.append((b, e, "stagnation", float((e - b) / cal.stagnation_len)))
    if "unresponsive" in detectors and s["has_actions"] and np.isfinite(cal.unresponsive):
        m = (s["unresponsive"] > cal.unresponsive) & valid
        segs += [(b, e, "unresponsive", float(s["unresponsive"][b:e].max() / max(cal.unresponsive, 1e-8)))
                 for b, e in _runs(m)]
    if not segs:
        return []

    segs.sort()
    merged = []
    for b, e, sig, sev in segs:
        if merged and b <= merged[-1]["e"] + merge_gap:
            cur = merged[-1]
            cur["e"] = max(cur["e"], e)
            cur["sev"] = max(cur["sev"], sev)
            cur["signals"].add(sig)
        else:
            merged.append({"b": b, "e": e, "sev": sev, "signals": {sig}})

    fidx = s["frame_idx"]
    events = []
    for m in merged:
        start_f, end_f = int(fidx[m["b"]]), int(fidx[m["e"] - 1]) + 1
        sig = m["signals"]
        if "stagnation" in sig:
            kind = "freeze/soft-lock (screen stopped changing)"
        elif "unresponsive" in sig:
            kind = "soft-lock (input has no effect)"
        elif end_f - start_f <= 3:
            kind = "teleport/state jump"
        else:
            kind = "visual glitch/clipping"
        events.append({
            "start_frame": start_f, "end_frame": end_f,
            "start_s": round(start_f / fps, 2), "end_s": round(end_f / fps, 2),
            "signals": sorted(sig), "severity": round(m["sev"], 3),
            "confidence": round(float(1 - 1 / max(m["sev"], 1.0 + 1e-6)), 3), "suspected": kind,
        })
    return events
