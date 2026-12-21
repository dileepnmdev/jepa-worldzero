# Held-out website with a frozen pretrained encoder (MobileNetV3, ImageNet) + trained predictor (run 98)

Calibration quantile 0.995 (fixed in advance). Hard cases: busy_but_stuck, silent_fail_toast, bounce_back. Same splits as reports/agent-cross-site.
Prediction error: site A clean test {"pred_err": 0.3541548550128937, "copy_last_err": 0.6343874335289001}; site B clean test {"pred_err": 0.7067238092422485, "copy_last_err": 0.46473613381385803}.
Predictor steps 3000. Runtime 9 min.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pretrained world model, screen only (zero-shot) | 90% | 90% | 80% | 80% | 80% | 100% | **87%** | 87% | 43% | 7.08 | 0 |
| Pretrained world model, screen only (warm-up on B) | 0% | 0% | 20% | 10% | 0% | 0% | **5%** | 3% | 38% | 0.08 | 4 |
| Pretrained world model, + actions (zero-shot) | 90% | 90% | 80% | 80% | 80% | 100% | **87%** | 87% | 42% | 7.08 | 0 |
| Pretrained world model, + actions (warm-up on B) | 0% | 0% | 20% | 30% | 0% | 0% | **8%** | 10% | 29% | 0.50 | 1 |
