"""Action-conditioned latent predictors: (z_{t-K+1..t}, a_{t-K+1..t}) -> z_{t+1}.

Both predict a *residual* on top of the last latent, which makes "nothing
changes" the easy default and keeps training stable.
"""
from __future__ import annotations

import torch
from torch import nn

from ..sim.platformer import N_ACTION_TOKENS


class MLPPredictor(nn.Module):
    def __init__(self, dim: int, context: int = 2, hidden: int = 512, action_dim: int = 32):
        super().__init__()
        self.context = context
        self.act = nn.Embedding(N_ACTION_TOKENS, action_dim)
        self.net = nn.Sequential(
            nn.LayerNorm(dim * (context + 1) + action_dim * context),
            nn.Linear(dim * (context + 1) + action_dim * context, hidden), nn.GELU(),
            nn.Linear(hidden, hidden), nn.GELU(),
            nn.Linear(hidden, dim),
        )

    def forward(self, z: torch.Tensor, a: torch.Tensor) -> torch.Tensor:
        # z: [B, K, D], a: [B, K]
        delta = z[:, -1] - z[:, -2] if z.shape[1] > 1 else torch.zeros_like(z[:, -1])
        h = torch.cat([z.flatten(1), delta, self.act(a).flatten(1)], 1)
        return z[:, -1] + self.net(h)


class TransformerPredictor(nn.Module):
    def __init__(self, dim: int, context: int = 4, hidden: int = 512, layers: int = 2, heads: int = 4):
        super().__init__()
        self.context = context
        self.inp = nn.Linear(dim, hidden)
        self.act = nn.Embedding(N_ACTION_TOKENS, hidden)
        self.pos = nn.Parameter(torch.zeros(1, context, hidden))
        layer = nn.TransformerEncoderLayer(hidden, heads, hidden * 2, dropout=0.0, batch_first=True, norm_first=True)
        self.tf = nn.TransformerEncoder(layer, layers)
        self.out = nn.Sequential(nn.LayerNorm(hidden), nn.Linear(hidden, dim))

    def forward(self, z: torch.Tensor, a: torch.Tensor) -> torch.Tensor:
        h = self.inp(z) + self.act(a) + self.pos[:, : z.shape[1]]
        mask = nn.Transformer.generate_square_subsequent_mask(z.shape[1], device=z.device)
        h = self.tf(h, mask=mask)
        return z[:, -1] + self.out(h[:, -1])


def build_predictor(kind: str, dim: int, context: int, hidden: int) -> nn.Module:
    if kind == "mlp":
        return MLPPredictor(dim, context, hidden)
    if kind == "transformer":
        return TransformerPredictor(dim, context, hidden)
    raise ValueError(f"unknown predictor {kind!r}")
