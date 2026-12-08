# Step 4: world model vs simple baselines

Calibration quantile 0.995 (fixed before looking at test). Hard cases: busy_but_stuck, silent_fail_toast, bounce_back.
Prediction quality on clean test: {"pred_err": 0.07673998177051544, "copy_last_err": 0.10421130806207657}. Runtime 18 min.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.995) | 20% | 20% | 10% | 0% | 10% | 20% | **13%** | 10% | 80% | 0.25 | 4 |
| World model + actions (q=0.995) | 20% | 20% | 10% | 0% | 10% | 40% | **17%** | 17% | 77% | 0.25 | 4 |
| Baseline: screen-hash (h=2, N=3) | 30% | 100% | 50% | 20% | 40% | 30% | **45%** | 30% | 82% | 0.75 | 1 |
| Baseline: action repetition (k=3, W=4) | 10% | 30% | 10% | 40% | 20% | 40% | **25%** | 33% | 100% | 0.17 | 5 |
| Baseline: both combined | 40% | 100% | 50% | 60% | 50% | 50% | **58%** | 53% | 85% | 0.83 | 1 |

## Signals separately (q=0.995, with actions)

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.995) | 20% | 20% | 10% | 0% | 10% | 20% | **13%** | 10% | 80% | 0.25 | 4 |
| World model + actions (q=0.995) | 20% | 20% | 10% | 0% | 10% | 40% | **17%** | 17% | 77% | 0.25 | 4 |
|   surprise only (q=0.995) | 20% | 20% | 10% | 0% | 10% | 20% | **13%** | 10% | 73% | 0.25 | 4 |
|   stagnation only (q=0.995) | 0% | 0% | 0% | 0% | 0% | 0% | **0%** | 0% | n/a | 0.00 | nan |
|   unresponsive only (q=0.995) | 0% | 0% | 10% | 0% | 0% | 20% | **5%** | 7% | 75% | 0.08 | 0 |

## Operating curve (all calibration quantiles)

### q=0.99

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.99) | 20% | 20% | 10% | 0% | 20% | 20% | **15%** | 13% | 75% | 0.25 | 4 |
| World model + actions (q=0.99) | 20% | 20% | 20% | 0% | 10% | 50% | **20%** | 20% | 67% | 0.25 | 2 |
|   surprise only (q=0.99) | 20% | 20% | 10% | 0% | 10% | 20% | **13%** | 10% | 67% | 0.25 | 4 |
|   stagnation only (q=0.99) | 0% | 0% | 0% | 0% | 0% | 0% | **0%** | 0% | n/a | 0.00 | nan |
|   unresponsive only (q=0.99) | 0% | 0% | 20% | 0% | 0% | 30% | **8%** | 10% | 62% | 0.08 | 0 |

### q=0.995

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.995) | 20% | 20% | 10% | 0% | 10% | 20% | **13%** | 10% | 80% | 0.25 | 4 |
| World model + actions (q=0.995) | 20% | 20% | 10% | 0% | 10% | 40% | **17%** | 17% | 77% | 0.25 | 4 |
|   surprise only (q=0.995) | 20% | 20% | 10% | 0% | 10% | 20% | **13%** | 10% | 73% | 0.25 | 4 |
|   stagnation only (q=0.995) | 0% | 0% | 0% | 0% | 0% | 0% | **0%** | 0% | n/a | 0.00 | nan |
|   unresponsive only (q=0.995) | 0% | 0% | 10% | 0% | 0% | 20% | **5%** | 7% | 75% | 0.08 | 0 |

### q=0.999

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| World model, screen only (q=0.999) | 10% | 20% | 0% | 0% | 10% | 10% | **8%** | 7% | 71% | 0.08 | 4 |
| World model + actions (q=0.999) | 10% | 20% | 0% | 0% | 10% | 30% | **12%** | 13% | 78% | 0.08 | 3 |
|   surprise only (q=0.999) | 10% | 20% | 0% | 0% | 10% | 10% | **8%** | 7% | 71% | 0.08 | 4 |
|   stagnation only (q=0.999) | 0% | 0% | 0% | 0% | 0% | 0% | **0%** | 0% | n/a | 0.00 | nan |
|   unresponsive only (q=0.999) | 0% | 0% | 0% | 0% | 0% | 20% | **3%** | 7% | 100% | 0.00 | 0 |

