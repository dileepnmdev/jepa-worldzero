# Shift-tolerant destination rule

Per site: {'site2 hard dynamic': {'T': 0.0255, 'buttons': 13, 'plain_T_bits': 20.0}, 'site2 hard dynamic2': {'T': 0.0826, 'buttons': 13, 'plain_T_bits': 42.0}, 'B zoom r40': {'T': 0.0025, 'buttons': 15, 'plain_T_bits': 2.0}, 'B zoom r25': {'T': 0.0026, 'buttons': 15, 'plain_T_bits': 2.0}, 'B 512': {'T': 0.0038, 'buttons': 15, 'plain_T_bits': 1.0}, 'C': {'T': 0.0027, 'buttons': 15, 'plain_T_bits': 1.0}, 'E': {'T': 0.0022, 'buttons': 15, 'plain_T_bits': 2.949999999999932}, 'site2 hard': {'T': 0.0052, 'buttons': 13, 'plain_T_bits': 3.0}}

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard dynamic: shift-tolerant rule alone | 60% | 100% | 60% | 90% | 80% | 100% | **82%** | 90% | 91% | 0.19 | 2 |
| site2 hard dynamic: plain destination rule alone (run 31) | 55% | 100% | 75% | 90% | 75% | 100% | **82%** | 88% | 96% | 0.03 | 2 |
| site2 hard dynamic: three rules | 90% | 100% | 90% | 85% | 15% | 100% | **80%** | 67% | 92% | 0.19 | 1 |
| site2 hard dynamic: three rules + plain destination | 90% | 100% | 100% | 95% | 75% | 100% | **93%** | 90% | 91% | 0.22 | 1 |
| site2 hard dynamic: three rules + shift-tolerant rule | 95% | 100% | 100% | 90% | 80% | 100% | **94%** | 90% | 88% | 0.36 | 1 |
| site2 hard dynamic2: shift-tolerant rule alone | 65% | 100% | 50% | 75% | 15% | 75% | **63%** | 55% | 95% | 0.17 | 2 |
| site2 hard dynamic2: plain destination rule alone (run 31) | 80% | 100% | 85% | 90% | 15% | 80% | **75%** | 62% | 97% | 0.19 | 2 |
| site2 hard dynamic2: three rules | 90% | 100% | 75% | 90% | 25% | 100% | **80%** | 72% | 76% | 0.64 | 2 |
| site2 hard dynamic2: three rules + plain destination | 95% | 100% | 100% | 95% | 40% | 100% | **88%** | 78% | 77% | 0.81 | 1 |
| site2 hard dynamic2: three rules + shift-tolerant rule | 95% | 100% | 90% | 90% | 35% | 100% | **85%** | 75% | 76% | 0.81 | 1 |
| B zoom r40: shift-tolerant rule alone | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 86% | 0.92 | 2 |
| B zoom r40: plain destination rule alone (run 31) | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 92% | 0.28 | 2 |
| B zoom r40: three rules | 95% | 100% | 85% | 75% | 55% | 100% | **85%** | 77% | 89% | 0.50 | 2 |
| B zoom r40: three rules + plain destination | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 85% | 0.75 | 1 |
| B zoom r40: three rules + shift-tolerant rule | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 80% | 1.36 | 1 |
| B zoom r25: shift-tolerant rule alone | 100% | 100% | 95% | 95% | 100% | 100% | **98%** | 98% | 92% | 0.50 | 2 |
| B zoom r25: plain destination rule alone (run 31) | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 96% | 0.19 | 2 |
| B zoom r25: three rules | 95% | 100% | 75% | 75% | 40% | 95% | **80%** | 70% | 88% | 0.50 | 1 |
| B zoom r25: three rules + plain destination | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 88% | 0.69 | 1 |
| B zoom r25: three rules + shift-tolerant rule | 100% | 100% | 95% | 95% | 100% | 100% | **98%** | 98% | 84% | 1.00 | 1 |
| B 512: shift-tolerant rule alone | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 86% | 0.53 | 1 |
| B 512: plain destination rule alone (run 31) | 100% | 100% | 100% | 100% | 100% | 90% | **98%** | 97% | 95% | 0.42 | 2 |
| B 512: three rules | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 1 |
| B 512: three rules + plain destination | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.19 | 1 |
| B 512: three rules + shift-tolerant rule | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 71% | 1.31 | 0 |
| C: shift-tolerant rule alone | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 85% | 0.94 | 2 |
| C: plain destination rule alone (run 31) | 90% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 96% | 0.39 | 2 |
| C: three rules | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| C: three rules + plain destination | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 96% | 0.44 | 1 |
| C: three rules + shift-tolerant rule | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 85% | 1.00 | 1 |
| E: shift-tolerant rule alone | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 87% | 1.11 | 2 |
| E: plain destination rule alone (run 31) | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 88% | 0.83 | 2 |
| E: three rules | 95% | 100% | 95% | 100% | 35% | 100% | **88%** | 78% | 84% | 1.08 | 1 |
| E: three rules + plain destination | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.86 | 1 |
| E: three rules + shift-tolerant rule | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 2.08 | 1 |
| site2 hard: shift-tolerant rule alone | 95% | 100% | 75% | 100% | 95% | 100% | **94%** | 98% | 91% | 0.42 | 2 |
| site2 hard: plain destination rule alone (run 31) | 95% | 100% | 95% | 100% | 95% | 100% | **98%** | 98% | 92% | 0.36 | 2 |
| site2 hard: three rules | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 1 |
| site2 hard: three rules + plain destination | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 88% | 0.61 | 1 |
| site2 hard: three rules + shift-tolerant rule | 95% | 100% | 90% | 100% | 95% | 100% | **97%** | 98% | 87% | 0.67 | 1 |

