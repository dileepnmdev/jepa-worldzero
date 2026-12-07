import json
import shutil

import pytest

from jepa_worldzero.config import load_config
from jepa_worldzero.pipeline import run


def test_tiny_pipeline_end_to_end(tmp_path):
    cfg = load_config(out_dir=str(tmp_path), n_train=6, n_val=3, n_test_bug=3, n_test_clean=2,
                      steps=10, log_every=5, batch_size=8)
    out = run(cfg, log=lambda *_: None)
    assert (tmp_path / "REPORT.md").exists() and (tmp_path / "checkpoint.pt").exists()
    res = json.loads((tmp_path / "results.json").read_text())
    assert "Full model (with input log)" in res["results"]
    if shutil.which("ffmpeg"):
        demo = json.loads((tmp_path / "demo_bug.json").read_text())
        assert "events" in demo and demo["n_frames"] > 0
    assert out["prediction"]["pred_err"] >= 0


def test_cli_score_fail_on_bugs(tmp_path):
    if not shutil.which("ffmpeg"):
        pytest.skip("ffmpeg not installed")
    from jepa_worldzero.cli import main

    cfg = load_config(out_dir=str(tmp_path), n_train=4, n_val=2, n_test_bug=2, n_test_clean=1,
                      steps=5, log_every=5, batch_size=8)
    run(cfg, log=lambda *_: None)
    main(["score", str(tmp_path / "demo_bug.mp4"), "--checkpoint", str(tmp_path / "checkpoint.pt"),
          "--out", str(tmp_path / "r.json")])
    assert json.loads((tmp_path / "r.json").read_text())["events"] is not None
