# 'Where should this button lead?' rule

Per-site threshold and buttons: {'site2 hard': {'T_bits': 3.0, 'buttons': 13}, 'site2 hard dynamic': {'T_bits': 20.0, 'buttons': 13}}

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard: destination rule alone | 95% | 100% | 95% | 100% | 95% | 100% | **98%** | 98% | 92% | 0.36 | 2 |
| site2 hard: three rules | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 1 |
| site2 hard: three rules + destination rule | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 88% | 0.61 | 1 |
| site2 hard dynamic: destination rule alone | 55% | 100% | 75% | 90% | 75% | 100% | **82%** | 88% | 96% | 0.03 | 2 |
| site2 hard dynamic: three rules | 90% | 100% | 90% | 85% | 15% | 100% | **80%** | 67% | 92% | 0.19 | 1 |
| site2 hard dynamic: three rules + destination rule | 90% | 100% | 100% | 95% | 75% | 100% | **93%** | 90% | 91% | 0.22 | 1 |

## 95% intervals: three rules + destination minus three rules

* site2 hard: hard-case recall 16 to 38 points; false alarms 0.19 to 0.56 per 100 steps
* site2 hard dynamic: hard-case recall 14 to 34 points; false alarms 0.00 to 0.08 per 100 steps
