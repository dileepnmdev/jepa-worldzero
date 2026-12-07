"""A tiny 2D platformer that renders RGB frames and logs player inputs.

It exists to give the world model unlimited, perfectly action-labelled gameplay,
with realistic nuisance factors a QA model must learn to ignore:
  * lighting drift (global brightness oscillation),
  * random particles (snow) that are inherently unpredictable,
  * a patrolling decorative enemy,
  * level transitions (hard scene cuts) when the player exits right.

Bugs that must happen *inside* the game (soft-lock, teleport, clipping) are
controlled through flags on :meth:`Platformer.step`; purely visual bugs are
injected afterwards on frames (see :mod:`jepa_worldzero.bugs.inject`).
"""
from __future__ import annotations

import colorsys
from dataclasses import dataclass, field

import numpy as np

ACTIONS = ["noop", "left", "right", "jump", "left_jump", "right_jump"]
NOOP = 0
UNKNOWN = len(ACTIONS)  # used when inputs are not recorded (raw videos)
N_ACTION_TOKENS = len(ACTIONS) + 1

SIZE = 64
FLOOR = 56
PW, PH = 4, 6
GRAVITY = 0.3
JUMP_V = -3.6
SPEED = 1.0


@dataclass
class Platformer:
    rng: np.random.Generator
    n_particles: int = 14
    t: int = 0
    px: float = 4.0
    py: float = float(FLOOR - PH)
    vx: float = 0.0
    vy: float = 0.0
    grounded: bool = True
    facing: int = 1
    platforms: list = field(default_factory=list)

    def reset(self) -> None:
        self.t = 0
        self._new_level()
        self._spawn()
        self.particles = np.stack(
            [self.rng.uniform(0, SIZE, self.n_particles), self.rng.uniform(0, SIZE, self.n_particles)], 1
        )
        self.pspeed = self.rng.uniform(0.6, 2.0, self.n_particles)

    def _spawn(self) -> None:
        self.px, self.py, self.vx, self.vy, self.grounded = 4.0, float(FLOOR - PH), 0.0, 0.0, True

    def _new_level(self) -> None:
        self.hue = float(self.rng.uniform(0, 1))
        self.light_phase = float(self.rng.uniform(0, 2 * np.pi))
        self.platforms = []
        for _ in range(int(self.rng.integers(2, 5))):
            w = int(self.rng.integers(10, 23))
            x = int(self.rng.integers(6, SIZE - w - 2))
            y = int(self.rng.integers(26, 47))
            self.platforms.append((x, y, w))
        self.ex = float(self.rng.uniform(20, 56))
        self.edir = 1.0 if self.rng.random() < 0.5 else -1.0

    # ------------------------------------------------------------------ physics
    def step(self, action: int, stuck: bool = False, noclip: bool = False) -> dict:
        """Advance one frame. Returns events: level_change, respawn."""
        info = {"level_change": False, "respawn": False}
        self.t += 1
        self._update_world()
        if stuck:  # soft-lock: the player ignores input and does not move
            return info

        name = ACTIONS[action] if action < len(ACTIONS) else "noop"
        self.vx = (-SPEED if "left" in name else SPEED if "right" in name else 0.0)
        if self.vx:
            self.facing = 1 if self.vx > 0 else -1
        if "jump" in name and self.grounded:
            self.vy = JUMP_V
        self.vy = min(self.vy + GRAVITY, 4.0)

        self.px = max(0.0, self.px + self.vx)
        new_py = self.py + self.vy
        self.grounded = False
        if not noclip and self.vy >= 0:
            bottom_prev, bottom_new = self.py + PH, new_py + PH
            surfaces = [(0, SIZE, FLOOR)] + [(x, x + w, y) for x, y, w in self.platforms]
            for x0, x1, top in surfaces:
                if self.px + PW > x0 and self.px < x1 and bottom_prev <= top + 0.01 and bottom_new >= top:
                    new_py, self.vy, self.grounded = float(top - PH), 0.0, True
                    break
        self.py = new_py

        if self.px > SIZE - PW:
            self._new_level()
            self.px = 1.0
            info["level_change"] = True
        if self.py > SIZE + 4:
            self._spawn()
            info["respawn"] = True
        return info

    def teleport(self, dx: float, dy: float) -> None:
        self.px = float(np.clip(self.px + dx, 0, SIZE - PW - 1))
        self.py = float(np.clip(self.py + dy, 10, FLOOR - PH))
        self.vy = 0.0

    def _update_world(self) -> None:
        self.particles[:, 1] += self.pspeed
        self.particles[:, 0] += self.rng.uniform(-0.6, 0.6, self.n_particles)
        dead = self.particles[:, 1] >= SIZE
        if dead.any():
            self.particles[dead, 1] = 0
            self.particles[dead, 0] = self.rng.uniform(0, SIZE, int(dead.sum()))
            self.pspeed[dead] = self.rng.uniform(0.6, 2.0, int(dead.sum()))
        self.ex += 0.5 * self.edir
        if self.ex < 16 or self.ex > SIZE - 6:
            self.edir *= -1

    # ---------------------------------------------------------------- rendering
    def render(self) -> np.ndarray:
        top = np.array(colorsys.hsv_to_rgb(self.hue, 0.45, 0.95))
        bot = np.array(colorsys.hsv_to_rgb((self.hue + 0.08) % 1, 0.6, 0.45))
        a = np.linspace(0, 1, SIZE)[:, None, None]
        img = np.broadcast_to((1 - a) * top + a * bot, (SIZE, SIZE, 3)).copy()
        img *= 0.85 + 0.15 * np.sin(0.05 * self.t + self.light_phase)  # lighting drift

        for x, y in self.particles.astype(int):
            if 0 <= x < SIZE and 0 <= y < SIZE:
                img[y, x] = 0.92
        img[FLOOR:] = (0.45, 0.30, 0.15)
        img[FLOOR] = (0.20, 0.70, 0.20)
        for x, y, w in self.platforms:
            img[y:y + 4, x:x + w] = (0.55, 0.35, 0.20)
            img[y, x:x + w] = (0.30, 0.75, 0.30)
        ex = int(round(self.ex))
        img[FLOOR - 4:FLOOR, max(ex, 0):ex + 4] = (0.55, 0.20, 0.70)

        px, py = int(round(self.px)), int(round(self.py))
        y0, y1, x0, x1 = max(py, 0), min(py + PH, SIZE), max(px, 0), min(px + PW, SIZE)
        if y0 < y1 and x0 < x1:
            img[y0:y1, x0:x1] = (0.90, 0.15, 0.15)
            ey, ex_ = py + 1, px + (3 if self.facing > 0 else 0)
            if 0 <= ey < SIZE and 0 <= ex_ < SIZE:
                img[ey, ex_] = (1.0, 1.0, 1.0)
        return (np.clip(img, 0, 1) * 255).astype(np.uint8)


class RandomAgent:
    """Rightward-biased random player that holds each action for a few frames."""

    PROBS = np.array([0.15, 0.15, 0.35, 0.10, 0.10, 0.15])  # noop,left,right,jump,lj,rj

    def __init__(self, rng: np.random.Generator):
        self.rng, self.action, self.hold = rng, NOOP, 0

    def act(self) -> int:
        if self.hold <= 0:
            self.action = int(self.rng.choice(len(ACTIONS), p=self.PROBS))
            self.hold = int(self.rng.integers(3, 12))
        self.hold -= 1
        return self.action