## 95% intervals

* site2 hard dynamic, shift-tolerant rule alone minus plain destination rule alone (run 31): hard-case recall -6 to 9 points; false alarms 0.03 to 0.33 per 100 steps
* site2 hard dynamic, three rules + shift-tolerant rule minus three rules + plain destination: hard-case recall -7 to 7 points; false alarms 0.00 to 0.28 per 100 steps
* site2 hard dynamic2, shift-tolerant rule alone minus plain destination rule alone (run 31): hard-case recall -18 to 4 points; false alarms -0.19 to 0.17 per 100 steps
* site2 hard dynamic2, three rules + shift-tolerant rule minus three rules + plain destination: hard-case recall -10 to 3 points; false alarms -0.17 to 0.17 per 100 steps
* B zoom r40, shift-tolerant rule alone minus plain destination rule alone (run 31): hard-case recall 0 to 0 points; false alarms 0.33 to 0.97 per 100 steps
* B zoom r40, three rules + shift-tolerant rule minus three rules + plain destination: hard-case recall 0 to 0 points; false alarms 0.33 to 0.92 per 100 steps
* B zoom r25, shift-tolerant rule alone minus plain destination rule alone (run 31): hard-case recall 0 to 5 points; false alarms 0.11 to 0.53 per 100 steps
* B zoom r25, three rules + shift-tolerant rule minus three rules + plain destination: hard-case recall 0 to 5 points; false alarms 0.11 to 0.53 per 100 steps
* B 512, shift-tolerant rule alone minus plain destination rule alone (run 31): hard-case recall 0 to 9 points; false alarms -0.14 to 0.39 per 100 steps
* B 512, three rules + shift-tolerant rule minus three rules + plain destination: hard-case recall 0 to 0 points; false alarms -0.14 to 0.36 per 100 steps
* C, shift-tolerant rule alone minus plain destination rule alone (run 31): hard-case recall 0 to 0 points; false alarms 0.25 to 0.89 per 100 steps
* C, three rules + shift-tolerant rule minus three rules + plain destination: hard-case recall 0 to 0 points; false alarms 0.25 to 0.89 per 100 steps
* E, shift-tolerant rule alone minus plain destination rule alone (run 31): hard-case recall 0 to 0 points; false alarms 0.00 to 0.56 per 100 steps
* E, three rules + shift-tolerant rule minus three rules + plain destination: hard-case recall 0 to 0 points; false alarms -0.03 to 0.50 per 100 steps
* site2 hard, shift-tolerant rule alone minus plain destination rule alone (run 31): hard-case recall 0 to 0 points; false alarms -0.06 to 0.17 per 100 steps
* site2 hard, three rules + shift-tolerant rule minus three rules + plain destination: hard-case recall 0 to 0 points; false alarms -0.06 to 0.17 per 100 steps
