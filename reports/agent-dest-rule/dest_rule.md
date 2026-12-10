# 'Where should this button lead?' rule

Per-site threshold and buttons: {'B zoom r40': {'T_bits': 2.0, 'buttons': 15}, 'B zoom r25': {'T_bits': 2.0, 'buttons': 15}, 'B 512': {'T_bits': 1.0, 'buttons': 15}, 'C': {'T_bits': 1.0, 'buttons': 15}, 'E': {'T_bits': 2.949999999999932, 'buttons': 15}, 'site2 hard': {'T_bits': 3.0, 'buttons': 13}}

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B zoom r40: destination rule alone | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 92% | 0.28 | 2 |
| B zoom r40: three rules | 95% | 100% | 85% | 75% | 55% | 100% | **85%** | 77% | 89% | 0.50 | 2 |
| B zoom r40: three rules + destination rule | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 85% | 0.75 | 1 |
| B zoom r25: destination rule alone | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 96% | 0.19 | 2 |
| B zoom r25: three rules | 95% | 100% | 75% | 75% | 40% | 95% | **80%** | 70% | 88% | 0.50 | 1 |
| B zoom r25: three rules + destination rule | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 88% | 0.69 | 1 |
| B 512: destination rule alone | 100% | 100% | 100% | 100% | 100% | 90% | **98%** | 97% | 95% | 0.42 | 2 |
| B 512: three rules | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 1 |
| B 512: three rules + destination rule | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.19 | 1 |
| C: destination rule alone | 90% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 96% | 0.39 | 2 |
| C: three rules | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| C: three rules + destination rule | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 96% | 0.44 | 1 |
| E: destination rule alone | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 88% | 0.83 | 2 |
| E: three rules | 95% | 100% | 95% | 100% | 35% | 100% | **88%** | 78% | 84% | 1.08 | 1 |
| E: three rules + destination rule | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.86 | 1 |
| site2 hard: destination rule alone | 95% | 100% | 95% | 100% | 95% | 100% | **98%** | 98% | 92% | 0.36 | 2 |
| site2 hard: three rules | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 1 |
| site2 hard: three rules + destination rule | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 88% | 0.61 | 1 |

## 95% intervals: three rules + destination minus three rules

* B zoom r40: hard-case recall 11 to 33 points; false alarms 0.11 to 0.42 per 100 steps
* B zoom r25: hard-case recall 16 to 39 points; false alarms 0.08 to 0.33 per 100 steps
* B 512: hard-case recall 8 to 27 points; false alarms 0.19 to 0.61 per 100 steps
* C: hard-case recall 12 to 33 points; false alarms 0.19 to 0.64 per 100 steps
* E: hard-case recall 12 to 32 points; false alarms 0.50 to 1.06 per 100 steps
* site2 hard: hard-case recall 16 to 38 points; false alarms 0.19 to 0.56 per 100 steps
