# Held-out website with a frozen pretrained encoder (MobileNetV3, ImageNet) + trained predictor (run 98)

Calibration quantile 0.995 (fixed in advance). Hard cases: busy_but_stuck, silent_fail_toast, bounce_back. Same splits as reports/agent-cross-site.
Prediction error: site A clean test {"pred_err": 0.47530731558799744, "copy_last_err": 0.9212692379951477}; site B clean test {"pred_err": 1.040001630783081, "copy_last_err": 0.6191859841346741}.
Training sessions: 90 (site A + 0 other sites: none).
Per-site feature standardisation: True. Predictor steps 3000. Runtime 8 min.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pretrained world model, screen only (zero-shot) | 90% | 100% | 80% | 80% | 90% | 100% | **90%** | 90% | 40% | 7.33 | 0 |
| Pretrained world model, screen only (warm-up on B) | 0% | 10% | 20% | 10% | 0% | 0% | **7%** | 3% | 67% | 0.08 | 4 |
| Pretrained world model, + actions (zero-shot) | 90% | 100% | 80% | 80% | 90% | 100% | **90%** | 90% | 35% | 7.83 | 1 |
| Pretrained world model, + actions (warm-up on B) | 0% | 10% | 20% | 10% | 0% | 0% | **7%** | 3% | 45% | 0.25 | 2 |
