# Step 4: world model vs simple baselines

Calibration quantile 0.995 (fixed before looking at test). Hard cases: busy_but_stuck, silent_fail_toast, bounce_back.
Prediction quality on clean test: {"pred_err": 0.042722806334495544, "copy_last_err": 0.09932386875152588}. Runtime 21 min.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.995) | 30% | 100% | 30% | 80% | 30% | 90% | **60%** | 67% | 98% | 0.00 | 2 |
| World model + actions (q=0.995) | 50% | 100% | 30% | 80% | 50% | 90% | **67%** | 73% | 96% | 0.33 | 0 |
| Baseline: screen-hash (h=2, N=3) | 80% | 100% | 70% | 30% | 80% | 30% | **65%** | 47% | 72% | 0.75 | 1 |
| Baseline: action repetition (k=3, W=4) | 30% | 40% | 30% | 10% | 30% | 30% | **28%** | 23% | 86% | 0.08 | 5 |
| Baseline: both combined | 80% | 100% | 80% | 30% | 80% | 40% | **68%** | 50% | 74% | 0.75 | 1 |

## Signals separately (q=0.995, with actions)

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.995) | 30% | 100% | 30% | 80% | 30% | 90% | **60%** | 67% | 98% | 0.00 | 2 |
| World model + actions (q=0.995) | 50% | 100% | 30% | 80% | 50% | 90% | **67%** | 73% | 96% | 0.33 | 0 |
|   surprise only (q=0.995) | 50% | 100% | 30% | 80% | 30% | 90% | **63%** | 67% | 98% | 0.08 | 2 |
|   stagnation only (q=0.995) | 0% | 0% | 0% | 0% | 0% | 0% | **0%** | 0% | n/a | 0.00 | nan |
|   unresponsive only (q=0.995) | 10% | 0% | 10% | 0% | 20% | 0% | **7%** | 7% | 80% | 0.25 | 0 |

## Operating curve (all calibration quantiles)

### q=0.99

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.99) | 50% | 100% | 50% | 80% | 40% | 90% | **68%** | 70% | 95% | 0.00 | 2 |
| World model + actions (q=0.99) | 70% | 100% | 50% | 80% | 60% | 90% | **75%** | 77% | 85% | 0.33 | 1 |
|   surprise only (q=0.99) | 70% | 100% | 50% | 80% | 40% | 90% | **72%** | 70% | 86% | 0.17 | 2 |
|   stagnation only (q=0.99) | 0% | 0% | 0% | 0% | 0% | 0% | **0%** | 0% | n/a | 0.00 | nan |
|   unresponsive only (q=0.99) | 10% | 0% | 10% | 0% | 20% | 0% | **7%** | 7% | 50% | 0.25 | 0 |

### q=0.995

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.995) | 30% | 100% | 30% | 80% | 30% | 90% | **60%** | 67% | 98% | 0.00 | 2 |
| World model + actions (q=0.995) | 50% | 100% | 30% | 80% | 50% | 90% | **67%** | 73% | 96% | 0.33 | 0 |
|   surprise only (q=0.995) | 50% | 100% | 30% | 80% | 30% | 90% | **63%** | 67% | 98% | 0.08 | 2 |
|   stagnation only (q=0.995) | 0% | 0% | 0% | 0% | 0% | 0% | **0%** | 0% | n/a | 0.00 | nan |
|   unresponsive only (q=0.995) | 10% | 0% | 10% | 0% | 20% | 0% | **7%** | 7% | 80% | 0.25 | 0 |

### q=0.999

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.999) | 20% | 100% | 30% | 70% | 30% | 90% | **57%** | 63% | 100% | 0.00 | 2 |
| World model + actions (q=0.999) | 50% | 100% | 30% | 70% | 50% | 90% | **65%** | 70% | 100% | 0.00 | 1 |
|   surprise only (q=0.999) | 50% | 100% | 30% | 70% | 30% | 90% | **62%** | 63% | 100% | 0.00 | 2 |
|   stagnation only (q=0.999) | 0% | 0% | 0% | 0% | 0% | 0% | **0%** | 0% | n/a | 0.00 | nan |
|   unresponsive only (q=0.999) | 10% | 0% | 10% | 0% | 20% | 0% | **7%** | 7% | 100% | 0.00 | 0 |

