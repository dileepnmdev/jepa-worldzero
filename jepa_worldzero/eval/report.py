"""Markdown report + plots."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from ..bugs.inject import BUG_TYPES  # noqa: E402
from ..scoring.scorer import series  # noqa: E402

COLORS = {"freeze": "#4C72B0", "softlock": "#DD8452", "teleport": "#55A868", "clipping": "#C44E52",
          "missing_texture": "#8172B3", "stutter": "#937860"}


def _pct(x: float) -> str:
    return "n/a" if x != x else f"{100 * x:.0f}%"


def results_table(results: dict[str, dict]) -> str:
    head = "| Detector | " + " | ".join(BUG_TYPES) + " | All bugs | Precision | False alarms / min (clean) |"
    sep = "|" + "---|" * (len(BUG_TYPES) + 4)
    rows = [head, sep]
    for name, r in results.items():
        cells = [_pct(r["recall"][t]) for t in BUG_TYPES]
        rows.append(f"| {name} | " + " | ".join(cells) +
                    f" | **{_pct(r['recall_all'])}** | {_pct(r['precision'])} | {r['false_alarms_per_min_clean']:.2f} |")
    return "\n".join(rows)


def plot_training(history: list[dict], path: Path) -> None:
    if not history or "pred_err" not in history[0]:
        return
    s = [h["step"] for h in history]
    fig, ax = plt.subplots(figsize=(6, 3.2))
    ax.plot(s, [h["pred_err"] for h in history], label="world model (validation)")
    ax.plot(s, [h["copy_last_err"] for h in history], "--", label="copy-last-latent baseline")
    ax.set_xlabel("training step"); ax.set_ylabel("per-patch prediction error"); ax.set_yscale("log")
    ax.legend(frameon=False); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)


def plot_timeline(ep: dict, s: dict, events: list[dict], cal, path: Path, title: str = "") -> None:
    f = s["frame_idx"]
    x = series(s, cal)
    fig, axes = plt.subplots(4, 1, figsize=(10, 6.5), sharex=True,
                             gridspec_kw={"height_ratios": [1.2, 1, 1, 0.6]})
    idx = np.linspace(0, len(ep["frames"]) - 1, 10).astype(int)
    axes[0].imshow(np.concatenate([ep["frames"][i] for i in idx], 1),
                   extent=(0, len(ep["frames"]), 0, len(ep["frames"]) / 10), aspect="auto")
    axes[0].set_yticks([]); axes[0].set_title(title, loc="left", fontsize=10)
    panels = [("surprise", cal.surprise, "surprise (z)"), ("velocity", cal.velocity, "latent velocity"),
              ("unresponsive", cal.unresponsive, "input ignored")]
    for ax, (k, thr, lab) in zip(axes[1:], panels):
        ax.plot(f, x[k], lw=1, color="#333")
        if np.isfinite(thr):
            ax.axhline(thr, color="#C44E52", lw=0.8, ls="--")
        ax.set_ylabel(lab, fontsize=8)
        ax.spines[["top", "right"]].set_visible(False)
    axes[2].set_yscale("symlog", linthresh=1e-4)
    for ax in axes[1:]:
        for lab in ep["labels"]:
            ax.axvspan(lab["start"], lab["end"], color=COLORS[lab["type"]], alpha=0.25, lw=0)
        for c in ep.get("cuts", []):
            ax.axvline(c, color="#999", lw=0.8, ls=":")
    for ev in events:
        axes[-1].axvspan(ev["start_frame"], ev["end_frame"], ymin=0.55, ymax=0.95, color="#222")
    for lab in ep["labels"]:
        axes[-1].axvspan(lab["start"], lab["end"], ymin=0.05, ymax=0.45, color=COLORS[lab["type"]])
        axes[-1].text(lab["start"], 0.5, lab["type"], fontsize=7, va="bottom")
    axes[-1].set_yticks([0.25, 0.75], ["truth", "detected"], fontsize=8)
    axes[-1].set_xlabel("frame")
    fig.tight_layout(); fig.savefig(path, dpi=110); plt.close(fig)


def write_report(out: Path, cfg, results: dict, pred_eval: dict, cal, history: list[dict],
                 timeline_files: list[str], demo: dict | None, runtime_s: float) -> Path:
    lines = [
        "# jepa-worldzero: evaluation report",
        "",
        f"Encoder: **{cfg.encoder}**, predictor: **{cfg.predictor}** (context {cfg.context}), "
        f"latent dim {cfg.latent_dim}, {cfg.steps} training steps. Total runtime {runtime_s / 60:.1f} min on CPU.",
        "",
        f"Data: simulated platformer, {cfg.n_train} clean training episodes, {cfg.n_val} clean calibration "
        f"episodes, {cfg.n_test_bug} test episodes with {cfg.bugs_per_episode} injected bugs each, "
        f"{cfg.n_test_clean} clean test episodes ({cfg.episode_len} frames at {cfg.fps} fps each).",
        "",
        "## World-model prediction quality (clean test footage)",
        "",
        f"* Per-patch prediction error of the world model: **{pred_eval['pred_err']:.4f}**",
        f"* Copy-last-latent baseline (assume nothing changes): {pred_eval['copy_last_err']:.4f}",
        "",
        "## Bug detection (recall per bug type)",
        "",
        "A bug counts as detected when an event overlaps its frames (± "
        f"{cfg.tolerance} frames). Thresholds were calibrated on the clean calibration episodes "
        f"(quantile {cfg.quantile}), never on test data.",
        "",
        results_table(results),
        "",
        "## Calibrated thresholds",
        "",
        "```json",
        json.dumps({k: v for k, v in cal.to_dict().items() if not k.startswith("err_")}, indent=2),
        "```",
        "",
        "## Plots",
        "",
        "![training](training.png)",
        "",
    ]
    lines += [f"![timeline]({t})\n" for t in timeline_files]
    if demo:
        lines += ["## Demo: scoring a raw .mp4 (no inputs available)", "",
                  "Command: `" + demo["command"] + "`", "", "```json", json.dumps(demo["result"], indent=2)[:3000],
                  "```", ""]
    path = out / "REPORT.md"
    path.write_text("\n".join(lines))
    return path
