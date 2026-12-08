# Never-seen-before screen baseline

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Novelty only (q=0.995) | 90% | 100% | 100% | 100% | 80% | 90% | **93%** | 90% | 86% | 0.75 | 1 |
| Novelty + screen-hash + repetition (q=0.995) | 100% | 100% | 100% | 100% | 90% | 90% | **97%** | 93% | 81% | 1.42 | 0 |
| Screen-hash (h=2, N=3) | 30% | 100% | 50% | 20% | 40% | 30% | **45%** | 30% | 82% | 0.75 | 1 |
| Screen-hash + repetition | 40% | 100% | 50% | 60% | 50% | 50% | **58%** | 53% | 85% | 0.83 | 1 |

## All calibration quantiles

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Novelty (q=0.99) | 90% | 100% | 100% | 100% | 90% | 100% | **97%** | 97% | 84% | 1.08 | 1 |
| Novelty + screen-hash + repetition (q=0.99) | 100% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 79% | 1.67 | 0 |
| Novelty (q=0.995) | 90% | 100% | 100% | 100% | 80% | 90% | **93%** | 90% | 86% | 0.75 | 1 |
| Novelty + screen-hash + repetition (q=0.995) | 100% | 100% | 100% | 100% | 90% | 90% | **97%** | 93% | 81% | 1.42 | 0 |
| Novelty (q=0.999) | 10% | 100% | 20% | 20% | 50% | 50% | **42%** | 40% | 97% | 0.00 | 2 |
| Novelty + screen-hash + repetition (q=0.999) | 40% | 100% | 50% | 70% | 70% | 50% | **63%** | 63% | 85% | 0.83 | 1 |
