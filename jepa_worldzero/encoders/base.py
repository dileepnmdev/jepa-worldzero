"""Encoder interface shared by the tiny CPU encoder and frozen V-JEPA 2."""
from __future__ import annotations

from typing import Protocol

import numpy as np


class Encoder(Protocol):
    dim: int

    def encode_episode(self, frames: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Encode uint8 frames [T, H, W, 3].

        Returns ``(Z, frame_idx)``: latents float32 [N, D] and, for each latent,
        the index of the last frame it covers (N == T for the tiny encoder,
        N == T // tubelet for V-JEPA 2).
        """
        ...
