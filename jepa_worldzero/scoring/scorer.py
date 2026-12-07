"""Turn spatial latents into bug events.

Per-step, per-patch signals (step i compares latent grid i with the past):
  * ``surprise``     prediction error of each patch, standardised by that patch
                     location's error statistics on clean footage, then the mean
                     of the top-k patches: the world did something the model did
                     not expect *somewhere* (teleports, clipping, broken visuals).
  * ``velocity``     largest per-patch change from the previous latent. Long runs
                     near zero = ``stagnation`` (freezes, hangs). Prediction error
                     alone misses these: a frozen screen is *easy* to predict.
  * ``unresponsive`` per patch, d(z_i, ẑ_i | a) - d(z_i, ẑ_i | noop), top-k,
                     windowed: the outcome looks like "no input" although the
                     player pressed something the model believes matters
                     (input-ignored soft-locks). Needs an input log.

Thresholds and per-location statistics are calibrated per game on clean footage
(:func:`calibrate`), and steps around scene cuts (level loads, camera cuts) are
suppressed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field

import numpy as np

from ..latent import map_error, topk_mean
from ..sim.platformer import NOOP, UNKNOWN
from ..train import predict_all

DETECTORS = ("surprise", "stagnation", "unresponsive")
TOPK = 2


# ----------------------------------------------------------------- signals
def change_spread(frames: np.ndarray, frame_idx: np.ndarray, grid: int = 8, pix: int = 24,
                  patch_frac: float = 0.3) -> np.ndarray:
    """Scene-cut signal in [0, 1]: fraction of screen patches where > ``patch_frac`` of pixels
    changed by more than ``pix`` levels since the previous latent's frame.

    Level loads and camera cuts change most of the screen at once; bugs such as a
    missing texture or a teleport change a few patches.
    """
    f = frames[frame_idx].astype(np.int16)
    out = np.zeros(len(f), np.float32)
    if len(f) < 2:
        return out
    T, H, W, _ = f.shape
    d = (np.abs(f[1:] - f[:-1]).max(-1) > pix).astype(np.float32)
    p = d[:, : H - H % grid, : W - W % grid].reshape(T - 1, grid, H // grid, grid, W // grid).mean((2, 4))
    out[1:] = (p > patch_frac).mean((1, 2))
    return out


def _window_mean(x: np.ndarray, w: int) -> np.ndarray:
    return x if w <= 1 else np.convolve(x, np.ones(w) / w, mode="same")


def step_scores(Z: np.ndarray, frame_idx: np.ndarray, actions: np.ndarray | None, pred, K: int,
                frames: np.ndarray | None = None, unresp_window: int = 6, device: str = "cpu") -> dict:
    """Raw per-patch maps for one video. Z: [N, D, h, w]."""
    N, _, h, w = Z.shape
    A = actions[frame_idx] if actions is not None else np.full(N, UNKNOWN)
    err = np.zeros((N, h, w), np.float32)
    vel = np.zeros((N, h, w), np.float32)
    unresp = np.zeros(N, np.float32)
    if N > K:
        zh = predict_all(pred, Z, A, K, device=device)
        err[K:] = map_error(zh, Z[K:])
        if actions is not None:
            zn = predict_all(pred, Z, A, K, last_action=NOOP, device=device)
            raw = topk_mean(np.maximum(err[K:] - map_error(zn, Z[K:]), 0), TOPK)
            pressed = ~np.isin(A[K - 1:N - 1], [NOOP, UNKNOWN])
            unresp[K:] = np.where(pressed, raw, 0)
            unresp = _window_mean(unresp, unresp_window).astype(np.float32)
    vel[1:] = map_error(Z[:-1], Z[1:])
    cut = change_spread(frames, frame_idx) if frames is not None else np.zeros(N, np.float32)
    return {"err_map": err, "vel_map": vel, "unresponsive": unresp, "cut": cut,
            "valid": np.arange(N) >= K, "frame_idx": np.asarray(frame_idx), "has_actions": actions is not None}


def pixel_baseline_scores(frames: np.ndarray, grid: int = 8) -> dict:
    """Naive, untrained baseline: mean absolute pixel change per patch (same scorer machinery)."""
    f = frames.astype(np.float32) / 255
    T, H, W, _ = f.shape
    d = np.zeros((T, grid, grid), np.float32)
    diff = np.abs(f[1:] - f[:-1]).mean(-1)
    d[1:] = diff.reshape(T - 1, grid, H // grid, grid, W // grid).mean((2, 4))
    idx = np.arange(T)
    return {"err_map": d, "vel_map": d, "unresponsive": np.zeros(T, np.float32),
            "cut": change_spread(frames, idx), "valid": idx >= 1, "frame_idx": idx, "has_actions": False}


# ------------------------------------------------------------- calibration
@dataclass
class Calibration:
    surprise: float
    velocity: float
    stagnation_len: int
    unresponsive: float
    cut: float
    err_mu: list = field(default_factory=list)   # per-patch clean error mean [h][w]
    err_sd: list = field(default_factory=list)   # per-patch clean error std  [h][w]

    def to_dict(self) -> dict:
        return asdict(self)


def suppression_mask(s: dict, cut_threshold: float, K: int) -> np.ndarray:
    m = np.zeros(len(s["cut"]), bool)
    for c in np.flatnonzero(s["cut"] > cut_threshold):
        m[max(0, c - 1): c + K + 2] = True
    return m


def surprise_series(s: dict, mu: np.ndarray, sd: np.ndarray) -> np.ndarray:
    return topk_mean((s["err_map"] - mu) / sd, TOPK).astype(np.float32)


def velocity_series(s: dict) -> np.ndarray:
    return s["vel_map"].reshape(len(s["vel_map"]), -1).max(1)


def _runs(mask: np.ndarray) -> list[tuple[int, int]]:
    if not mask.any():
        return []
    d = np.diff(np.concatenate([[0], mask.astype(np.int8), [0]]))
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


def calibrate(clean: list[dict], quantile: float, cut_threshold: float, K: int, min_stag_len: int,
              calib_cut_threshold: float = 0.05) -> Calibration:
    """Per-game thresholds and per-patch statistics from bug-free footage.

    Detection suppresses only clear scene cuts (``cut_threshold``) so that real
    bugs are not hidden; calibration footage is known to be clean, so it can also
    drop *possible* cuts (``calib_cut_threshold``) that would otherwise inflate
    the thresholds.
    """
    keep = [s["valid"] & ~suppression_mask(s, min(cut_threshold, calib_cut_threshold), K) for s in clean]
    errs = np.concatenate([s["err_map"][m] for s, m in zip(clean, keep)])
    mu, sd = errs.mean(0), errs.std(0) + 1e-6
    sur = np.concatenate([surprise_series(s, mu, sd)[m] for s, m in zip(clean, keep)])
    vels = [velocity_series(s) for s in clean]
    vel_thr = float(np.quantile(np.concatenate([v[m] for v, m in zip(vels, keep)]), 0.01))
    runs = [e - b for v, m in zip(vels, keep) for b, e in _runs((v < vel_thr) & m)]
    stag_len = max(min_stag_len, int(np.quantile(runs, quantile)) + 1) if runs else min_stag_len
    unr = np.concatenate([s["unresponsive"][m] for s, m in zip(clean, keep)])
    return Calibration(
        surprise=float(np.quantile(sur, quantile)), velocity=vel_thr, stagnation_len=stag_len,
        unresponsive=float(np.quantile(unr, quantile)) if unr.any() else float("inf"),
        cut=cut_threshold, err_mu=mu.tolist(), err_sd=sd.tolist(),
    )


def series(s: dict, cal: Calibration) -> dict:
    """Scalar per-step series (what gets thresholded and plotted)."""
    return {"surprise": surprise_series(s, np.asarray(cal.err_mu), np.asarray(cal.err_sd)),
            "velocity": velocity_series(s), "unresponsive": s["unresponsive"]}


# --------------------------------------------------------------- detection
def detect(s: dict, cal: Calibration, K: int, detectors=DETECTORS, suppress_cuts: bool = True,
           merge_gap: int = 3, fps: float = 15.0) -> list[dict]:
    """Return merged bug events with frame ranges, timestamps and a suspected type."""
    x = series(s, cal)
    valid = s["valid"].copy()
    if suppress_cuts:
        valid &= ~suppression_mask(s, cal.cut, K)
    segs = []  # (start_step, end_step, signal, severity)
    if "surprise" in detectors:
        m = (x["surprise"] > cal.surprise) & valid
        segs += [(b, e, "surprise", float(x["surprise"][b:e].max() / cal.surprise)) for b, e in _runs(m)]
    if "stagnation" in detectors:
        for b, e in _runs((x["velocity"] < cal.velocity) & valid):
            if e - b >= cal.stagnation_len:
                segs.append((b, e, "stagnation", float((e - b) / cal.stagnation_len)))
    if "unresponsive" in detectors and s["has_actions"] and np.isfinite(cal.unresponsive):
        m = (x["unresponsive"] > cal.unresponsive) & valid
        segs += [(b, e, "unresponsive", float(x["unresponsive"][b:e].max() / max(cal.unresponsive, 1e-8)))
                 for b, e in _runs(m)]
    if not segs:
        return []

    segs.sort()
    merged = []
    for b, e, sig, sev in segs:
        if merged and b <= merged[-1]["e"] + merge_gap:
            cur = merged[-1]
            cur["e"], cur["sev"] = max(cur["e"], e), max(cur["sev"], sev)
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
