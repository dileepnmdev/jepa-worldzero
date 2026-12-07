"""Flat, YAML-loadable configuration."""
from __future__ import annotations

from dataclasses import asdict, dataclass, fields
from pathlib import Path

import yaml


@dataclass
class Config:
    seed: int = 0
    out_dir: str = "runs/tiny"
    fps: int = 15

    # --- data (simulator) ---
    episode_len: int = 300
    n_train: int = 160
    n_val: int = 30          # clean episodes used for threshold calibration
    n_test_bug: int = 60     # episodes with injected bugs
    n_test_clean: int = 20   # clean episodes for false-alarm rate
    bugs_per_episode: int = 2

    # --- model ---
    encoder: str = "tiny"    # tiny | vjepa2
    latent_dim: int = 64      # channels per patch
    predictor: str = "conv"  # conv | transformer
    context: int = 2         # number of past latents the predictor sees
    hidden: int = 128

    # --- training ---
    steps: int = 3000
    batch_size: int = 128
    lr: float = 3e-4
    weight_decay: float = 1e-4
    ema: float = 0.99
    predictor_steps: int = 1500   # stage 2: predictor fine-tune on frozen encoder latents
    action_dropout: float = 0.2   # replace actions by UNKNOWN so raw videos can be scored
    var_weight: float = 1.0
    cov_weight: float = 0.04
    log_every: int = 250
    device: str = "cpu"

    # --- scoring / calibration ---
    quantile: float = 0.9995
    merge_gap: int = 3
    tolerance: int = 3
    cut_threshold: float = 0.2        # scene-cut suppression at detection time
    calib_cut_threshold: float = 0.05  # stricter exclusion on clean calibration footage
    unresp_window: int = 6
    stagnation_min_len: int = 6

    # --- V-JEPA 2 (GPU path) ---
    vjepa_model: str = "facebook/vjepa2-vitl-fpc64-256"
    vjepa_clip_frames: int = 16

    def to_dict(self) -> dict:
        return asdict(self)


def load_config(path: str | None = None, **overrides) -> Config:
    data: dict = {}
    if path:
        data = yaml.safe_load(Path(path).read_text()) or {}
    data.update({k: v for k, v in overrides.items() if v is not None})
    valid = {f.name for f in fields(Config)}
    unknown = set(data) - valid
    if unknown:
        raise ValueError(f"Unknown config keys: {sorted(unknown)}")
    return Config(**data)
