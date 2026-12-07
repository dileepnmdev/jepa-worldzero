import numpy as np
import torch

from jepa_worldzero.encoders.tiny import TinyEncoder, TinyEncoderNet
from jepa_worldzero.eval.metrics import match, summarize
from jepa_worldzero.models.predictor import build_predictor
from jepa_worldzero.scoring.scorer import Calibration, calibrate, detect, pixel_baseline_scores, step_scores
from jepa_worldzero.data.episodes import record_episode


def test_encoder_and_predictors_shapes():
    enc = TinyEncoder(TinyEncoderNet(32))
    frames = record_episode(0, 20)["frames"]
    Z, idx = enc.encode_episode(frames)
    assert Z.shape == (20, 32) and np.array_equal(idx, np.arange(20))
    for kind, K in [("mlp", 2), ("transformer", 4)]:
        p = build_predictor(kind, 32, K, 64)
        out = p(torch.randn(5, K, 32), torch.randint(0, 7, (5, K)))
        assert out.shape == (5, 32)


def _fake_scores(N=200):
    rng = np.random.default_rng(0)
    return {"surprise": rng.uniform(0, 0.1, N).astype(np.float32),
            "velocity": rng.uniform(0.05, 0.2, N).astype(np.float32),
            "unresponsive": np.zeros(N, np.float32), "cut": np.zeros(N, np.float32),
            "valid": np.arange(N) >= 2, "frame_idx": np.arange(N), "has_actions": False}


def test_detect_finds_spike_and_stagnation_and_suppresses_cuts():
    cal = Calibration(surprise=0.2, velocity=0.01, stagnation_len=6, unresponsive=float("inf"), cut=0.5)
    s = _fake_scores()
    s["surprise"][50] = 0.9                 # teleport-like spike
    s["velocity"][100:120] = 0.0            # freeze
    s["surprise"][150] = 0.9; s["cut"][150] = 0.9  # spike at a scene cut -> suppressed
    ev = detect(s, cal, K=2)
    assert len(ev) == 2
    assert ev[0]["start_frame"] == 50 and ev[0]["suspected"].startswith("teleport")
    assert ev[1]["signals"] == ["stagnation"] and ev[1]["start_frame"] == 100
    assert len(detect(s, cal, K=2, suppress_cuts=False)) == 3


def test_calibrate_and_metrics():
    cal = calibrate([_fake_scores() for _ in range(3)], 0.999, 0.5, 2, 6)
    assert 0.09 < cal.surprise <= 0.1 and cal.stagnation_len >= 6
    events = [{"start_frame": 10, "end_frame": 12}, {"start_frame": 80, "end_frame": 90}]
    labels = [{"type": "teleport", "start": 11, "end": 13}, {"type": "freeze", "start": 200, "end": 220}]
    det, hit = match(events, labels, tol=3)
    assert det == [True, False] and hit == [True, False]
    r = summarize([(events, labels)], [[]], 900, 15, 3)
    assert r["recall"]["teleport"] == 1.0 and r["recall"]["freeze"] == 0.0 and r["precision"] == 0.5


def test_step_scores_runs_on_episode_with_actions():
    ep = record_episode(0, 40)
    enc = TinyEncoder(TinyEncoderNet(16))
    pred = build_predictor("mlp", 16, 2, 32).eval()
    Z, idx = enc.encode_episode(ep["frames"])
    s = step_scores(Z, idx, ep["actions"], pred, 2, ep["frames"])
    assert s["surprise"].shape == (40,) and s["unresponsive"].shape == (40,)
    assert pixel_baseline_scores(ep["frames"])["surprise"].shape == (40,)
