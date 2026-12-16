# Confirmation of V2 (same button) on unused recordings

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B r: three rules + V0 plain | 95% | 100% | 100% | 100% | 100% | 100% | **99%** | 100% | 83% | 0.56 | 1 |
| B r: three rules + V2 same button | 95% | 100% | 100% | 100% | 86% | 100% | **97%** | 95% | 87% | 0.56 | 1 |
| B zoom: three rules + V0 plain | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.39 | 1 |
| B zoom: three rules + V2 same button | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 83% | 1.11 | 1 |
| B zoom r10: three rules + V0 plain | 100% | 100% | 95% | 100% | 88% | 100% | **97%** | 96% | 80% | 1.42 | 1 |
| B zoom r10: three rules + V2 same button | 95% | 100% | 95% | 100% | 88% | 100% | **97%** | 96% | 83% | 1.00 | 2 |
| B zoom r25 (seed 2): three rules + V0 plain | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 82% | 1.08 | 1 |
| B zoom r25 (seed 2): three rules + V2 same button | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 89% | 0.50 | 1 |
| site2: three rules + V0 plain | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 82% | 0.86 | 1 |
| site2: three rules + V2 same button | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 96% | 0.03 | 1 |
| B varied: three rules + V0 plain | 95% | 100% | 100% | 95% | 90% | 100% | **97%** | 95% | 68% | 2.94 | 1 |
| B varied: three rules + V2 same button | 95% | 100% | 100% | 95% | 90% | 100% | **97%** | 95% | 71% | 2.83 | 1 |
| B varied zoom: three rules + V0 plain | 85% | 100% | 90% | 75% | 85% | 95% | **88%** | 85% | 73% | 1.36 | 2 |
| B varied zoom: three rules + V2 same button | 70% | 100% | 90% | 75% | 80% | 95% | **85%** | 83% | 75% | 1.28 | 2 |

## 95% intervals, V2 minus V0 (both with three rules)

* B r: hard-case recall -9 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* B zoom: hard-case recall 0 to 0 points; false alarms -0.44 to -0.11 per 100 steps
* B zoom r10: hard-case recall 0 to 0 points; false alarms -0.61 to -0.22 per 100 steps
* B zoom r25 (seed 2): hard-case recall 0 to 0 points; false alarms -0.86 to -0.33 per 100 steps
* site2: hard-case recall 0 to 0 points; false alarms -1.11 to -0.58 per 100 steps
* B varied: hard-case recall 0 to 0 points; false alarms -0.22 to -0.03 per 100 steps
* B varied zoom: hard-case recall -6 to 0 points; false alarms -0.19 to 0.00 per 100 steps

Pooled: {'V0': {'hard_recall': 0.9649122807017544, 'fa_per_100': 1.373015873015873}, 'V2': {'hard_recall': 0.9573934837092731, 'fa_per_100': 1.0436507936507937}}
Decision (written before running): adopt V2 = True
