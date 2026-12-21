# Held-out website with a frozen pretrained encoder (MobileNetV3, ImageNet) + trained predictor (run 98)

Calibration quantile 0.995 (fixed in advance). Hard cases: busy_but_stuck, silent_fail_toast, bounce_back. Same splits as reports/agent-cross-site.
Prediction error: site A clean test {"pred_err": 0.3253706991672516, "copy_last_err": 0.5962327122688293}; site B clean test {"pred_err": 0.7218098044395447, "copy_last_err": 0.48703640699386597}.
Training sessions: 270 (site A + 3 other sites: runs/agent_npz_c:runs/agent_raw_c, runs/agent_npz_d:runs/agent_raw_d, runs/agent_npz_e:runs/agent_raw_e).
Predictor steps 3000. Runtime 12 min.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pretrained world model, screen only (zero-shot) | 90% | 100% | 80% | 90% | 90% | 100% | **92%** | 93% | 42% | 6.33 | 0 |
| Pretrained world model, screen only (warm-up on B) | 10% | 0% | 20% | 0% | 20% | 0% | **8%** | 7% | 62% | 0.25 | 4 |
| Pretrained world model, + actions (zero-shot) | 90% | 100% | 80% | 90% | 90% | 100% | **92%** | 93% | 42% | 6.33 | 0 |
| Pretrained world model, + actions (warm-up on B) | 10% | 0% | 20% | 10% | 20% | 0% | **10%** | 10% | 39% | 0.33 | 3 |
