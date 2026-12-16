import io
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "agentsim"))
import stuck_cli  # noqa: E402
from stuck_detector import StuckDetector  # noqa: E402


def frame(seed):
    return np.random.default_rng(seed).integers(0, 256, (64, 64, 3), dtype=np.uint8)


def write(d: Path, frames, actions):
    d.mkdir(parents=True)
    for i, f in enumerate(frames):
        Image.fromarray(f).save(d / f"{i:03d}.png")
    (d / "actions.json").write_text(json.dumps(actions))


def test_cli_matches_detector_and_flags_frozen_screen(tmp_path):
    warm = []
    for i in range(4):
        fr, ac = [frame(10 + i), frame(100)], [{"kind": "start"}, {"kind": "click", "sel": "#go"}]
        write(tmp_path / "warm" / f"s{i}", fr, ac)
        warm.append((fr, ac))
    test_fr = [frame(0)] + [frame(1)] * 5
    test_ac = [{"kind": "start"}] + [{"kind": "click", "sel": f"#b{i}"} for i in range(5)]
    write(tmp_path / "test", test_fr, test_ac)
    buf = io.StringIO()
    stuck_cli.run(tmp_path / "warm", [tmp_path / "test"], out=buf)
    lines = [json.loads(x) for x in buf.getvalue().splitlines()]
    det = StuckDetector()
    det.warm_up(warm)
    det.reset()
    ref = [det.update(f, a) for f, a in zip(test_fr, test_ac)]
    assert [x["alarm"] for x in lines] == [r["alarm"] for r in ref]
    assert lines[-1]["alarm"] and "screen unchanged" in lines[-1]["reasons"]


def test_cli_rejects_mismatched_counts(tmp_path):
    write(tmp_path / "warm" / "s0", [frame(1), frame(2)], [{"kind": "start"}, {"kind": "wait"}])
    write(tmp_path / "bad", [frame(1), frame(2)], [{"kind": "start"}])
    try:
        stuck_cli.run(tmp_path / "warm", [tmp_path / "bad"], out=io.StringIO())
    except SystemExit as e:
        assert "must match" in str(e)
    else:
        raise AssertionError("expected SystemExit")
