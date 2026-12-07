"""Event-level evaluation against ground-truth bug intervals."""
from __future__ import annotations

from collections import defaultdict

from ..bugs.inject import BUG_TYPES


def match(events: list[dict], labels: list[dict], tol: int) -> tuple[list[bool], list[bool]]:
    """A label is detected if any event overlaps it (± ``tol`` frames).

    Returns (label_detected, event_matched)."""
    def overlap(ev, lab):
        return ev["start_frame"] - tol < lab["end"] and lab["start"] < ev["end_frame"] + tol

    det = [any(overlap(ev, lab) for ev in events) for lab in labels]
    hit = [any(overlap(ev, lab) for lab in labels) for ev in events]
    return det, hit


def summarize(bug_runs: list[tuple[list[dict], list[dict]]], clean_runs: list[list[dict]],
              n_clean_frames: int, fps: float, tol: int) -> dict:
    """bug_runs: [(events, labels)] per bug episode; clean_runs: [events] per clean episode."""
    per_type = defaultdict(lambda: [0, 0])
    n_ev = n_hit = 0
    for events, labels in bug_runs:
        det, hit = match(events, labels, tol)
        for lab, d in zip(labels, det):
            per_type[lab["type"]][0] += int(d)
            per_type[lab["type"]][1] += 1
        n_ev += len(hit)
        n_hit += sum(hit)
    n_clean_fa = sum(len(e) for e in clean_runs)
    tot_det = sum(v[0] for v in per_type.values())
    tot = sum(v[1] for v in per_type.values())
    return {
        "recall": {t: (per_type[t][0] / per_type[t][1] if per_type[t][1] else float("nan")) for t in BUG_TYPES},
        "recall_all": tot_det / max(tot, 1),
        "precision": n_hit / n_ev if n_ev else float("nan"),
        "false_alarms_per_min_clean": n_clean_fa / (n_clean_frames / fps / 60),
        "n_bugs": tot, "n_events": n_ev,
    }
