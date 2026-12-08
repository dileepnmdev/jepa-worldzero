# Never-seen-before screen baseline

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Novelty only (q=0.995) | 80% | 100% | 100% | 90% | 70% | 100% | **90%** | 87% | 91% | 0.50 | 0 |
| Novelty + screen-hash + repetition (q=0.995) | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 76% | 1.25 | 0 |
| Screen-hash (h=2, N=3) | 80% | 100% | 70% | 30% | 80% | 30% | **65%** | 47% | 72% | 0.75 | 1 |
| Screen-hash + repetition | 80% | 100% | 80% | 30% | 80% | 40% | **68%** | 50% | 74% | 0.75 | 1 |

## All calibration quantiles

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Novelty (q=0.99) | 80% | 100% | 100% | 90% | 90% | 100% | **93%** | 93% | 78% | 0.92 | 0 |
| Novelty + screen-hash + repetition (q=0.99) | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 69% | 1.58 | 0 |
| Novelty (q=0.995) | 80% | 100% | 100% | 90% | 70% | 100% | **90%** | 87% | 91% | 0.50 | 0 |
| Novelty + screen-hash + repetition (q=0.995) | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 76% | 1.25 | 0 |
| Novelty (q=0.999) | 30% | 100% | 90% | 90% | 50% | 100% | **77%** | 80% | 96% | 0.00 | 0 |
| Novelty + screen-hash + repetition (q=0.999) | 100% | 100% | 90% | 100% | 90% | 100% | **97%** | 97% | 79% | 0.75 | 0 |
