"""Convert recorder output (PNG frames + meta.json per episode) to our episode schema.

Each episode becomes one .npz readable by ``jepa_worldzero.data.episodes.load_episode``:
  frames    uint8 [T, 64, 64, 3]    (8x8 area-average of the 512x512 screenshots)
  frames256 uint8 [T, 256, 256, 3]  (2x2 area-average, for V-JEPA 2 later)
  actions   int64 [T]               (0 wait, 1 click, 2 type/select, 3 scroll, 4 navigate, 5 key)
  meta      json: labels (half-open stuck intervals), cuts ([]), trap, nav_frames, seed

Usage: python agentsim/to_npz.py runs/agent_raw runs/agent_npz
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib.image as mpimg
import numpy as np


def downsample(img: np.ndarray, f: int) -> np.ndarray:
    H, W, C = img.shape
    return img[: H - H % f, : W - W % f].reshape(H // f, f, W // f, f, C).mean((1, 3))


def resize(full: np.ndarray, size: int) -> np.ndarray:
    from PIL import Image
    return np.stack([np.asarray(Image.fromarray(np.clip(np.rint(x * 255), 0, 255).astype(np.uint8)).resize((size, size), Image.BOX),
                                np.float32) / 255 for x in full])


def convert(ep_dir: Path, out_path: Path) -> dict:
    meta = json.loads((ep_dir / "meta.json").read_text())
    pngs = sorted(ep_dir.glob("f_*.png"))
    full = np.stack([mpimg.imread(p)[..., :3] for p in pngs])  # float [T, 512, 512, 3] in [0, 1]
    if full.shape[1:3] == (512, 512):
        f256 = np.stack([downsample(x, full.shape[1] // 256) for x in full])
        f64 = np.stack([downsample(x, full.shape[1] // 64) for x in full])
    else:  # other window sizes (robustness test): area-resize the whole screenshot to a square
        f256, f64 = resize(full, 256), resize(full, 64)
    to8 = lambda a: np.clip(np.rint(a * 255), 0, 255).astype(np.uint8)  # noqa: E731
    actions = np.asarray(meta["actions"], np.int64)
    assert len(actions) == len(pngs), (ep_dir, len(actions), len(pngs))
    np.savez_compressed(out_path, frames=to8(f64), frames256=to8(f256), actions=actions,
                        meta=json.dumps({"labels": meta["labels"], "cuts": [], "seed": meta["seed"],
                                         "trap": meta["trap"], "nav_frames": meta["nav_frames"]}))
    return meta


def main(src: str, dst: str) -> None:
    out = Path(dst)
    out.mkdir(parents=True, exist_ok=True)
    n = {"none": 0}
    for d in sorted(Path(src).glob("ep_*")):
        if not (d / "meta.json").exists():
            continue
        if (out / f"{d.name}.npz").exists() and not any(d.glob("*.png")):   # run 120: converted earlier, PNGs deleted
            n[json.loads((d / "meta.json").read_text())["trap"]] = n.get(json.loads((d / "meta.json").read_text())["trap"], 0) + 1
            continue
        meta = convert(d, out / f"{d.name}.npz")
        n[meta["trap"]] = n.get(meta["trap"], 0) + 1
    print(f"converted {sum(n.values())} episodes -> {out}: {n}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
