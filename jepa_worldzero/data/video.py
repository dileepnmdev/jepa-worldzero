"""Read and write .mp4 files with the ffmpeg binary (no extra Python deps)."""
from __future__ import annotations

import json
import shutil
import subprocess

import numpy as np


def _ffmpeg() -> str:
    exe = shutil.which("ffmpeg")
    if not exe:
        raise RuntimeError("ffmpeg not found on PATH; install it (e.g. apt-get install ffmpeg)")
    return exe


def read_video(path: str, size: int = 64, fps: int | None = 15) -> tuple[np.ndarray, float]:
    """Decode a video to uint8 [T, size, size, 3], resampled to ``fps``."""
    vf = [f"scale={size}:{size}:flags=area"]
    if fps:
        vf.insert(0, f"fps={fps}")
    cmd = [_ffmpeg(), "-v", "error", "-i", path, "-vf", ",".join(vf), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, size, size, 3)
    return frames, float(fps or probe_fps(path))


def probe_fps(path: str) -> float:
    exe = shutil.which("ffprobe") or "ffprobe"
    out = subprocess.run(
        [exe, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "json", path],
        check=True, capture_output=True,
    ).stdout
    num, den = json.loads(out)["streams"][0]["r_frame_rate"].split("/")
    return float(num) / float(den)


def write_video(frames: np.ndarray, path: str, fps: int = 15, upscale: int = 1) -> None:
    """Write uint8 [T, H, W, 3] frames to an H.264 mp4 (lossless-ish, crf 10)."""
    T, H, W, _ = frames.shape
    vf = f"scale={W * upscale}:{H * upscale}:flags=neighbor" if upscale > 1 else "null"
    cmd = [
        _ffmpeg(), "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(fps), "-i", "-", "-vf", vf, "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv444p", path,
    ]
    subprocess.run(cmd, input=np.ascontiguousarray(frames).tobytes(), check=True)
