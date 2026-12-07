"""Action-conditioned latent predictors on spatial latents.

Input: K past latent grids z_{t-K+1..t} [B, K, D, h, w] and their actions [B, K].
Output: the predicted next grid ẑ_{t+1} [B, D, h, w], as a residual on z_t
(so "nothing changes" is the easy default).
"""
from __future__ import annotations

import torch
from torch import nn

from ..sim.platformer import N_ACTION_TOKENS


class ConvPredictor(nn.Module):
    """Fully convolutional: each patch's future depends on its neighbourhood and the actions."""

    def __init__(self, dim: int, context: int = 2, hidden: int = 128, action_dim: int = 16):
        super().__init__()
        self.context = context
        self.act = nn.Embedding(N_ACTION_TOKENS, action_dim)
        cin = dim * (context + 1) + action_dim * context

        def block(i, o, d=1):
            return nn.Sequential(nn.Conv2d(i, o, 3, 1, d, dilation=d), nn.GroupNorm(8, o), nn.GELU())

        self.net = nn.Sequential(block(cin, hidden), block(hidden, hidden, 2), block(hidden, hidden),
                                 nn.Conv2d(hidden, dim, 1))

    def forward(self, z: torch.Tensor, a: torch.Tensor) -> torch.Tensor:
        B, K, D, h, w = z.shape
        delta = z[:, -1] - z[:, -2] if K > 1 else torch.zeros_like(z[:, -1])
        act = self.act(a).flatten(1)[:, :, None, None].expand(-1, -1, h, w)
        return z[:, -1] + self.net(torch.cat([z.flatten(1, 2), delta, act], 1))


class TransformerPredictor(nn.Module):
    """Spatial self-attention over patches; each token holds the patch's K-step history."""

    def __init__(self, dim: int, context: int = 4, hidden: int = 256, layers: int = 3, heads: int = 4,
                 max_patches: int = 1024):
        super().__init__()
        self.context = context
        self.inp = nn.Linear(dim * context, hidden)
        self.act = nn.Embedding(N_ACTION_TOKENS, hidden)
        self.pos = nn.Parameter(torch.zeros(1, max_patches, hidden))
        layer = nn.TransformerEncoderLayer(hidden, heads, hidden * 2, dropout=0.0, batch_first=True, norm_first=True)
        self.tf = nn.TransformerEncoder(layer, layers)
        self.out = nn.Sequential(nn.LayerNorm(hidden), nn.Linear(hidden, dim))

    def forward(self, z: torch.Tensor, a: torch.Tensor) -> torch.Tensor:
        B, K, D, h, w = z.shape
        tok = z.permute(0, 3, 4, 1, 2).reshape(B, h * w, K * D)
        x = self.inp(tok) + self.pos[:, : h * w] + self.act(a).sum(1, keepdim=True)
        y = self.out(self.tf(x))  # [B, hw, D]
        return z[:, -1] + y.transpose(1, 2).reshape(B, D, h, w)


def build_predictor(kind: str, dim: int, context: int, hidden: int) -> nn.Module:
    if kind == "conv":
        return ConvPredictor(dim, context, hidden)
    if kind == "transformer":
        return TransformerPredictor(dim, context, hidden)
    raise ValueError(f"unknown predictor {kind!r} (use 'conv' or 'transformer')")
