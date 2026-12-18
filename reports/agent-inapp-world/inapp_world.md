# Small world model trained and tested inside one app (run 64)

Trained on normal sessions 0-89 of runs/agent_npz_realp48:runs/agent_raw_realp48, runs/agent_npz_realp49:runs/agent_raw_realp49, runs/agent_npz_realp50:runs/agent_raw_realp50, runs/agent_npz_realpi51:runs/agent_raw_realpi51 (360 sessions). Calibration quantile 0.995.

## runs/agent_npz_realpg56:runs/agent_raw_realpg56

Prediction error, held-out normal sessions: {"pred_err": 0.028589341789484024, "copy_last_err": 0.06123533099889755}

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (warm-up) | 35% | 10% | 5% | 20% | 100% | 95% | **44%** | 80% | 0.36 | 1 |
| World model, + actions (warm-up) | 35% | 15% | 30% | 35% | 100% | 100% | **52%** | 78% | 0.72 | 1 |

## runs/agent_npz_realpg57:runs/agent_raw_realpg57

Prediction error, held-out normal sessions: {"pred_err": 0.02793305180966854, "copy_last_err": 0.061454374343156815}

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (warm-up) | 80% | 5% | 10% | 20% | 100% | 90% | **51%** | 81% | 0.36 | 1 |
| World model, + actions (warm-up) | 80% | 10% | 15% | 20% | 100% | 100% | **54%** | 76% | 0.53 | 1 |

## runs/agent_npz_realpg58:runs/agent_raw_realpg58

Prediction error, held-out normal sessions: {"pred_err": 0.02885841764509678, "copy_last_err": 0.06291867792606354}

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (warm-up) | 75% | 100% | 15% | 100% | 100% | 100% | **82%** | 71% | 1.22 | 1 |
| World model, + actions (warm-up) | 75% | 100% | 50% | 100% | 100% | 100% | **88%** | 72% | 1.25 | 1 |

Runtime 25 min.
