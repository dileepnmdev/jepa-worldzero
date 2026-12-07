"""Command line: ``jwz run | simulate | score``."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="jwz", description="JEPA world model for automated game QA")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="simulate, train, calibrate, evaluate and write a report")
    r.add_argument("--config", default="configs/tiny.yaml")
    r.add_argument("--steps", type=int)
    r.add_argument("--out-dir")
    r.add_argument("--device")

    s = sub.add_parser("simulate", help="record episodes (optionally with bugs) to .npz and .mp4")
    s.add_argument("--out", default="runs/sim")
    s.add_argument("-n", type=int, default=4)
    s.add_argument("--bugs", type=int, default=2, help="bugs per episode (0 = clean)")
    s.add_argument("--length", type=int, default=300)
    s.add_argument("--seed", type=int, default=0)
    s.add_argument("--mp4", action="store_true", help="also write 4x upscaled mp4 files")

    sc = sub.add_parser("score", help="score a gameplay video and print a JSON bug timeline")
    sc.add_argument("video")
    sc.add_argument("--checkpoint", required=True)
    sc.add_argument("--device", default="cpu")
    sc.add_argument("--out", help="write JSON here instead of stdout")
    sc.add_argument("--fail-on-bugs", action="store_true", help="exit code 1 if any event is found (for CI)")

    a = p.parse_args(argv)
    if a.cmd == "run":
        from .config import load_config
        from .pipeline import run

        run(load_config(a.config, steps=a.steps, out_dir=a.out_dir, device=a.device),
            log=lambda msg: print(msg, flush=True))
    elif a.cmd == "simulate":
        from .data.episodes import make_split, save_episode

        out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
        eps = make_split([a.seed + i for i in range(a.n)], a.length, n_bugs=a.bugs)
        for i, ep in enumerate(eps):
            save_episode(ep, out / f"episode_{i:04d}.npz")
            if a.mp4:
                from .data.video import write_video

                write_video(ep["frames"], str(out / f"episode_{i:04d}.mp4"), upscale=4)
            print(f"episode_{i:04d}: {len(ep['frames'])} frames, bugs={ep['labels']}")
    elif a.cmd == "score":
        from .pipeline import score_video

        res = score_video(a.video, a.checkpoint, a.device)
        txt = json.dumps(res, indent=2)
        if a.out:
            Path(a.out).write_text(txt)
        else:
            print(txt)
        if a.fail_on_bugs and res["events"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
