# Held-out website: trained on site A, tested on site B

Calibration quantile 0.995 (fixed in advance). Hard cases: busy_but_stuck, silent_fail_toast, bounce_back.
World-model prediction error: site A clean test {"pred_err": 0.0017647341592237353, "copy_last_err": 0.002381319645792246}; site B clean test {"pred_err": 0.39013129472732544, "copy_last_err": 0.3125278949737549}.
Training sessions: 270 (site A + 3 other sites: runs/agent_npz_c:runs/agent_raw_c, runs/agent_npz_d:runs/agent_raw_d, runs/agent_npz_e:runs/agent_raw_e).
Runtime 23 min.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Screen-hash (no training) | 60% | 100% | 60% | 60% | 50% | 90% | **70%** | 67% | 77% | 0.75 | 1 |
| Screen-hash + repetition (no training) | 60% | 100% | 60% | 60% | 50% | 90% | **70%** | 67% | 75% | 0.75 | 1 |
| Novelty, memory of training sites (zero-shot) | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 100% | 2.50 | 0 |
| Novelty, memory of training sites (warm-up on B) | 0% | 0% | 0% | 0% | 0% | 0% | **0%** | 0% | n/a | 0.00 | nan |
| World model, screen only (zero-shot) | 90% | 100% | 80% | 90% | 90% | 100% | **92%** | 93% | 42% | 6.33 | 0 |
| World model, screen only (warm-up on B) | 10% | 70% | 20% | 20% | 20% | 0% | **23%** | 13% | 74% | 0.25 | 4 |
| World model, + actions (zero-shot) | 90% | 100% | 80% | 90% | 90% | 100% | **92%** | 93% | 42% | 6.33 | 0 |
| World model, + actions (warm-up on B) | 30% | 70% | 30% | 30% | 30% | 10% | **33%** | 23% | 72% | 0.25 | 4 |
