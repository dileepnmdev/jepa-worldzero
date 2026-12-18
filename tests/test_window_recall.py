import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "agentsim"))

from window_recall import bucket  # noqa: E402


def test_bucket_edges():
    assert [bucket(n) for n in (1, 2, 3, 4, 5, 40)] == ["1-2", "1-2", "3-4", "3-4", "5+", "5+"]
