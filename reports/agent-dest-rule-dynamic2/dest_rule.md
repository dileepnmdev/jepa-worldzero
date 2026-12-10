# 'Where should this button lead?' rule

Per-site threshold and buttons: {'site2 hard dynamic': {'T_bits': 20.0, 'buttons': 13}, 'site2 hard dynamic2': {'T_bits': 42.0, 'buttons': 13}}

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard dynamic: destination rule alone | 55% | 100% | 75% | 90% | 75% | 100% | **82%** | 88% | 96% | 0.03 | 2 |
| site2 hard dynamic: three rules | 90% | 100% | 90% | 85% | 15% | 100% | **80%** | 67% | 92% | 0.19 | 1 |
| site2 hard dynamic: three rules + destination rule | 90% | 100% | 100% | 95% | 75% | 100% | **93%** | 90% | 91% | 0.22 | 1 |
| site2 hard dynamic2: destination rule alone | 80% | 100% | 85% | 90% | 15% | 80% | **75%** | 62% | 97% | 0.19 | 2 |
| site2 hard dynamic2: three rules | 90% | 100% | 75% | 90% | 25% | 100% | **80%** | 72% | 76% | 0.64 | 2 |
| site2 hard dynamic2: three rules + destination rule | 95% | 100% | 100% | 95% | 40% | 100% | **88%** | 78% | 77% | 0.81 | 1 |

## 95% intervals: three rules + destination minus three rules

* site2 hard dynamic: hard-case recall 14 to 34 points; false alarms 0.00 to 0.08 per 100 steps
* site2 hard dynamic2: hard-case recall 2 to 13 points; false alarms 0.06 to 0.31 per 100 steps
