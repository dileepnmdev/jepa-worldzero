"""Shared pieces for the agent stuck-detector experiments: data split, loading, events, metrics.

Fixed split of the step-2 dataset (episode index = recorder index):
  clean 0-89    train      (world model training, step 4)
  clean 90-119  calibrate  (thresholds; never used for scoring)
  clean 120-149 clean test (false-alarm rate)
  trap  150-209 trap test  (recall per trap type, precision)
Steps are agent actions (one screenshot each), so rates are per 100 steps.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import numpy as np

from jepa_worldzero.eval.metrics import match

TRAPS = ["dead_button", "blocking_modal", "infinite_spinner", "silent_fail_toast", "bounce_back", "busy_but_stuck"]
HARD = ["busy_but_stuck", "silent_fail_toast", "bounce_back"]
SPLITS = {"train": range(0, 90), "calibrate": range(90, 120), "clean_test": range(120, 150),
          "trap_test": range(150, 210)}


def load_split(npz_dir: str, raw_dir: str, split: str) -> list[dict]:
    return load_range(npz_dir, raw_dir, SPLITS[split])


def load_range(npz_dir: str, raw_dir: str, idxs) -> list[dict]:
    eps = []
    for i in idxs:
        d = np.load(Path(npz_dir) / f"ep_{i:04d}.npz")
        meta = json.loads(str(d["meta"]))
        raw = json.loads((Path(raw_dir) / f"ep_{i:04d}" / "meta.json").read_text())
        eps.append({"idx": i, "frames": d["frames"], "actions": d["actions"], "labels": meta["labels"],
                    "trap": meta["trap"], "nav_frames": meta["nav_frames"], "log": raw["log"]})
    return eps


def runs_to_events(mask: np.ndarray, min_len: int = 1, merge_gap: int = 1) -> list[dict]:
    """Boolean per-step mask -> events with half-open frame ranges."""
    events = []
    d = np.diff(np.concatenate([[0], mask.astype(np.int8), [0]]))
    for b, e in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)):
        if e - b < min_len:
            continue
        if events and b - events[-1]["end_frame"] <= merge_gap:
            events[-1]["end_frame"] = int(e)
        else:
            events.append({"start_frame": int(b), "end_frame": int(e)})
    return events


def evaluate(events_trap: list[list[dict]], trap_eps: list[dict], events_clean: list[list[dict]],
             clean_eps: list[dict], tol: int = 1) -> dict:
    per = defaultdict(lambda: [0, 0])
    delays, n_ev, n_hit = [], 0, 0
    for evs, ep in zip(events_trap, trap_eps):
        det, hit = match(evs, ep["labels"], tol)
        for lab, ok in zip(ep["labels"], det):
            per[lab["type"]][0] += int(ok)
            per[lab["type"]][1] += 1
            if ok:
                first = min(e["start_frame"] for e in evs
                            if e["start_frame"] - tol < lab["end"] and lab["start"] < e["end_frame"] + tol)
                delays.append(max(0, first - lab["start"]))
        n_ev += len(hit)
        n_hit += sum(hit)
    clean_steps = sum(len(e["actions"]) for e in clean_eps)
    fa = sum(len(e) for e in events_clean)
    rec = {t: per[t][0] / per[t][1] if per[t][1] else float("nan") for t in TRAPS}
    return {
        "recall": rec,
        "recall_all": sum(v[0] for v in per.values()) / max(1, sum(v[1] for v in per.values())),
        "recall_hard": float(np.mean([rec[t] for t in HARD])),
        "precision": n_hit / n_ev if n_ev else float("nan"),
        "false_alarms_per_100_steps": 100 * fa / clean_steps,
        "median_delay_steps": float(np.median(delays)) if delays else float("nan"),
    }


def table(results: dict[str, dict]) -> str:
    pct = lambda x: "n/a" if x != x else f"{100 * x:.0f}%"  # noqa: E731
    head = "| Detector | " + " | ".join(TRAPS) + " | All | Hard 3 | Precision | False alarms /100 steps | Median delay |"
    rows = [head, "|" + "---|" * (len(TRAPS) + 6)]
    for name, r in results.items():
        rows.append(f"| {name} | " + " | ".join(pct(r["recall"][t]) for t in TRAPS) +
                    f" | **{pct(r['recall_all'])}** | {pct(r['recall_hard'])} | {pct(r['precision'])} | "
                    f"{r['false_alarms_per_100_steps']:.2f} | {r['median_delay_steps']:.0f} |")
    return "\n".join(rows)
