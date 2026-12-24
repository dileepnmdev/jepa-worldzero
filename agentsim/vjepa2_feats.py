"""Run 133 (BACKLOG item 0): V-JEPA 2 frozen features for agent screenshots, CPU only.

Loads facebook/vjepa2-vitl-fpc64-256 from HF_HOME (default /home/user/hf-cache) with transformers. If the weights are
not downloaded (blocked as of run 132), `--random` builds the same architecture from config.json with random weights:
useful ONLY for timing and shape checks, never for results.

    PYTHONPATH=.:agentsim python agentsim/vjepa2_feats.py time [--random] [--frames 2,4,8,16] [--threads N]
    PYTHONPATH=.:agentsim python agentsim/vjepa2_feats.py encode NPZ_DIR OUT_DIR   # one 1024-d vector per step
        (each step's screenshot as a 2-frame clip [previous, current] at 256x256; mean over patch tokens)
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import torch

REPO = "facebook/vjepa2-vitl-fpc64-256"
os.environ.setdefault("HF_HOME", "/home/user/hf-cache")


def load(random_weights=False):
    from huggingface_hub import hf_hub_download
    from transformers import AutoConfig, AutoModel
    if random_weights:
        cfg = AutoConfig.from_pretrained(REPO)
        torch.manual_seed(0)
        return AutoModel.from_config(cfg).eval()
    return AutoModel.from_pretrained(REPO, use_safetensors=True).eval()   # safetensors only: no pickle code runs


def prep(frames):
    """frames: (T, H, W, 3) uint8 -> (1, T, 3, 256, 256) float, ImageNet normalisation (video_preprocessor_config)."""
    x = torch.from_numpy(np.ascontiguousarray(frames)).permute(0, 3, 1, 2).float() / 255.0
    x = torch.nn.functional.interpolate(x, size=(256, 256), mode="bilinear", align_corners=False)
    mean = torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1)
    std = torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1)
    return ((x - mean) / std).unsqueeze(0)


@torch.inference_mode()
def embed(model, frames):
    out = model(pixel_values_videos=prep(frames), skip_predictor=True) if "skip_predictor" in \
        model.forward.__code__.co_varnames else model(pixel_values_videos=prep(frames))
    return out.last_hidden_state.mean(1)[0].numpy()


def cmd_time(args):
    rnd = "--random" in args
    frames = [2, 4, 8, 16]
    for a in args:
        if a.startswith("--frames"):
            frames = [int(x) for x in args[args.index(a) + 1].split(",")]
        if a.startswith("--threads"):
            torch.set_num_threads(int(args[args.index(a) + 1]))
    t0 = time.time()
    model = load(rnd)
    print(f"loaded in {time.time() - t0:.1f}s, params {sum(p.numel() for p in model.parameters()) / 1e6:.0f}M, "
          f"threads {torch.get_num_threads()}, weights {'RANDOM (timing only)' if rnd else 'pretrained'}")
    rng = np.random.default_rng(0)
    res = {}
    for t in frames:
        clip = rng.integers(0, 255, (t, 256, 256, 3), dtype=np.uint8)
        embed(model, clip)                      # warm-up call
        t0 = time.time()
        v = embed(model, clip)
        res[t] = time.time() - t0
        print(f"{t} frames: {res[t]:.2f}s per clip, feature {v.shape}")
    return res


def cmd_encode(npz_dir, out_dir):
    from fine_change import FRAMES   # noqa: F401  (same frame key as the rest of the pipeline)
    model = load(False)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for f in sorted(Path(npz_dir).glob("*.npz")):
        if (out / (f.stem + ".npy")).exists():   # resumable across runs (each run must finish inside ~90 min)
            continue
        fr = np.load(f)["frames256"]   # 256x256 copies (V-JEPA 2 input size)
        feats = np.stack([embed(model, fr[[max(i - 1, 0), i]]) for i in range(len(fr))])
        np.save(out / (f.stem + ".npy"), feats.astype(np.float16))
    print("encoded", npz_dir, "->", out_dir)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "time":
        r = cmd_time(a[1:])
        Path("reports/agent-vjepa2").mkdir(parents=True, exist_ok=True)
        Path("reports/agent-vjepa2/cpu_timing.json").write_text(json.dumps(
            {"model": REPO, "random_weights": "--random" in a, "threads": torch.get_num_threads(),
             "seconds_per_clip": r}, indent=1))
    elif a and a[0] == "encode":
        cmd_encode(a[1], a[2])
    else:
        print(__doc__)
