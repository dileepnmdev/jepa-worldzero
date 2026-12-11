# Tiny learned destination model (JEPA-style)

Per site: {'site2 hard dynamic2': {'T': 0.9624, 'train_sessions': 200, 'train_clicks': 4300, 'buttons': 13}}

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard dynamic2: learned rule alone | 20% | 5% | 0% | 35% | 0% | 20% | **13%** | 18% | 53% | 0.53 | 3 |
| site2 hard dynamic2: plain destination rule alone (run 31) | 80% | 100% | 85% | 90% | 15% | 80% | **75%** | 62% | 97% | 0.19 | 2 |
| site2 hard dynamic2: three rules | 90% | 100% | 75% | 90% | 25% | 100% | **80%** | 72% | 76% | 0.64 | 2 |
| site2 hard dynamic2: three rules + plain destination | 95% | 100% | 100% | 95% | 40% | 100% | **88%** | 78% | 77% | 0.81 | 1 |
| site2 hard dynamic2: three rules + learned rule | 90% | 100% | 75% | 90% | 25% | 100% | **80%** | 72% | 69% | 1.17 | 1 |

## 95% intervals

* site2 hard dynamic2, learned rule alone minus plain destination rule alone (run 31): hard-case recall -57 to -30 points; false alarms 0.11 to 0.58 per 100 steps
* site2 hard dynamic2, three rules + learned rule minus three rules + plain destination: hard-case recall -13 to -2 points; false alarms 0.11 to 0.61 per 100 steps
