"""Recording and storing episodes: frames + actions + labels + scene cuts.

An episode is the unit of data everywhere in the project::

    frames : uint8 [T, H, W, 3]
    actions: int64 [T]   action a_t is applied between frame t and t+1
    labels : list of {"type", "start", "end"}   (half-open frame intervals)
    cuts   : list of frame indices where a level transition (scene cut) happens

This frames-plus-inputs format is the long-term data asset: the same schema is
meant for real game recordings with logged controller input.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from ..bugs.inject import inject_posthoc, sample_bug_plan
from ..sim.platformer import NOOP, Platformer, RandomAgent


def record_episode(seed: int, T: int = 300, plan: list[dict] | None = None) -> dict:
    """Play one episode with a random agent, applying in-game bugs from ``plan``."""
    rng = np.random.default_rng(seed)
    env, agent = Platformer(rng), RandomAgent(rng)
    env.reset()
    plan = plan or []
    frames, actions, cuts, labels = [env.render()], [], [], []
    clip_active = {}  # bug index -> start frame
    for t in range(T - 1):
        a = agent.act()
        stuck = any(b["type"] == "softlock" and b["start"] <= t < b["start"] + b["length"] for b in plan)
        for i, b in enumerate(plan):
            if b["type"] == "clipping" and t == b["start"]:
                clip_active[i] = t
        info = env.step(a, stuck=stuck, noclip=bool(clip_active))
        for b in plan:
            if b["type"] == "teleport" and t == b["start"]:
                env.teleport(b["dx"], b["dy"])
        frames.append(env.render())
        actions.append(a)
        if info["level_change"]:
            cuts.append(t + 1)
        if info["respawn"] and clip_active:
            for i, s in clip_active.items():
                labels.append({"type": "clipping", "start": s + 1, "end": min(t + 3, T)})
            clip_active.clear()
    for s in clip_active.values():  # still falling at episode end
        labels.append({"type": "clipping", "start": s + 1, "end": T})
    actions.append(NOOP)

    for b in plan:
        s, L = b["start"], b["length"]
        if b["type"] == "softlock":
            labels.append({"type": "softlock", "start": s + 1, "end": min(s + L + 2, T)})
        elif b["type"] == "teleport":
            labels.append({"type": "teleport", "start": s + 1, "end": min(s + 3, T)})

    frames = np.stack(frames)
    frames, post_labels = inject_posthoc(frames, plan, np.random.default_rng(seed + 10_000))
    labels = sorted(labels + post_labels, key=lambda d: d["start"])
    return {"frames": frames, "actions": np.asarray(actions, np.int64), "labels": labels, "cuts": cuts, "seed": seed}


def make_split(seeds: list[int], T: int, n_bugs: int = 0, balance_offset: int = 0) -> list[dict]:
    """Record episodes; with ``n_bugs`` > 0, bug types are cycled for balance."""
    from ..bugs.inject import BUG_TYPES

    eps = []
    for k, seed in enumerate(seeds):
        plan = None
        if n_bugs:
            rng = np.random.default_rng(seed + 20_000)
            types = [BUG_TYPES[(balance_offset + k * n_bugs + j) % len(BUG_TYPES)] for j in range(n_bugs)]
            plan = sample_bug_plan(rng, T, n_bugs, types)
        eps.append(record_episode(seed, T, plan))
    return eps


def save_episode(ep: dict, path: str | Path) -> None:
    np.savez_compressed(
        path, frames=ep["frames"], actions=ep["actions"],
        meta=json.dumps({"labels": ep["labels"], "cuts": ep["cuts"], "seed": ep.get("seed")}),
    )


def load_episode(path: str | Path) -> dict:
    d = np.load(path, allow_pickle=False)
    meta = json.loads(str(d["meta"]))
    return {"frames": d["frames"], "actions": d["actions"], **meta}
