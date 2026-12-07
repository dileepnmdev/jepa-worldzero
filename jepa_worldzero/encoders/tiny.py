"""Small CNN encoder trained JEPA-style on CPU.

Each latent z_t encodes a 2-frame "tubelet" (x_{t-1}, x_t) stacked on channels,
so it carries motion, mirroring V-JEPA 2's 2-frame tubelets.
"""
from __future__ import annotations

import numpy as np
import torch
from torch import nn


class TinyEncoderNet(nn.Module):
    def __init__(self, dim: int = 128, in_frames: int = 2):
        super().__init__()

        def block(i, o):
            return nn.Sequential(nn.Conv2d(i, o, 4, 2, 1), nn.GroupNorm(8, o), nn.GELU())

        self.conv = nn.Sequential(block(3 * in_frames, 32), block(32, 64), block(64, 128), block(128, 128))
        self.head = nn.Sequential(nn.Flatten(), nn.Linear(128 * 4 * 4, dim))

    def forward(self, x: torch.Tensor) -> torch.Tensor:  # x: [B, 6, 64, 64] in [0, 1]
        return self.head(self.conv(x))


def to_tensor(frames: np.ndarray | torch.Tensor) -> torch.Tensor:
    """uint8 [T, H, W, 3] -> float [T, 3, H, W] in [0, 1]."""
    t = torch.as_tensor(np.array(frames, copy=True)) if isinstance(frames, np.ndarray) else frames
    return t.permute(0, 3, 1, 2).float().div_(255.0)


def pair_frames(x: torch.Tensor) -> torch.Tensor:
    """[T, 3, H, W] -> [T, 6, H, W] with (x_{t-1}, x_t); x_{-1} := x_0."""
    prev = torch.cat([x[:1], x[:-1]], 0)
    return torch.cat([prev, x], 1)


class TinyEncoder:
    def __init__(self, net: TinyEncoderNet, device: str = "cpu"):
        self.net, self.device = net.to(device).eval(), device
        self.dim = net.head[-1].out_features

    @torch.no_grad()
    def encode_episode(self, frames: np.ndarray, batch: int = 512) -> tuple[np.ndarray, np.ndarray]:
        x = pair_frames(to_tensor(frames))
        out = [self.net(x[i:i + batch].to(self.device)).cpu() for i in range(0, len(x), batch)]
        Z = torch.cat(out).numpy().astype(np.float32)
        return Z, np.arange(len(frames))
