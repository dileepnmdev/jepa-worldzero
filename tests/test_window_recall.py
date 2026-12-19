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
