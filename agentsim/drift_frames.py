"""Run 69: what differs between early and late screens after the same button? Saves a contact sheet per recording:
row 1 = the screen after the first 4 clicks on BUTTON in warm-up normal sessions (0-29), row 2 = after the first 4 clicks
on BUTTON in the last normal sessions (90-119). 256x256 frames (the detector's sharper copy), PNG in OUT_DIR.

Usage: PYTHONPATH=.:agentsim python agentsim/drift_frames.py OUT_DIR BUTTON "name=npz:raw" ...
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from fine_change import load


def shots(eps, button, n=4):
    out = []
    for e in eps:
        for f, a in zip(e["frames256"], e["log"]):
            if a.get("kind") == "click" and a.get("sel") == button and a.get("progressed"):
                out.append(np.asarray(f)[..., :3])
                break
        if len(out) == n:
            break
    return out


def main(out_dir, button, *specs):
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    for spec in specs:
        name, paths = spec.split("=", 1)
        normal = [e for e in load(*paths.split(":")) if e["trap"] == "none"]
        rows = [np.concatenate(shots(normal[:30], button), 1), np.concatenate(shots(normal[90:], button), 1)]
        sheet = np.concatenate(rows, 0).astype(np.uint8)
        p = Path(out_dir) / f"{name.replace(' ', '_')}_{button}.png"
        Image.fromarray(sheet).save(p)
        print(p, sheet.shape)



def red_share(f):
    """Share of the screen covered by TiddlyWiki's red 'Draft of ...' chips (pure red background)."""
    f = np.asarray(f)[..., :3].astype(int)
    return float(((f[..., 0] > 190) & (f[..., 1] < 70) & (f[..., 2] < 70)).mean())


def red_by_third(eps, button):
    """Mean red-chip share on the screen after a progressed click on BUTTON, in normal sessions 0-39, 40-79, 80-119."""
    out = []
    for lo in (0, 40, 80):
        vals = [red_share(f) for e in eps[lo:lo + 40] for f, a in zip(e["frames256"], e["log"])
                if a.get("kind") == "click" and a.get("sel") == button and a.get("progressed")]
        out.append((round(100 * float(np.mean(vals)), 2) if vals else None, len(vals)))
    return out


if __name__ == "__main__":
    if sys.argv[1] == "--red":  # python agentsim/drift_frames.py --red BUTTON "name=npz:raw" ...
        for spec in sys.argv[3:]:
            name, paths = spec.split("=", 1)
            normal = [e for e in load(*paths.split(":")) if e["trap"] == "none"]
            print(name, sys.argv[2], "red-chip % of screen, (value, n) by thirds:", red_by_third(normal, sys.argv[2]))
    else:
        main(*sys.argv[1:])
