"""Helpers for spatial latents: arrays shaped [N, D, h, w] (a D-dim feature per patch)."""
from __future__ import annotations

import numpy as np
import torch


def norm_channels_t(z: torch.Tensor, eps: float = 1e-5) -> torch.Tensor:
    """Standardise each patch's feature vector over channels (dim 1)."""
    return (z - z.mean(1, keepdim=True)) / (z.std(1, keepdim=True) + eps)


def map_error(a: np.ndarray, b: np.ndarray, eps: float = 1e-5) -> np.ndarray:
    """Per-patch squared distance of channel-standardised features: [N, D, h, w] -> [N, h, w]."""
    na = (a - a.mean(1, keepdims=True)) / (a.std(1, keepdims=True) + eps)
    nb = (b - b.mean(1, keepdims=True)) / (b.std(1, keepdims=True) + eps)
    return ((na - nb) ** 2).mean(1)


def topk_mean(m: np.ndarray, k: int = 2) -> np.ndarray:
    """Mean of the k largest patch values per step: [N, h, w] -> [N]."""
    flat = m.reshape(len(m), -1)
    k = min(k, flat.shape[1])
    return np.sort(flat, 1)[:, -k:].mean(1)
