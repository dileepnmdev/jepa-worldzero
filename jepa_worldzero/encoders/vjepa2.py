"""Frozen V-JEPA 2 encoder (Hugging Face ``transformers``).

UNTESTED in the CPU build environment: written against the documented
``AutoModel`` / ``AutoVideoProcessor`` / ``get_vision_features`` API for
``facebook/vjepa2-*`` checkpoints. Run it on a GPU (see notebooks/) and
verify shapes before trusting results.

Video is cut into clips of ``clip_frames``; each clip yields
``clip_frames // tubelet_size`` latents, one per 2-frame tubelet. Each latent is
the tubelet's grid of patch tokens [D, h, w] (16x16 patches at 256 px), average
pooled to ``grid`` x ``grid`` to keep the predictor light.
"""
from __future__ import annotations

import numpy as np
import torch


class VJEPA2Encoder:
    def __init__(self, model_id: str = "facebook/vjepa2-vitl-fpc64-256", device: str = "cuda",
                 clip_frames: int = 16, dtype: torch.dtype = torch.float16, grid: int = 8):
        from transformers import AutoModel, AutoVideoProcessor

        self.processor = AutoVideoProcessor.from_pretrained(model_id)
        self.model = AutoModel.from_pretrained(model_id, torch_dtype=dtype).to(device).eval()
        for p in self.model.parameters():
            p.requires_grad_(False)
        self.device, self.clip_frames, self.grid = device, clip_frames, grid
        self.tubelet = int(getattr(self.model.config, "tubelet_size", 2))
        self.dim = int(self.model.config.hidden_size)
        if clip_frames % self.tubelet:
            raise ValueError("clip_frames must be a multiple of the tubelet size")

    @torch.no_grad()
    def encode_episode(self, frames: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        T = len(frames)
        n_clips = -(-T // self.clip_frames)
        pad = n_clips * self.clip_frames - T
        if pad:
            frames = np.concatenate([frames, np.repeat(frames[-1:], pad, 0)])
        per_clip = self.clip_frames // self.tubelet
        out = []
        for c in range(n_clips):
            clip = frames[c * self.clip_frames:(c + 1) * self.clip_frames]  # [F, H, W, 3]
            inputs = self.processor(clip, return_tensors="pt").to(self.device)
            feats = self.model.get_vision_features(**inputs)  # [1, tokens, D], time-major tokens
            D = feats.shape[-1]
            side = int(round((feats.shape[1] // per_clip) ** 0.5))
            g = feats.float().reshape(per_clip, side, side, D).permute(0, 3, 1, 2)  # [t, D, side, side]
            if side != self.grid:
                g = torch.nn.functional.adaptive_avg_pool2d(g, self.grid)
            out.append(g.cpu())
        Z = torch.cat(out).numpy().astype(np.float32)
        frame_idx = np.arange(len(Z)) * self.tubelet + (self.tubelet - 1)
        keep = frame_idx < T
        return Z[keep], frame_idx[keep]
