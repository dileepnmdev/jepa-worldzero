# Tiny learned destination model (JEPA-style)

Per site: {'site2 hard dynamic2': {'T': 1.0612, 'setting': 'A (run 37)', 'buttons': 13}}

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard dynamic2: learned rule alone | 5% | 0% | 0% | 5% | 5% | 15% | **5%** | 8% | 55% | 0.28 | 4 |
| site2 hard dynamic2: plain destination rule alone (run 31) | 80% | 100% | 85% | 90% | 15% | 80% | **75%** | 62% | 97% | 0.19 | 2 |
| site2 hard dynamic2: three rules | 90% | 100% | 75% | 90% | 25% | 100% | **80%** | 72% | 76% | 0.64 | 2 |
| site2 hard dynamic2: three rules + plain destination | 95% | 100% | 100% | 95% | 40% | 100% | **88%** | 78% | 77% | 0.81 | 1 |
| site2 hard dynamic2: three rules + learned rule | 95% | 100% | 75% | 90% | 25% | 100% | **81%** | 72% | 74% | 0.92 | 2 |

## 95% intervals

* site2 hard dynamic2, learned rule alone minus plain destination rule alone (run 31): hard-case recall -67 to -39 points; false alarms -0.14 to 0.31 per 100 steps
* site2 hard dynamic2, three rules + learned rule minus three rules + plain destination: hard-case recall -13 to -2 points; false alarms -0.11 to 0.33 per 100 steps
