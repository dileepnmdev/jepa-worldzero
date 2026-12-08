# Held-out website: trained on site A, tested on site B

Calibration quantile 0.995 (fixed in advance). Hard cases: busy_but_stuck, silent_fail_toast, bounce_back.
World-model prediction error: site A clean test {"pred_err": 0.07673998177051544, "copy_last_err": 0.10421130806207657}; site B clean test {"pred_err": 0.5358385443687439, "copy_last_err": 0.406625360250473}.
Runtime 21 min.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Screen-hash (no training) | 60% | 100% | 60% | 60% | 50% | 90% | **70%** | 67% | 77% | 0.75 | 1 |
| Screen-hash + repetition (no training) | 60% | 100% | 60% | 60% | 50% | 90% | **70%** | 67% | 75% | 0.75 | 1 |
| Novelty, memory of site A (zero-shot) | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 100% | 2.50 | 0 |
| Novelty, memory of site A (warm-up on B) | 0% | 0% | 0% | 0% | 0% | 0% | **0%** | 0% | n/a | 0.00 | nan |
| World model, screen only (zero-shot) | 90% | 100% | 80% | 90% | 90% | 100% | **92%** | 93% | 42% | 6.33 | 0 |
| World model, screen only (warm-up on B) | 0% | 100% | 20% | 10% | 20% | 0% | **25%** | 10% | 100% | 0.08 | 4 |
| World model, + actions (zero-shot) | 90% | 100% | 80% | 90% | 90% | 100% | **92%** | 93% | 42% | 6.33 | 0 |
| World model, + actions (warm-up on B) | 10% | 100% | 20% | 0% | 20% | 0% | **25%** | 7% | 100% | 0.08 | 4 |
