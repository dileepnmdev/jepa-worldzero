import numpy as np

from jepa_worldzero.bugs.inject import BUG_TYPES, sample_bug_plan
from jepa_worldzero.data.episodes import load_episode, make_split, record_episode, save_episode


def test_episode_shapes_and_determinism():
    a = record_episode(seed=1, T=60)
    b = record_episode(seed=1, T=60)
    assert a["frames"].shape == (60, 64, 64, 3) and a["frames"].dtype == np.uint8
    assert a["actions"].shape == (60,)
    assert np.array_equal(a["frames"], b["frames"])
    assert a["labels"] == []


def test_every_bug_type_produces_a_label_and_changes_frames():
    T = 300
    clean = record_episode(seed=7, T=T)
    for kind in BUG_TYPES:
        plan = sample_bug_plan(np.random.default_rng(0), T, 1, [kind])
        ep = record_episode(seed=7, T=T, plan=plan)
        assert [lab["type"] for lab in ep["labels"]] == [kind]
        lab = ep["labels"][0]
        assert 0 < lab["start"] < lab["end"] <= T
        assert not np.array_equal(ep["frames"], clean["frames"]), kind


def test_freeze_repeats_frames():
    plan = [{"type": "freeze", "start": 50, "length": 20}]
    ep = record_episode(seed=3, T=120, plan=plan)
    assert all(np.array_equal(ep["frames"][i], ep["frames"][49]) for i in range(50, 70))


def test_balanced_split_and_roundtrip(tmp_path):
    eps = make_split(list(range(3)), 200, n_bugs=2)
    kinds = [lab["type"] for e in eps for lab in e["labels"]]
    assert sorted(kinds) == sorted(BUG_TYPES)
    save_episode(eps[0], tmp_path / "e.npz")
    back = load_episode(tmp_path / "e.npz")
    assert np.array_equal(back["frames"], eps[0]["frames"]) and back["labels"] == eps[0]["labels"]
