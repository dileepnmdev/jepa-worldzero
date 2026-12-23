"""The best simple stuck detector so far, as one small step-by-step module (runs 9-22).

Three rules, OR'd, with the settings fixed in the research runs (nothing tuned on test data):
  1. Screen-hash: the screen (16x16 average hash of a 64x64 copy) changed by <= 2 bits for >= 3 steps in a row.
     Since run 45 (fine_cells, on by default; False = the old rule): a step only counts as unchanged if also no 8x8-pixel
     cell of a 256x256 copy changed by > 8/255, ignoring cells that change in more than half of the warm-up steps (a clock).
     Small in-place changes (a cart counter, a moved list item) no longer look like "nothing happened". Pass full-size or
     256x256 screenshots; with 64x64 input this check sees only what the 64x64 copy shows.
  2. Per-button click effect: a click is "ineffective" if it changed less than half of what that button usually changes
     (typical effect = median over a warm-up of normal sessions, buttons seen >= 3 times); alarm when >= 2 of the last 5
     actions were ineffective clicks.
  3. Action repetition: the same action (kind, target, value) >= 3 times in the last 4 actions (typing/selecting excluded),
     or an A,B,A,B oscillation.
  I1. Since run 53, optional: if actions carry an "intent" text (what the agent says it is trying to do), alarm when the same
     intent (lower case, spaces collapsed) holds for K steps; K = smallest of 4/6/8 with no alarm on the warm-up sessions.
     Off by itself when the warm-up actions have no intents, so screen-only use is unchanged.
  4. On by default since run 40 (destination=False turns it off; runs 31-40): "where should this button lead?". Warm-up
     remembers the screens (hashes) each button's clicks led to; a click "did not arrive" when the screen after it is more than T bits from all of
     them, T = 95th percentile of the leave-one-session-out distance on the warm-up clicks (set per site). Alarm when >= 2 of
     the last 6 actions were such clicks ON THE SAME BUTTON (run 39: cuts false alarms, setting dest_same_button; False = any
     buttons, as dest_rule.py). Needs warm-up; buttons with < 3 warm-up clicks are ignored. Same as dest_fa.py V2.

Online use (one call per agent step, after the action's screenshot is taken):

    det = StuckDetector()
    det.warm_up(normal_sessions)              # optional; list of (screenshots, actions); without it rule 2 is off.
                                              # It also picks how click effects are measured (all / masked / new, run 26)
                                              # unless StuckDetector(mode=...) fixes it.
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

SETTINGS = {"hash_bits": 2, "hash_run": 3, "ratio": 0.5, "bad_clicks": 2, "click_window": 5, "rep_k": 3, "rep_w": 4,
            "dest_pct": 95, "dest_misses": 2, "dest_window": 6,
            "dest_same_button": True,
            # rule 1 options (run 45): fine_cells on by default; still_patches / unchanged_hash candidates (off)
            "still_patches": False, "unchanged_hash": 16, "fine_cells": True,
            "fine_clicks_only": False,                            # run 46 candidate (rejected, off)
            "circles": False, "circle_windows": (6, 8, 10, 12, 16),  # run 49 candidate rule 5 (rejected, off)
            "clicks_only": False, "click_ns": (3, 4, 5),          # run 50 candidate for rule 2 (rejected, off)
            # rule I1, on since run 53: only active when warm-up actions carry an "intent" text (docs/INTENT_SIGNAL.md)
            "intent": True, "intent_ks": (4, 6, 8),
            "intent_match": "jaccard",  # run 55: word overlap >= 0.5 after filler words (benefit unproven on honest labels, run 60)
            "nav_dest": False,          # run 62 candidate (not adopted): rule 4 also checks address-bar visits (per URL path)
            "dest_consistent": False,   # run 67 candidate (rejected): rule 4 only for buttons whose warm-up destinations look alike
            "repeat_learned": False,    # run 67 candidate (rejected): action keys that repeat in warm-up are exempt from rule 3
            "dest_online": False,       # run 68 candidate: rule 4 keeps learning destinations from clean, changing clicks
            "look_guard": False,        # run 76 candidate (rejected): rule 4 skips screens whose brightness make-up is unlike any warm-up screen
            "look_layout": True,        # run 79, adopted (pre-registered): the session look check also compares the first 3 screens' layout (ahash)
            "pause_grace": False,       # run 84 candidate: runs made only of waits/scrolls need 5 steps before rules 1 and 3 fire
            "dest_selfcheck": True,     # run 93 (adopted): switch rule 4 off if, inside warm-up, >10% of clicks land on unknown destinations
            "dest_confirm": False,      # run 91 candidate: learn an unknown destination once the next click from it lands somewhere known
            "click_shift": False,       # run 88 candidate: a click whose screen change is only a vertical scroll counts as no effect
            "start_grace": True,        # run 85 (adopted): waits/scrolls before the session's first other action need 5 steps before rules 1 and 3 fire
            "look_session": True,       # run 77, adopted (pre-registered): rule 4 off for a session whose first 3 screens all look unlike warm-up
            "selfcheck_full_T": False,  # run 102 candidate: the self-check judges with the threshold learned on the whole warm-up
            "selfcheck_buttons": False, # run 102 candidate 2: judge per button (whole-warm-up threshold); drop only buttons with
                                        # >10% unknown destinations (10+ clicks) instead of switching rule 4 off
            "osc_learned": False,       # run 115 candidate (rejected): pairs that go back and forth in warm-up are exempt from rule 3's back-and-forth
            "dest_gate": True,          # run 128 (adopted, with gate_clean + gate_quiet): rule 4 stops judging a button whose recent clicks (across sessions) mostly land somewhere unknown
            "gate_clean": True,         # run 128 (adopted): the gate only learns from sessions with no alarm except rule 4's
            "gate_quiet": True,         # run 128 (adopted): with gate_clean, only sessions with no alarm at all feed the gate
            "gate_n": 20, "gate_min": 10, "gate_rate": 0.3,
            "typing_judged": False,     # run 121 candidate (rejected): rule 2 also judges typing against that field's typical effect
            "same_return": True, # run 118 (adopted): a reload / address-bar visit that lands on the same screen keeps rule 1's run
            "return_fallback": True,    # run 122 (adopted): same_return tolerance when dest_T is 0 (rule 4 off)
            "quiet_keys": True,         # run 114 (adopted): rule 1 needs 5 steps when the unchanged run is normally-quiet actions
            "unknown_typ": True,        # run 112 (adopted): rule 2 judges never-warmed-up buttons against the median typical effect
            "dest_features": None}      # run 97 candidate: callable img -> L2-normed vector (pretrained.Encoder); rule 4 compares
                                        # destinations by cosine distance of these features instead of the 16x16 hash
NO_REPEAT = ("type", "select", "start")


def to64(img: np.ndarray) -> np.ndarray:
    img = np.asarray(img)[..., :3]
    if img.shape[:2] == (64, 64):
        return img.astype(np.uint8)
    from PIL import Image
    return np.asarray(Image.fromarray(img.astype(np.uint8)).resize((64, 64), Image.BOX))


def to256(img: np.ndarray) -> np.ndarray:
    img = np.asarray(img)[..., :3]
    if img.shape[:2] == (256, 256):
        return img.astype(np.uint8)
    from PIL import Image
    return np.asarray(Image.fromarray(img.astype(np.uint8)).resize((256, 256), Image.BOX))


def fine_changed(prev: np.ndarray | None, cur: np.ndarray) -> np.ndarray:
    """32x32 grid on a 256x256 copy: which 8x8-pixel cells changed by more than 8/255 (all True for the first screen)."""
    if prev is None:
        return np.ones((32, 32), bool)
    d = np.abs(cur.astype(np.float32) / 255 - prev.astype(np.float32) / 255).mean(-1)
    return d.reshape(32, 8, 32, 8).mean((1, 3)) > 8 / 255


def grey_hist(f64: np.ndarray, bins: int = 8) -> np.ndarray:
    """Run 76 look guard: share of pixels in each of 8 grey levels (sums to 1)."""
    g = np.asarray(f64, float)[..., :3].mean(-1)
    return np.histogram(g, bins=bins, range=(0, 256))[0] / g.size


def ahash(f64: np.ndarray, n: int = 16) -> np.ndarray:
    g = f64.astype(np.float32).mean(-1).reshape(n, 64 // n, n, 64 // n).mean((1, 3)).reshape(-1)
    return g > g.mean()


def changed_patches(prev: np.ndarray | None, cur: np.ndarray) -> np.ndarray:
    """8x8 grid: which 8x8-pixel patches changed by more than 8/255 (all True for the first screen)."""
    if prev is None:
        return np.ones((8, 8), bool)
    d = np.abs(cur.astype(np.float32) / 255 - prev.astype(np.float32) / 255).mean(-1)
    return d.reshape(8, 8, 8, 8).mean((1, 3)) > 8 / 255


def pure_shift(prev: np.ndarray | None, cur: np.ndarray, tol: float = 4 / 255, min_rows: int = 32) -> bool:
    """Run 88 click_shift: True if cur is prev moved up or down (some shift != 0 matches on the overlap within tol,
    and no shift is needed: the unshifted screens differ by more than tol)."""
    if prev is None:
        return False
    a, b = prev.astype(np.float32).mean(-1) / 255, cur.astype(np.float32).mean(-1) / 255
    if np.abs(a - b).mean() <= tol:
        return False
    n = a.shape[0]
    for dy in range(1, n - min_rows + 1):
        if np.abs(a[dy:] - b[:n - dy]).mean() <= tol or np.abs(a[:n - dy] - b[dy:]).mean() <= tol:
            return True
    return False


def effect(prev: np.ndarray | None, cur: np.ndarray) -> float:
    """Fraction of 8x8 patches whose mean absolute colour change exceeds 8/255 (1.0 for the first screen)."""
    return float(changed_patches(prev, cur).mean())


def mode_effect(d: np.ndarray, d_prev: np.ndarray | None, mode: str, keep: np.ndarray | None) -> float:
    """Click effect from the changed-patch grid: "all" patches, "new" ones (not changing the step before) or "masked"
    (patches that move in most normal steps are left out)."""
    if mode == "new" and d_prev is not None:
        d = d & ~d_prev
    if mode == "masked":
        return float(d[keep].mean()) if keep.any() else 0.0
    return float(d.mean())


def circle_mask(hs: list, T: float, W: int) -> list[bool]:
    """Rule 5 (run 49 candidate): step t alarms when none of the last W screens was new, i.e. each was within T bits of a
    screen seen earlier in the same session."""
    new, out = [], []
    for t, h in enumerate(hs):
        new.append(t == 0 or int((np.array(hs[:t]) != h).sum(1).min()) > T)
        out.append(t >= W and not any(new[t - W + 1:t + 1]))
    return out


def norm_intent(t, match: str = "exact") -> str | None:
    if not t:
        return None
    w = str(t).lower().split()
    if match in ("jaccard", "jaccard_tri"):   # run 55: drop filler words and punctuation, keep the word set (compared in same_intent)
        w = [x.strip(":()\"'.,!?") for x in w]
        return " ".join(sorted({x for x in w if x and x not in FILLER}))
    return " ".join(w[:3] if match == "prefix3" else w)


FILLER = {"try", "again", "retry", "another", "way", "now", "next", "i", "will", "the", "a", "to", "please"}


def same_intent(i, last, match: str = "exact") -> bool:
    """Two normalised intents name the same goal. "jaccard" (run 55, fixed in the run-54 backlog): word sets overlap >= 0.5."""
    if i is None or last is None:
        return False
    if match not in ("jaccard", "jaccard_tri"):
        return i == last
    a, b = set(i.split()), set(last.split())
    if a == b or (bool(a | b) and len(a & b) / len(a | b) >= 0.5):
        return True
    if match == "jaccard_tri":   # run 57 candidate: OR character 3-gram Jaccard >= 0.4 on the filler-stripped text
        ta, tb = trigrams(i), trigrams(last)
        return bool(ta | tb) and len(ta & tb) / len(ta | tb) >= 0.4
    return False


def trigrams(t: str) -> set:
    t = f" {t} "
    return {t[k:k + 3] for k in range(len(t) - 2)}


def intent_mask(acts: list, K: int, match: str = "exact") -> list[bool]:
    """Rule I1 (run 53): the same normalised intent for >= K steps in a row."""
    out, last, run = [], None, 0
    for a in acts:
        i = norm_intent(a.get("intent"), match)
        run = run + 1 if same_intent(i, last, match) else (1 if i is not None else 0)
        last = i
        out.append(run >= K)
    return out


def nav_path(url: str) -> str:
    """URL path of an address-bar visit, query and fragment dropped (run 62)."""
    return url.split("#")[0].split("?")[0] or "/"


def count_runs(mask: list[bool], merge_gap: int = 1) -> int:
    """Number of alarm events in a per-step mask (runs closer than merge_gap+1 steps count as one, as in common.py)."""
    n, last_end, t = 0, None, 0
    while t < len(mask):
        if mask[t]:
            b = t
            while t < len(mask) and mask[t]:
                t += 1
            if last_end is None or b - last_end > merge_gap:
                n += 1
            last_end = t
        else:
            t += 1
    return n


def is_return(action: dict) -> bool:   # run 118: actions that reload or revisit a page
    return (action.get("kind") == "key" and action.get("sel") == "reload") or \
        (action.get("kind") == "navigate" and action.get("sel") == "address-bar")


def key(action: dict) -> tuple:
    return (action.get("kind"), action.get("sel"), action.get("val"))


class StuckDetector:
    MODES = ("all", "masked", "new")

    def __init__(self, mode: str | None = None, destination: bool = True, **settings):
        """mode: how to measure a click's effect ("all", "masked", "new"); None = choose it in warm_up.
        destination: also use rule 4 (where each button usually leads); on by default since run 40."""
        self.s = {**SETTINGS, **settings}
        self.destination = destination
        self.dest_known: dict[str, np.ndarray] = {}
        self.nav_known: dict[str, np.ndarray] = {}
        self.dest_T = 0.0
        self.look_hists, self.look_T = None, None
        self.layout_first, self.layout_T = None, None
        self.fixed_mode = mode
        self.mode = mode or "all"
        self.keep = np.ones((8, 8), bool)
        self.fine_keep = np.ones((32, 32), bool)
        self.circle_W = None
        self.click_N = None
        self.intent_K = None
        self.repeat_exempt: set = set()
        self.button_typical: dict[str, float] = {}
        self.quiet: set = set()                    # run 114 quiet_keys (learned in warm_up)
        self.return_normal: set = set()            # run 118 same_return (learned in warm_up)
        self.return_T = None                       # run 122 return_fallback (learned in warm_up)
        self.gate_hist: dict = {}                  # run 127 dest_gate: kept across sessions (not cleared by reset)
        self.gate_pending, self.gate_other = [], False   # run 127 gate_clean: this session's outcomes, other rules fired
        self.type_typical: dict = {}               # run 121 typing_judged (learned in warm_up)
        self.osc_pairs: set = set()                # run 115 osc_learned (learned in warm_up)
        self.warm_up_alarms: dict[str, int] = {}
        self.reset()

    def _stats(self, grids, actions_list, mode, keep):
        per = defaultdict(list)
        for g, acts in zip(grids, actions_list):
            for t, a in enumerate(acts):
                if a.get("kind") == "click" and a.get("sel"):
                    per[a["sel"]].append(mode_effect(g[t], g[t - 1] if t >= 2 else None, mode, keep))
        return {b: float(np.median(v)) for b, v in per.items() if len(v) >= 3}

    def _button_mask(self, g, acts, typical, mode, keep):
        s, bad, out = self.s, deque(maxlen=self.s["click_window"]), []
        for t, a in enumerate(acts):
            typ = typical.get(a.get("sel"))
            e = mode_effect(g[t], g[t - 1] if t >= 2 else None, mode, keep)
            bad.append(bool(a.get("kind") == "click" and typ and e < s["ratio"] * typ))
            out.append(sum(bad) >= s["bad_clicks"])
        return out

    def _click_mask(self, g, acts, typical, mode, keep, N):
        """Run 50 candidate: >= bad_clicks ineffective clicks among the last N CLICKS (other actions in between ignored)."""
        s, bad, out = self.s, deque(maxlen=N), []
        for t, a in enumerate(acts):
            if a.get("kind") == "click":
                typ = typical.get(a.get("sel"))
                e = mode_effect(g[t], g[t - 1] if t >= 2 else None, mode, keep)
                bad.append(bool(typ and e < s["ratio"] * typ))
            out.append(sum(bad) >= s["bad_clicks"])
        return out

    @staticmethod
    def _keep(grids):
        return np.concatenate([g[1:] for g in grids]).mean(0) <= 0.5

    def warm_up(self, sessions) -> dict:
        """sessions: iterable of (screenshots, actions) from normal use. Learns each button's typical click effect and, unless
        a mode was given, picks the effect mode with the fewest alarms on these normal sessions (leave-one-out; ties in the
        order all, masked, new). Returns the typical effects."""
        self.selfcheck_share = None
        if self.destination and self.s["dest_selfcheck"]:   # run 93: does rule 4 hold up inside the warm-up itself?
            sessions = [(list(f), list(a)) for f, a in sessions]   # frames may be one-pass iterators (stuck_cli)
            half = len(sessions) // 2
        if self.destination and self.s["dest_selfcheck"] and half >= 2:   # needs at least 2 sessions per half
            sub = StuckDetector(destination=True, **{**self.s, "dest_selfcheck": False, "dest_gate": False, "gate_clean": False, "gate_quiet": False})   # run 127: self-check without the gate
            sub.warm_up(sessions[:half])
            if self.s["selfcheck_full_T"] or self.s["selfcheck_buttons"]:   # run 102: judge with the threshold the detector will use (whole warm-up), not the half's
                full = StuckDetector(destination=True, **{**self.s, "dest_selfcheck": False, "dest_gate": False})
                full._learn_destinations([[ahash(to64(f)) for f in fr] for fr, _ in sessions], [list(a) for _, a in sessions])
                sub.dest_T = full.dest_T
            n = m = 0
            per = defaultdict(lambda: [0, 0])
            for frames, actions in sessions[half:]:
                sub.reset()
                for f, a in zip(frames, actions):
                    out = sub.update(f, a)
                    if a.get("kind") == "click" and sub.dest_known.get(a.get("sel")) is not None and \
                            not [r for r in out["reasons"] if "lead anywhere" not in r]:
                        n += 1
                        m += sub.miss[-1] is not None
                        per[a.get("sel")][0] += 1
                        per[a.get("sel")][1] += sub.miss[-1] is not None
            self.selfcheck_share = m / n if n else 0.0
            if self.s["selfcheck_buttons"]:
                self.selfcheck_drop = {b for b, (k, j) in per.items() if k >= 10 and j / k > 0.10}
            elif self.selfcheck_share > 0.10:
                self.destination = False
        grids, acts, hashes, fine, looks, feats = [], [], [], [], [], []
        ff = self.s["dest_features"]
        for frames, actions in sessions:
            prev, g, hs, p256 = None, [], [], None
            looks.append([])
            actions = list(actions)
            if ff is not None:   # run 97: features only where rule 4 needs them (screens right after clicks)
                frames = list(frames)
                feats.append([ff(img) if t < len(actions) and actions[t].get("kind") == "click" else None
                              for t, img in enumerate(frames)])
            for img in frames:
                cur = to64(img)
                if self.s["look_guard"] or self.s["look_session"]:
                    looks[-1].append(grey_hist(cur))
                g.append(changed_patches(prev, cur))
                hs.append(ahash(cur))
                prev = cur
                if self.s["fine_cells"]:
                    c256 = to256(img)
                    if p256 is not None:
                        fine.append(fine_changed(p256, c256))
                    p256 = c256
            grids.append(np.array(g))
            hashes.append(hs)
            acts.append(list(actions))
        if self.destination or self.s["circles"]:
            self._learn_destinations(feats if ff is not None else hashes, acts)
            for b in getattr(self, "selfcheck_drop", ()):   # run 102 candidate 2
                self.dest_known.pop(b, None)
        if self.s["look_guard"] or self.s["look_session"]:   # run 76: look_T = largest distance of a warm-up screen to the nearest one of other sessions
            allh = np.vstack([np.array(x) for x in looks if x])
            sid = np.concatenate([np.full(len(x), i) for i, x in enumerate(looks) if x])
            d = np.abs(allh[:, None, :] - allh[None, :, :]).sum(-1)
            d[sid[:, None] == sid[None, :]] = np.inf
            nn = d.min(1)
            self.look_hists, self.look_T = allh, float(nn[np.isfinite(nn)].max()) if np.isfinite(nn).any() else None
        if self.s["look_layout"]:   # run 79: layout_T = largest distance of a warm-up session's first-3 screen to the nearest
            firsts = [(i, h) for i, hs in enumerate(hashes) for h in hs[:3]]   # first-3 screen of the other warm-up sessions
            fh, fs = np.array([h for _, h in firsts]), np.array([i for i, _ in firsts])
            d = (fh[:, None, :] != fh[None, :, :]).sum(-1).astype(float)
            d[fs[:, None] == fs[None, :]] = np.inf
            nn = d.min(1)
            self.layout_first = fh
            self.layout_T = float(nn[np.isfinite(nn)].max()) if np.isfinite(nn).any() else None
        if self.s["circles"]:   # run 49: smallest window with no rule-5 alarm on the warm-up sessions, else rule 5 stays off
            self.circle_W = next((W for W in self.s["circle_windows"]
                                  if all(count_runs(circle_mask(hs, self.dest_T, W)) == 0 for hs in hashes)), None)
        if self.fixed_mode is None and len(grids) >= 2:
            for m in self.MODES:
                n = 0
                for i in range(len(grids)):
                    rg, ra = grids[:i] + grids[i + 1:], acts[:i] + acts[i + 1:]
                    keep = self._keep(rg)
                    n += count_runs(self._button_mask(grids[i], acts[i], self._stats(rg, ra, m, keep), m, keep))
                self.warm_up_alarms[m] = n
            self.mode = min(self.MODES, key=lambda m: (self.warm_up_alarms[m], self.MODES.index(m)))
        self.keep = self._keep(grids) if grids else np.ones((8, 8), bool)
        if fine:   # run 45 candidate (c): cells that change in most normal steps (the clock) are ignored by rule 1
            self.fine_keep = np.mean(fine, 0) <= 0.5
        self.button_typical = self._stats(grids, acts, self.mode, self.keep)
        self.type_typical = {}
        if self.s["typing_judged"]:   # run 121: typical effect of typing into each field
            per = defaultdict(list)
            for g, a_s in zip(grids, acts):
                for t, a in enumerate(a_s):
                    if a.get("kind") == "type" and a.get("sel") and t < len(g):
                        per[a["sel"]].append(mode_effect(g[t], g[t - 1] if t >= 2 else None, self.mode, self.keep))
            self.type_typical = {b: float(np.median(v)) for b, v in per.items() if len(v) >= 3}
        self.quiet = set()
        if self.s["quiet_keys"]:   # run 114: actions that leave the screen unchanged in 60%+ of 5+ warm-up uses
            cnt, still = {}, {}
            for hs, a_s in zip(hashes, acts):
                for t in range(1, min(len(hs), len(a_s))):
                    a = a_s[t]
                    if a.get("kind") in ("wait", "scroll", "start", None):
                        continue
                    k = key(a)
                    cnt[k] = cnt.get(k, 0) + 1
                    still[k] = still.get(k, 0) + int(int((hs[t] != hs[t - 1]).sum()) <= self.s["hash_bits"])
            self.quiet = {k for k, n in cnt.items() if n >= 5 and still[k] >= 0.6 * n}
        self.return_normal = set()
        if self.s["same_return"]:   # run 118: reload / address-bar actions that return to the same screen in 60%+ of warm-up uses
            cnt, same_n = {}, {}
            for hs, a_s in zip(hashes, acts):
                for t in range(1, min(len(hs), len(a_s))):
                    if is_return(a_s[t]):
                        k = key(a_s[t])[:2]
                        cnt[k] = cnt.get(k, 0) + 1
                        same_n[k] = same_n.get(k, 0) + int(int((hs[t] != hs[t - 1]).sum()) <= self.dest_T)
            self.return_normal = {k for k, n in cnt.items() if same_n[k] >= 0.6 * n}
        self.return_T = None
        if self.s["same_return"] and self.s["return_fallback"] and not self.dest_T:   # run 122 (adopted)
            dd = [int((hs[t] != hs[t - 1]).sum()) for hs, a_s in zip(hashes, acts)
                  for t in range(1, min(len(hs), len(a_s))) if is_return(a_s[t])]
            if len(dd) >= 5:
                self.return_T = 0.25 * float(np.median(dd))
        self.osc_pairs = set()
        if self.s["osc_learned"]:   # run 115: (kind, sel) pairs that go A B A B in a warm-up session
            for a_s in acts:
                ks = [key(a)[:2] for a in a_s]
                for t in range(3, len(ks)):
                    if ks[t] == ks[t - 2] and ks[t - 1] == ks[t - 3] and ks[t] != ks[t - 1]:
                        self.osc_pairs.add(frozenset((ks[t], ks[t - 1])))
        if self.s["repeat_learned"]:   # run 67: keys that already repeat rep_k times within rep_w steps in a warm-up session
            w, kk = self.s["rep_w"], self.s["rep_k"]
            for a_s in acts:
                ks = [key(a) for a in a_s]
                for t in range(len(ks)):
                    win = ks[max(0, t - w + 1):t + 1]
                    if ks[t][0] not in NO_REPEAT and win.count(ks[t]) >= kk:
                        self.repeat_exempt.add(ks[t])
        if self.s["intent"]:   # run 53: smallest K with no I1 alarm on warm-up; off if the warm-up has no intents
            has = any(a.get("intent") for a_s in acts for a in a_s)
            self.intent_K = next((K for K in self.s["intent_ks"] if all(count_runs(intent_mask(a_s, K, self.s["intent_match"])) == 0 for a_s in acts)),
                                 None) if has else None
        if self.s["clicks_only"] and len(grids) >= 2:   # run 50: smallest N with no leave-one-out alarm on warm-up, else off
            def loo_alarms(N):
                n = 0
                for i in range(len(grids)):
                    rg, ra = grids[:i] + grids[i + 1:], acts[:i] + acts[i + 1:]
                    keep = self._keep(rg)
                    n += count_runs(self._click_mask(grids[i], acts[i], self._stats(rg, ra, self.mode, keep), self.mode, keep, N))
                return n
            self.click_N = next((N for N in self.s["click_ns"] if loo_alarms(N) == 0), None)
        return self.button_typical

    def _dist(self, known, h):
        """Destination distances: differing hash bits, or (run 97, dest_features) cosine distance of L2-normed features."""
        if self.s["dest_features"] is not None:
            return 1.0 - known @ h
        return (known != h).sum(1)

    def _learn_destinations(self, hashes, acts):
        per = defaultdict(list)
        for i, (hs, a_s) in enumerate(zip(hashes, acts)):
            for t, a in enumerate(a_s):
                if a.get("kind") == "click" and a.get("sel") and t < len(hs):
                    per[a["sel"]].append((i, hs[t]))   # hs[t] is a hash, or a feature vector with dest_features
        self.dest_known = {b: np.array([h for _, h in v]) for b, v in per.items() if len(v) >= 3}
        if self.s["nav_dest"]:   # run 62: screens right after address-bar visits, per URL path (query dropped)
            nav = defaultdict(list)
            for hs, a_s in zip(hashes, acts):
                for t, a in enumerate(a_s):
                    if a.get("kind") == "navigate" and isinstance(a.get("val"), str) and t < len(hs):
                        nav[nav_path(a["val"])].append(hs[t])
            self.nav_known = {p: np.array(v) for p, v in nav.items() if len(v) >= 3}
        loo = []
        for b, v in per.items():
            if b not in self.dest_known:
                continue
            for i, h in v:
                others = [g for j, g in v if j != i]
                if others:
                    loo.append(float(self._dist(np.array(others), h).min()))
        self.dest_T = float(np.percentile(loo, self.s["dest_pct"])) if loo else 0.0
        if self.s["dest_consistent"]:   # run 67: drop buttons whose median leave-one-out destination distance exceeds dest_T
            keep = {}
            for b, v in per.items():
                if b not in self.dest_known:
                    continue
                d = [int((np.array([g for j, g in v if j != i]) != h).sum(1).min()) for i, h in v if any(j != i for j, _ in v)]
                if d and float(np.median(d)) <= self.dest_T:
                    keep[b] = self.dest_known[b]
            self.dest_known = keep

    def reset(self):
        if self.s["gate_clean"]:   # run 127 variant: commit the finished session's rule-4 outcomes if it was otherwise quiet
            if getattr(self, "gate_pending", None) and not self.gate_other:
                for b, u in self.gate_pending:
                    self.gate_hist.setdefault(b, deque(maxlen=self.s["gate_n"])).append(u)
            self.gate_pending, self.gate_other = [], False
        self.prev, self.prev_hash, self.run, self.prev_grid, self.t = None, None, 0, None, 0
        self.prev_fine = self.prev256 = None
        self.seen, self.new_hist = [], deque(maxlen=16)
        self.click_bad = deque(maxlen=max(self.s["click_ns"]))
        self.last_intent, self.intent_run = None, 0
        self.bad = deque(maxlen=self.s["click_window"])
        self.keys = deque(maxlen=max(self.s["rep_w"], 4))
        self.miss = deque(maxlen=self.s["dest_window"])
        self.look_far, self.look_off = [], False   # run 77 look_session
        self.idle_run = 0                          # run 84 pause_grace
        self.quiet_run, self.since_quiet = 0, 10 ** 6   # run 114 quiet_keys
        self.acted = False                         # run 85 start_grace: any action other than wait/scroll seen yet
        self.pending = []                          # run 91 dest_confirm: [button, screen hash, steps left]
        self.layout_far = []                       # run 79 look_layout

    def update(self, screenshot, action: dict) -> dict:
        s, cur = self.s, to64(screenshot)
        h = ahash(cur)
        g = changed_patches(self.prev, cur)
        if s["unchanged_hash"] == 16:
            same = self.prev_hash is not None and int((h != self.prev_hash).sum()) <= s["hash_bits"]
        else:   # run 45 candidate (b): finer hash for rule 1 only, bit threshold scaled with the number of cells
            hf, n = ahash(cur, s["unchanged_hash"]), s["unchanged_hash"]
            same = self.prev_fine is not None and int((hf != self.prev_fine).sum()) <= s["hash_bits"] * (n // 16) ** 2
            self.prev_fine = hf
        if s["fine_cells"]:   # run 45 candidate (c): a step is unchanged only if no (non-clock) cell of a 256x256 copy changed
            c256 = to256(screenshot)
            use = not s["fine_clicks_only"] or action.get("kind") == "click"
            if use and self.prev256 is not None and (fine_changed(self.prev256, c256) & self.fine_keep).any():
                same = False
            self.prev256 = c256
        if s["still_patches"] and self.prev is not None and g.any():   # run 45 candidate (a): any changed patch = not unchanged
            same = False
        if s["same_return"] and not same and is_return(action) and key(action)[:2] not in self.return_normal \
                and self.prev_hash is not None and int((h != self.prev_hash).sum()) <= (self.dest_T if getattr(self, "return_T", None) is None else self.return_T):
            same = True   # run 118 (adopted): the reload / address-bar visit came back to the same screen
        self.run = self.run + 1 if same else 0
        self.idle_run = self.idle_run + 1 if action.get("kind") in ("wait", "scroll") else 0
        if action.get("kind") not in ("wait", "scroll", "start", None):
            self.acted = True
        grace = s["pause_grace"] or (s["start_grace"] and not self.acted)
        e = mode_effect(g, self.prev_grid if self.t >= 2 else None, self.mode, self.keep)
        sel, typ = action.get("sel"), self.button_typical.get(action.get("sel"))
        if typ is None and s["unknown_typ"] and action.get("kind") == "click" and sel is not None:
            known = [v for v in self.button_typical.values() if v]   # run 112 candidate
            typ = float(np.median(known)) if known else None
        if s["click_shift"] and action.get("kind") == "click" and pure_shift(self.prev, cur):
            e = 0.0   # run 88: the screen only scrolled (e.g. to a dead link below the fold)
        self.last_effect, self.last_typ = e, typ   # run 87 diagnosis (dead_effect.py)
        judged = action.get("kind") == "click"
        if s["typing_judged"] and action.get("kind") == "type":   # run 121 candidate
            typ, judged = self.type_typical.get(sel), True
        self.bad.append(bool(judged and typ and e < s["ratio"] * typ))
        known = self.dest_known.get(sel) if self.destination and action.get("kind") == "click" else None
        tag = sel
        if self.destination and s["nav_dest"] and action.get("kind") == "navigate" and isinstance(action.get("val"), str):
            known, tag = self.nav_known.get(nav_path(action["val"])), "address bar"   # all address-bar misses count together
        if self.s["look_session"] and self.look_T is not None and self.t < 3:   # run 77: judge the look on screens 0-2 only
            self.look_far.append(bool(np.abs(self.look_hists - grey_hist(cur)).sum(1).min() > self.look_T))
            self.look_off = len(self.look_far) == 3 and all(self.look_far)
            if self.s["look_layout"] and self.layout_T is not None:
                self.layout_far.append(bool((self.layout_first != h).sum(1).min() > self.layout_T))
                self.look_off = self.look_off or (len(self.layout_far) == 3 and all(self.layout_far))
        if self.look_off and self.t >= 3:
            known = None   # run 77: this session started with a look unlike warm-up (theme change?): rule 4 is off for it
        if known is not None and self.s["look_guard"] and self.look_T is not None and \
                np.abs(self.look_hists - grey_hist(cur)).sum(1).min() > self.look_T:
            known = None   # run 76: this screen looks unlike every warm-up screen (theme change?): rule 4 does not judge it
        hd = h if known is None or s["dest_features"] is None or tag != sel else s["dest_features"](screenshot)
        if s["dest_gate"] and known is not None and tag == sel:   # run 127 candidate
            hist = self.gate_hist.setdefault(sel, deque(maxlen=s["gate_n"]))
            gated = len(hist) >= s["gate_min"] and sum(hist) > s["gate_rate"] * len(hist)
            u = bool(self._dist(known, hd).min() > self.dest_T)
            if s["gate_clean"]:
                self.gate_pending.append((sel, u))
            else:
                hist.append(u)
            if gated:
                known = None
        missed = known is not None and self._dist(known, hd).min() > self.dest_T
        self.miss.append(tag if missed else None)
        if s["dest_confirm"] and tag == sel and action.get("kind") == "click" and known is not None:
            if not missed and self.pending:   # run 91: this click from the remembered screen landed on a known place
                for b, hh, _ in self.pending:
                    self.dest_known[b] = np.vstack([self.dest_known[b], hh[None]])[-200:]
                self.pending = []
            self.pending = [[b, hh, n - 1] for b, hh, n in self.pending if n > 1]
            if missed:
                self.pending.append([sel, h, 3])
        k = key(action)
        self.keys.append(k)
        ks = list(self.keys)
        repeat = k[0] not in NO_REPEAT and ks[-s["rep_w"]:].count(k) >= s["rep_k"] and k not in self.repeat_exempt
        osc = len(ks) >= 4 and ks[-1] == ks[-3] and ks[-2] == ks[-4] and ks[-1] != ks[-2]
        if osc and s["osc_learned"] and frozenset((ks[-1][:2], ks[-2][:2])) in self.osc_pairs:
            osc = False   # run 115 candidate
        reasons = []
        if s["circles"]:
            self.new_hist.append(not self.seen or int((np.array(self.seen) != h).sum(1).min()) > self.dest_T)
            self.seen.append(h)
            W = self.circle_W
            if W and len(self.seen) > W and not any(list(self.new_hist)[-W:]):
                reasons.append("going in circles (no new screen)")
        if s["intent"]:
            i = norm_intent(action.get("intent"), s["intent_match"])
            self.intent_run = self.intent_run + 1 if same_intent(i, self.last_intent, s["intent_match"]) else (1 if i is not None else 0)
            self.last_intent = i
            if self.intent_K and self.intent_run >= self.intent_K:
                reasons.append("same goal for many steps")
        idle_only = grace and self.idle_run >= self.run   # run 84: the unchanged run is all waits/scrolls
        if s["quiet_keys"]:   # run 114 (adopted)
            idle = action.get("kind") in ("wait", "scroll")
            q = key(action) in self.quiet
            self.quiet_run = self.quiet_run + 1 if (idle or q) else 0
            self.since_quiet = 0 if q else self.since_quiet + 1
            if self.run and self.quiet_run >= self.run and self.since_quiet < self.run:
                idle_only = True
        if self.run >= (5 if idle_only else s["hash_run"]):
            reasons.append("screen unchanged")
        if s["clicks_only"] and action.get("kind") == "click":
            self.click_bad.append(self.bad[-1])
        clicks_rule = bool(s["clicks_only"] and self.click_N and sum(list(self.click_bad)[-self.click_N:]) >= s["bad_clicks"])
        if sum(self.bad) >= s["bad_clicks"] or clicks_rule:
            reasons.append(f"clicks did nothing (last: {sel})" if sel else "clicks did nothing")
        if grace and (repeat or osc) and k[0] in ("wait", "scroll") and \
                (not osc or ks[-2][0] in ("wait", "scroll")) and self.idle_run < 5:
            repeat = osc = False   # run 84: repeated waits/scrolls only count from 5 idle steps in a row
        if repeat or osc:
            reasons.append("same action repeated" if repeat else "going back and forth")
        misses = [m for m in self.miss if m is not None]
        n_miss = max((misses.count(b) for b in set(misses)), default=0) if s["dest_same_button"] else len(misses)
        if n_miss >= s["dest_misses"]:
            reasons.append(f"clicks did not lead anywhere expected (last: {sel})" if sel else "clicks did not lead anywhere expected")
        if s["dest_online"] and not reasons and not same and known is not None and tag == sel and action.get("kind") == "click":
            self.dest_known[sel] = np.vstack([self.dest_known[sel], h[None]])[-200:]   # run 68: keep learning (newest 200)
        self.prev, self.prev_hash, self.prev_grid, self.t = cur, h, g, self.t + 1
        if s["gate_clean"] and any(s["gate_quiet"] or not r.startswith("clicks did not lead") for r in reasons):
            self.gate_other = True
        return {"alarm": bool(reasons), "reasons": reasons, "effect": e}
