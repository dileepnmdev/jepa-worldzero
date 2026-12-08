# Held-out trap types on unseen site B (nothing re-tuned)

Trap sessions: {'wrong_page': 30, 'form_clears': 30, 'progress_forever': 30}; normal sessions for false alarms: 90. In this table 'Hard 3' = the three new traps.

| Detector | wrong_page | form_clears | progress_forever | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|
| Screen-hash (h=2, N=3) | 73% | 70% | 50% | **64%** | 64% | 75% | 0.86 | 2 |
| Per-button click effect (all) | 33% | 47% | 50% | **43%** | 43% | 73% | 0.97 | 3 |
| Per-button (all) + screen-hash | 80% | 80% | 73% | **78%** | 78% | 69% | 1.61 | 2 |

## 95% intervals (2,000 bootstrap resamples of sessions)

* Recall on new traps, screen-hash: 54% to 74%
* Recall on new traps, per-button + screen-hash: 69% to 86%
* Difference: 7% to 20% points
* False alarms per 100 steps: screen-hash 0.58 to 1.14, per-button + screen-hash 1.25 to 2.00
