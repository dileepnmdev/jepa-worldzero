# Scripted robot vs less scripted 'reader' agent (site B)

Sessions: {'reader zoom r25 fixed labels': {'clean': 90, 'trap': 120, 'stuck_steps': 1320}}.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| reader zoom r25 fixed labels: screen-hash | 65% | 80% | 55% | 55% | 0% | 70% | **54%** | 42% | 97% | 0.06 | 2 |
| reader zoom r25 fixed labels: per-button + screen-hash | 85% | 100% | 75% | 65% | 10% | 95% | **72%** | 57% | 88% | 0.50 | 2 |
| reader zoom r25 fixed labels: action repetition (k 3, W 4) | 65% | 75% | 60% | 70% | 30% | 80% | **63%** | 60% | 99% | 0.00 | 3 |

## 95% intervals (2,000 bootstrap resamples of sessions)

* reader zoom r25 fixed labels: hard-case recall screen-hash 29% to 54%, per-button + screen-hash 44% to 69%; false alarms 0.00 to 0.14 vs 0.28 to 0.75 per 100 steps
