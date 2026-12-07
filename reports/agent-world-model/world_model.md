# Step 4: world model vs simple baselines

Calibration quantile 0.995 (fixed before looking at test). Hard cases: busy_but_stuck, silent_fail_toast, bounce_back.
Prediction quality on clean test: {"pred_err": 0.03792223334312439, "copy_last_err": 0.1021844744682312}. Runtime 20 min.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.995) | 30% | 100% | 50% | 100% | 20% | 100% | **67%** | 73% | 94% | 0.08 | 3 |
| World model + actions (q=0.995) | 50% | 100% | 60% | 100% | 80% | 100% | **82%** | 93% | 93% | 0.08 | 3 |
| Baseline: screen-hash (h=2, N=3) | 100% | 100% | 90% | 50% | 90% | 20% | **75%** | 53% | 77% | 0.58 | 1 |
| Baseline: action repetition (k=3, W=4) | 70% | 80% | 80% | 70% | 70% | 70% | **73%** | 70% | 98% | 0.00 | 3 |
| Baseline: both combined | 100% | 100% | 90% | 90% | 100% | 90% | **95%** | 93% | 81% | 0.58 | 1 |

## Signals separately (q=0.995, with actions)

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.995) | 30% | 100% | 50% | 100% | 20% | 100% | **67%** | 73% | 94% | 0.08 | 3 |
| World model + actions (q=0.995) | 50% | 100% | 60% | 100% | 80% | 100% | **82%** | 93% | 93% | 0.08 | 3 |
|   surprise only (q=0.995) | 40% | 100% | 60% | 100% | 50% | 100% | **75%** | 83% | 92% | 0.08 | 3 |
|   stagnation only (q=0.995) | 0% | 0% | 0% | 0% | 10% | 0% | **2%** | 3% | 100% | 0.00 | 8 |
|   unresponsive only (q=0.995) | 10% | 0% | 20% | 30% | 30% | 0% | **15%** | 20% | 100% | 0.00 | 0 |

## Operating curve (all calibration quantiles)

### q=0.99

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.99) | 60% | 100% | 60% | 100% | 40% | 100% | **77%** | 80% | 86% | 0.33 | 3 |
| World model + actions (q=0.99) | 80% | 100% | 80% | 100% | 80% | 100% | **90%** | 93% | 87% | 0.42 | 1 |
|   surprise only (q=0.99) | 70% | 100% | 70% | 100% | 60% | 100% | **83%** | 87% | 87% | 0.33 | 3 |
|   stagnation only (q=0.99) | 0% | 0% | 0% | 0% | 10% | 0% | **2%** | 3% | 100% | 0.00 | 8 |
|   unresponsive only (q=0.99) | 30% | 0% | 30% | 30% | 50% | 0% | **23%** | 27% | 93% | 0.08 | 0 |

### q=0.995

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.995) | 30% | 100% | 50% | 100% | 20% | 100% | **67%** | 73% | 94% | 0.08 | 3 |
| World model + actions (q=0.995) | 50% | 100% | 60% | 100% | 80% | 100% | **82%** | 93% | 93% | 0.08 | 3 |
|   surprise only (q=0.995) | 40% | 100% | 60% | 100% | 50% | 100% | **75%** | 83% | 92% | 0.08 | 3 |
|   stagnation only (q=0.995) | 0% | 0% | 0% | 0% | 10% | 0% | **2%** | 3% | 100% | 0.00 | 8 |
|   unresponsive only (q=0.995) | 10% | 0% | 20% | 30% | 30% | 0% | **15%** | 20% | 100% | 0.00 | 0 |

### q=0.999

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.999) | 30% | 100% | 40% | 100% | 20% | 100% | **65%** | 73% | 100% | 0.00 | 3 |
| World model + actions (q=0.999) | 50% | 100% | 50% | 100% | 80% | 100% | **80%** | 93% | 100% | 0.00 | 3 |
|   surprise only (q=0.999) | 40% | 100% | 50% | 100% | 50% | 100% | **73%** | 83% | 100% | 0.00 | 3 |
|   stagnation only (q=0.999) | 0% | 0% | 0% | 0% | 10% | 0% | **2%** | 3% | 100% | 0.00 | 8 |
|   unresponsive only (q=0.999) | 10% | 0% | 20% | 30% | 30% | 0% | **15%** | 20% | 100% | 0.00 | 0 |

