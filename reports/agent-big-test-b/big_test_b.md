# Bigger test on unseen site B (with 95% bootstrap intervals)

Trap sessions per type: {'blocking_modal': 30, 'bounce_back': 30, 'busy_but_stuck': 30, 'dead_button': 30, 'infinite_spinner': 30, 'silent_fail_toast': 30}; clean sessions: 90 (3600 steps). Per-button warm-up: 30 normal sessions from the earlier site-B recording. Settings: {'ratio': 0.5, 'k': 2, 'w': 5}.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Screen-hash (h=2, N=3) | 83% | 100% | 63% | 67% | 60% | 93% | **78%** | 73% | 81% | 0.86 | 1 |
| Per-button click effect (all) | 60% | 90% | 60% | 63% | 30% | 80% | **64%** | 58% | 83% | 0.97 | 3 |
| Per-button (all) + screen-hash | 90% | 100% | 90% | 90% | 70% | 97% | **89%** | 86% | 76% | 1.61 | 1 |

## 95% intervals (2,000 bootstrap resamples of sessions)

* Hard-case recall, screen-hash: 64% to 82%
* Hard-case recall, per-button + screen-hash: 78% to 93%
* Difference (per-button + screen-hash minus screen-hash): 6% to 19% points
* False alarms per 100 steps, screen-hash: 0.58 to 1.14
* False alarms per 100 steps, per-button + screen-hash: 1.25 to 2.00
* Difference in false alarms: 0.50 to 1.06 per 100 steps
