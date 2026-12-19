import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "agentsim"))

from window_recall import bucket  # noqa: E402


def test_bucket_edges():
    assert [bucket(n) for n in (1, 2, 3, 4, 5, 40)] == ["1-2", "1-2", "3-4", "3-4", "5+", "5+"]


def test_grey_hist_sums_to_one_and_separates_dark_from_light():
    import numpy as np
    from stuck_detector import grey_hist
    light, dark = np.full((64, 64, 3), 240, np.uint8), np.full((64, 64, 3), 20, np.uint8)
    assert abs(grey_hist(light).sum() - 1) < 1e-9
    assert np.abs(grey_hist(light) - grey_hist(dark)).sum() == 2.0


def test_look_session_turns_rule4_off_only_for_a_different_look():
    import numpy as np
    from stuck_detector import StuckDetector
    rng = np.random.default_rng(0)
    light = lambda: rng.integers(200, 256, (64, 64, 3)).astype(np.uint8)  # noqa: E731
    dark = lambda: rng.integers(0, 50, (64, 64, 3)).astype(np.uint8)  # noqa: E731
    acts = [{"kind": "click", "sel": "a"}] * 6
    det = StuckDetector()
    det.warm_up([([light() for _ in range(6)], acts) for _ in range(4)])
    for make, off in ((light, False), (dark, True)):
        det.reset()
        for a in acts[:4]:
            det.update(make(), a)
        assert det.look_off is off


def test_look_layout_notices_a_moved_layout_with_the_same_brightness():
    import numpy as np
    from stuck_detector import StuckDetector
    rng = np.random.default_rng(1)

    def page(shift):   # dark bars on a light page; shift moves them, brightness make-up stays the same
        img = np.full((64, 64, 3), 230, np.uint8)
        for y in range(4, 64, 16):
            img[(y + shift) % 64:(y + shift) % 64 + 4] = 40
        return np.clip(img.astype(int) + rng.integers(-3, 4, img.shape), 0, 255).astype(np.uint8)
    acts = [{"kind": "click", "sel": "a"}] * 6
    det = StuckDetector()
    det.warm_up([([page(0) for _ in range(6)], acts) for _ in range(4)])
    for shift, off in ((0, False), (8, True)):
        det.reset()
        for a in acts[:4]:
            det.update(page(shift), a)
        assert det.look_off is off
