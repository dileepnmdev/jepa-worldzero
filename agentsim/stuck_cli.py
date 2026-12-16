"""Command-line stuck detector (run 43). See docs/STUCK_DETECTOR.md.

Input: a session = a folder with screenshots named so that sorting them gives the step order (e.g. 000.png, 001.png, ...)
and actions.json: a list with one action per screenshot, the action that led to it; the first is {"kind": "start"}.
Actions: {"kind": "click"|"type"|"select"|"scroll"|"key"|"navigate"|"wait"|"start", "sel": button/field id or null,
"val": typed text / scroll amount / url or null}.

    python agentsim/stuck_cli.py --warmup WARMUP_DIR --session SESSION_DIR [--session ...] [--no-destination]

WARMUP_DIR holds session folders from normal use of the same website (about 20 is recommended; see run 41).
Output: one JSON line per step of each session: {"session", "step", "alarm", "reasons"}.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stuck_detector import StuckDetector  # noqa: E402

IMG = (".png", ".jpg", ".jpeg")


def load_session(d: Path):
    d = Path(d)
    shots = sorted(p for p in d.iterdir() if p.suffix.lower() in IMG)
    actions = json.loads((d / "actions.json").read_text())
    if len(actions) != len(shots):
        raise SystemExit(f"{d}: {len(shots)} screenshots but {len(actions)} actions; they must match one to one")
    frames = (np.asarray(Image.open(p).convert("RGB")) for p in shots)
    return frames, actions


def sessions_in(d: Path):
    d = Path(d)
    return sorted(p for p in d.iterdir() if p.is_dir() and (p / "actions.json").exists())


def run(warmup_dir, session_dirs, destination=True, out=sys.stdout):
    det = StuckDetector(destination=destination)
    warm = sessions_in(warmup_dir)
    if not warm:
        raise SystemExit(f"no session folders with actions.json in {warmup_dir}")
    det.warm_up(load_session(p) for p in warm)
    for s in session_dirs:
        frames, actions = load_session(Path(s))
        det.reset()
        for t, (f, a) in enumerate(zip(frames, actions)):
            r = det.update(f, a)
            out.write(json.dumps({"session": Path(s).name, "step": t, "alarm": r["alarm"], "reasons": r["reasons"]}) + "\n")
    return det


def main(argv=None):
    ap = argparse.ArgumentParser(description="Flag steps where a computer-use agent looks stuck.")
    ap.add_argument("--warmup", required=True, help="folder of normal session folders from the same website")
    ap.add_argument("--session", required=True, action="append", help="session folder to check (repeatable)")
    ap.add_argument("--no-destination", action="store_true", help="turn off the 'where does this button lead' rule")
    a = ap.parse_args(argv)
    det = run(a.warmup, a.session, destination=not a.no_destination)
    print(json.dumps({"warm_up_sessions": len(sessions_in(a.warmup)), "effect_mode": det.mode,
                      "buttons_known": len(det.button_typical)}), file=sys.stderr)


if __name__ == "__main__":
    main()
