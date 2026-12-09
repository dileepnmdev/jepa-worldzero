"""The best simple stuck detector so far, as one small step-by-step module (runs 9-22).

Three rules, OR'd, with the settings fixed in the research runs (nothing tuned on test data):
  1. Screen-hash: the screen (16x16 average hash of a 64x64 copy) changed by <= 2 bits for >= 3 steps in a row.
  2. Per-button click effect: a click is "ineffective" if it changed less than half of what that button usually changes
     (typical effect = median over a warm-up of normal sessions, buttons seen >= 3 times); alarm when >= 2 of the last 5
     actions were ineffective clicks.
  3. Action repetition: the same action (kind, target, value) >= 3 times in the last 4 actions (typing/selecting excluded),
     or an A,B,A,B oscillation.

Online use (one call per agent step, after the action's screenshot is taken):

    det = StuckDetector()
    det.warm_up(normal_sessions)              # optional; list of (screenshots, actions); without it rule 2 is off
    det.reset()                               # start of a session
    out = det.update(screenshot, action)      # action: {"kind": "click", "sel": "#pay", "val": None}
    if out["alarm"]: ...                      # out["reasons"] says which rules fired

The first update of a session is the start screen (action {"kind": "start"}). Screenshots: HxWx3 uint8 arrays of any size;
they are area-resized to 64x64 (no change if already 64x64). The offline scripts (combo3.py) also mark the first steps of a
screen-hash run and both halves of an oscillation retroactively; online alarms can only fire at the step where a rule
triggers, so they may come a step or two later (see agentsim/check_stuck_detector.py).
"""
from __future__ import annotations

from collections import defaultdict, deque

import numpy as np

SETTINGS = {"hash_bits": 2, "hash_run": 3, "ratio": 0.5, "bad_clicks": 2, "click_window": 5, "rep_k": 3, "rep_w": 4}
NO_REPEAT = ("type", "select", "start")


def to64(img: np.ndarray) -> np.ndarray:
    img = np.asarray(img)[..., :3]
    if img.shape[:2] == (64, 64):
        return img.astype(np.uint8)
    from PIL import Image
    return np.asarray(Image.fromarray(img.astype(np.uint8)).resize((64, 64), Image.BOX))


def ahash(f64: np.ndarray) -> np.ndarray:
    g = f64.astype(np.float32).mean(-1).reshape(16, 4, 16, 4).mean((1, 3)).reshape(-1)
    return g > g.mean()


def effect(prev: np.ndarray | None, cur: np.ndarray) -> float:
    """Fraction of 8x8 patches whose mean absolute colour change exceeds 8/255 (1.0 for the first screen)."""
    if prev is None:
        return 1.0
    d = np.abs(cur.astype(np.float32) / 255 - prev.astype(np.float32) / 255).mean(-1)
    return float((d.reshape(8, 8, 8, 8).mean((1, 3)) > 8 / 255).mean())


def key(action: dict) -> tuple:
    return (action.get("kind"), action.get("sel"), action.get("val"))


class StuckDetector:
    def __init__(self, **settings):
        self.s = {**SETTINGS, **settings}
        self.button_typical: dict[str, float] = {}
        self.reset()

    def warm_up(self, sessions) -> dict:
        """sessions: iterable of (screenshots, actions). Learns each button's typical click effect."""
        per = defaultdict(list)
        for frames, actions in sessions:
            prev = None
            for img, a in zip(frames, actions):
                cur = to64(img)
                e = effect(prev, cur)
                if a.get("kind") == "click" and a.get("sel"):
                    per[a["sel"]].append(e)
                prev = cur
        self.button_typical = {b: float(np.median(v)) for b, v in per.items() if len(v) >= 3}
        return self.button_typical

    def reset(self):
        self.prev, self.prev_hash, self.run = None, None, 0
        self.bad = deque(maxlen=self.s["click_window"])
        self.keys = deque(maxlen=max(self.s["rep_w"], 4))

    def update(self, screenshot, action: dict) -> dict:
        s, cur = self.s, to64(screenshot)
        h = ahash(cur)
        same = self.prev_hash is not None and int((h != self.prev_hash).sum()) <= s["hash_bits"]
        self.run = self.run + 1 if same else 0
        e = effect(self.prev, cur)
        sel, typ = action.get("sel"), self.button_typical.get(action.get("sel"))
        self.bad.append(bool(action.get("kind") == "click" and typ and e < s["ratio"] * typ))
        k = key(action)
        self.keys.append(k)
        ks = list(self.keys)
        repeat = k[0] not in NO_REPEAT and ks[-s["rep_w"]:].count(k) >= s["rep_k"]
        osc = len(ks) >= 4 and ks[-1] == ks[-3] and ks[-2] == ks[-4] and ks[-1] != ks[-2]
        reasons = []
        if self.run >= s["hash_run"]:
            reasons.append("screen unchanged")
        if sum(self.bad) >= s["bad_clicks"]:
            reasons.append(f"clicks did nothing (last: {sel})" if sel else "clicks did nothing")
        if repeat or osc:
            reasons.append("same action repeated" if repeat else "going back and forth")
        self.prev, self.prev_hash = cur, h
        return {"alarm": bool(reasons), "reasons": reasons, "effect": e}
