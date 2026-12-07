"""Synthetic bug catalogue with ground-truth labels.

Labels are half-open frame intervals ``[start, end)`` covering the frames on
which the bug is visible (including the visible "snap back" right after it).

In-game bugs (applied through simulator flags while recording):
  * ``softlock``  - player ignores input and stops moving while the world goes on
  * ``teleport``  - player position jumps instantly (state jump)
  * ``clipping``  - collision disabled: player falls through floor/platforms
Post-hoc visual bugs (applied to rendered frames):
  * ``freeze``          - whole frame stops updating (game hang)
  * ``missing_texture`` - a region turns into a magenta/black checkerboard
  * ``stutter``         - frames repeat then jump (frame-pacing hitch)
"""
from __future__ import annotations

import numpy as np

BUG_TYPES = ["freeze", "softlock", "teleport", "clipping", "missing_texture", "stutter"]
SIM_BUGS = {"softlock", "teleport", "clipping"}
POSTHOC_BUGS = {"freeze", "missing_texture", "stutter"}


def sample_bug_plan(rng: np.random.Generator, T: int, n: int, types: list[str] | None = None) -> list[dict]:
    """Pick ``n`` non-overlapping bugs, spread across the episode."""
    types = types or list(rng.choice(BUG_TYPES, size=n))
    lo, hi = 40, T - 70
    slot = (hi - lo) // n
    plan = []
    for i, kind in enumerate(types):
        start = int(lo + i * slot + rng.integers(0, max(1, slot - 60)))
        length = {
            "freeze": rng.integers(20, 41),
            "softlock": rng.integers(30, 61),
            "teleport": 1,
            "clipping": 1,  # lasts until the player respawns
            "missing_texture": rng.integers(10, 31),
            "stutter": rng.integers(12, 25),
        }[kind]
        bug = {"type": str(kind), "start": start, "length": int(length)}
        if kind == "teleport":
            sign = 1 if rng.random() < 0.5 else -1
            bug["dx"] = float(sign * rng.uniform(15, 30))
            bug["dy"] = float(-rng.uniform(0, 20))
        plan.append(bug)
    return plan


def inject_posthoc(frames: np.ndarray, plan: list[dict], rng: np.random.Generator) -> tuple[np.ndarray, list[dict]]:
    """Apply visual bugs to a copy of ``frames``; return (frames, labels)."""
    out = frames.copy()
    labels = []
    T = len(frames)
    for bug in plan:
        kind, s, L = bug["type"], bug["start"], bug["length"]
        if kind not in POSTHOC_BUGS:
            continue
        e = min(s + L, T)
        if kind == "freeze":
            out[s:e] = frames[s - 1]
        elif kind == "stutter":
            for i in range(s, e):
                out[i] = frames[s + ((i - s) // 3) * 3]
        elif kind == "missing_texture":
            h, w = int(rng.integers(12, 21)), int(rng.integers(12, 21))
            y, x = int(rng.integers(8, 56 - h)), int(rng.integers(0, 64 - w))
            yy, xx = np.mgrid[0:h, 0:w]
            checker = ((yy // 2 + xx // 2) % 2).astype(bool)
            patch = np.zeros((h, w, 3), np.uint8)
            patch[checker] = (255, 0, 255)
            out[s:e, y:y + h, x:x + w] = patch
        labels.append({"type": kind, "start": s, "end": min(e + 1, T)})
    return out, labels
