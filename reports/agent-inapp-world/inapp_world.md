# Small world model trained and tested inside one app (run 64)

Trained on normal sessions 0-89 of runs/agent_npz_realp48:runs/agent_raw_realp48, runs/agent_npz_realp49:runs/agent_raw_realp49, runs/agent_npz_realp50:runs/agent_raw_realp50, runs/agent_npz_realpi51:runs/agent_raw_realpi51 (360 sessions). Calibration quantile 0.995.

## runs/agent_npz_realpg56:runs/agent_raw_realpg56

Prediction error, held-out normal sessions: {"pred_err": 0.028589341789484024, "copy_last_err": 0.06123533099889755}

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (warm-up) | 35% | 10% | n/a | n/a | n/a | n/a | **44%** | 80% | 0.36 | 1 |
| World model, + actions (warm-up) | 35% | 15% | n/a | n/a | n/a | n/a | **52%** | 78% | 0.72 | 1 |

## runs/agent_npz_realpg57:runs/agent_raw_realpg57

Prediction error, held-out normal sessions: {"pred_err": 0.02793305180966854, "copy_last_err": 0.061454374343156815}

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (warm-up) | 80% | 5% | n/a | n/a | n/a | n/a | **51%** | 81% | 0.36 | 1 |
| World model, + actions (warm-up) | 80% | 10% | n/a | n/a | n/a | n/a | **54%** | 76% | 0.53 | 1 |

## runs/agent_npz_realpg58:runs/agent_raw_realpg58

Prediction error, held-out normal sessions: {"pred_err": 0.02885841764509678, "copy_last_err": 0.06291867792606354}

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (warm-up) | 75% | 100% | n/a | n/a | n/a | n/a | **82%** | 71% | 1.22 | 1 |
| World model, + actions (warm-up) | 75% | 100% | n/a | n/a | n/a | n/a | **88%** | 72% | 1.25 | 1 |

Runtime 24 min.
