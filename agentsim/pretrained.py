"""Run 96: frozen pretrained image encoders on CPU (timm ImageNet weights from GitHub releases; huggingface.co and
download.pytorch.org are blocked here). Weights are not committed; fetch them once:

    mkdir -p runs/pretrained && cd runs/pretrained
    curl -sSLO https://github.com/rwightman/pytorch-image-models/releases/download/v0.1-weights/mobilenetv3_large_100_ra-f55367f5.pth
    curl -sSLO https://github.com/rwightman/pytorch-image-models/releases/download/v0.1-rsb-weights/resnet50_a1_0-14fe96d1.pth
    (sha256 starts with the 8 hex digits in each file name; Apache-2.0, from timm)

    from pretrained import Encoder; enc = Encoder("mobilenetv3"); z = enc(list_of_HxWx3_uint8)  # (n, d) float32, L2-normed
"""
from __future__ import annotations

import hashlib
from pathlib import Path

import numpy as np
import torch

WEIGHTS = {"mobilenetv3": ("mobilenetv3_large_100", "mobilenetv3_large_100_ra-f55367f5.pth"),
           "resnet50": ("resnet50", "resnet50_a1_0-14fe96d1.pth")}
MEAN, STD = np.array([0.485, 0.456, 0.406], np.float32), np.array([0.229, 0.224, 0.225], np.float32)


class Encoder:
    def __init__(self, name: str = "mobilenetv3", root: str = "runs/pretrained", size: int = 224):
        import timm
        arch, fname = WEIGHTS[name]
        path = Path(root) / fname
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if not digest.startswith(fname.rsplit("-", 1)[1].split(".")[0]):
            raise ValueError(f"{path}: sha256 {digest[:8]} does not match the name")
        self.model = timm.create_model(arch, pretrained=False, num_classes=0)   # pooled features, no classifier
        state = torch.load(path, map_location="cpu", weights_only=True)
        missing, unexpected = self.model.load_state_dict(state, strict=False)
        if [k for k in missing if not k.startswith(("classifier", "fc"))]:
            raise ValueError(f"weights do not fit {arch}: missing {missing[:5]}")
        self.model.eval()
        self.size = size
        torch.set_num_threads(max(1, torch.get_num_threads()))

    @torch.no_grad()
    def __call__(self, images, batch: int = 32) -> np.ndarray:
        from PIL import Image
        out = []
        for i in range(0, len(images), batch):
            x = np.stack([np.asarray(Image.fromarray(np.asarray(im)[..., :3].astype(np.uint8)).resize(
                (self.size, self.size), Image.BILINEAR), np.float32) / 255 for im in images[i:i + batch]])
            x = torch.from_numpy(((x - MEAN) / STD).transpose(0, 3, 1, 2).copy())
            z = self.model(x).numpy()
            out.append(z / np.maximum(np.linalg.norm(z, axis=1, keepdims=True), 1e-8))
        return np.concatenate(out).astype(np.float32)
