"""Run 43: check that stuck_cli.py gives the same per-step alarms as StuckDetector on a real recording.

Exports a recording's stored 64x64 frames and actions into the CLI's folder format (warm-up = first 20 normal sessions,
check = 20 trap + 20 normal test sessions), runs the CLI, and compares with StuckDetector fed the same data directly.

Usage: PYTHONPATH=.:agentsim python agentsim/check_cli.py OUT_TMP_DIR REPORT_DIR NPZ RAW
"""
from __future__ import annotations

import io
import json
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image

import stuck_cli
from common import load_range
from stuck_detector import StuckDetector


def export(e, d: Path):
    d.mkdir(parents=True, exist_ok=True)
    for i, f in enumerate(e["frames"]):
        Image.fromarray(np.asarray(f, np.uint8)).save(d / f"{i:03d}.png")
    acts = [{"kind": a.get("kind"), "sel": a.get("sel"), "val": a.get("val")} for a in e["log"]]
    (d / "actions.json").write_text(json.dumps(acts))
    return acts


def main(tmp, report, npz, raw):
    eps = load_range(npz, raw, range(len(list(Path(npz).glob("ep_*.npz")))))
    clean = [e for e in eps if e["trap"] == "none"]
    trap = [e for e in eps if e["trap"] != "none" and e["labels"]]
    tmp = Path(tmp)
    warm = clean[:20]
    check = trap[::6][:20] + clean[30:50]
    wa = [export(e, tmp / "warm" / f"w{i:02d}") for i, e in enumerate(warm)]
    ca = [export(e, tmp / "check" / f"c{i:02d}") for i, e in enumerate(check)]
    t0 = time.time()
    buf = io.StringIO()
    stuck_cli.run(tmp / "warm", sorted((tmp / "check").iterdir()), out=buf)
    secs = time.time() - t0
    cli = [json.loads(x) for x in buf.getvalue().splitlines()]
    det = StuckDetector()
    det.warm_up((e["frames"], a) for e, a in zip(warm, wa))
    ref = []
    for i, (e, a) in enumerate(zip(check, ca)):
        det.reset()
        for t, (f, x) in enumerate(zip(e["frames"], a)):
            r = det.update(f, x)
            ref.append({"session": f"c{i:02d}", "step": t, "alarm": r["alarm"], "reasons": r["reasons"]})
    same = cli == ref
    res = {"steps": len(ref), "identical": same, "alarm_steps": sum(r["alarm"] for r in ref),
           "cli_seconds_incl_warm_up": round(secs, 1)}
    Path(report).mkdir(parents=True, exist_ok=True)
    (Path(report) / "check_cli.json").write_text(json.dumps({k: v for k, v in res.items() if k != "cli_seconds_incl_warm_up"}, indent=1))
    print(res)


if __name__ == "__main__":
    main(*sys.argv[1:5])
