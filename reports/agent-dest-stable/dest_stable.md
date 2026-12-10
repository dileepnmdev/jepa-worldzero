# Destination rule on the stable part of the screen

Per site: {'site2 hard dynamic': {'T_bits': 8.350000000000023, 'buttons': 13, 'mean_stable_bits': 96.07692307692308, 'plain_T_bits': 20.0}, 'site2 hard dynamic2': {'T_bits': 14.0, 'buttons': 13, 'mean_stable_bits': 82.0, 'plain_T_bits': 42.0}, 'B zoom r40': {'T_bits': 2.0, 'buttons': 15, 'mean_stable_bits': 118.4, 'plain_T_bits': 2.0}, 'B zoom r25': {'T_bits': 1.0, 'buttons': 15, 'mean_stable_bits': 117.86666666666666, 'plain_T_bits': 2.0}, 'B 512': {'T_bits': 1.0, 'buttons': 15, 'mean_stable_bits': 139.53333333333333, 'plain_T_bits': 1.0}, 'C': {'T_bits': 4.0, 'buttons': 15, 'mean_stable_bits': 125.8, 'plain_T_bits': 1.0}, 'E': {'T_bits': 8.0, 'buttons': 15, 'mean_stable_bits': 116.13333333333334, 'plain_T_bits': 2.949999999999932}, 'site2 hard': {'T_bits': 3.0, 'buttons': 13, 'mean_stable_bits': 138.30769230769232, 'plain_T_bits': 3.0}}

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard dynamic: stable-part rule alone | 55% | 100% | 70% | 95% | 15% | 85% | **70%** | 65% | 96% | 0.03 | 2 |
| site2 hard dynamic: plain destination rule alone (run 31) | 55% | 100% | 75% | 90% | 75% | 100% | **82%** | 88% | 96% | 0.03 | 2 |
| site2 hard dynamic: three rules | 90% | 100% | 90% | 85% | 15% | 100% | **80%** | 67% | 92% | 0.19 | 1 |
| site2 hard dynamic: three rules + plain destination | 90% | 100% | 100% | 95% | 75% | 100% | **93%** | 90% | 91% | 0.22 | 1 |
| site2 hard dynamic: three rules + stable-part rule | 95% | 100% | 100% | 95% | 30% | 100% | **87%** | 75% | 89% | 0.22 | 1 |
| site2 hard dynamic2: stable-part rule alone | 60% | 100% | 50% | 75% | 25% | 70% | **63%** | 57% | 86% | 0.25 | 2 |
| site2 hard dynamic2: plain destination rule alone (run 31) | 80% | 100% | 85% | 90% | 15% | 80% | **75%** | 62% | 97% | 0.19 | 2 |
| site2 hard dynamic2: three rules | 90% | 100% | 75% | 90% | 25% | 100% | **80%** | 72% | 76% | 0.64 | 2 |
| site2 hard dynamic2: three rules + plain destination | 95% | 100% | 100% | 95% | 40% | 100% | **88%** | 78% | 77% | 0.81 | 1 |
| site2 hard dynamic2: three rules + stable-part rule | 95% | 100% | 90% | 90% | 45% | 100% | **87%** | 78% | 73% | 0.89 | 1 |
| B zoom r40: stable-part rule alone | 65% | 100% | 65% | 70% | 55% | 100% | **76%** | 75% | 82% | 0.56 | 2 |
| B zoom r40: plain destination rule alone (run 31) | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 92% | 0.28 | 2 |
| B zoom r40: three rules | 95% | 100% | 85% | 75% | 55% | 100% | **85%** | 77% | 89% | 0.50 | 2 |
| B zoom r40: three rules + plain destination | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 85% | 0.75 | 1 |
| B zoom r40: three rules + stable-part rule | 95% | 100% | 90% | 90% | 80% | 100% | **92%** | 90% | 78% | 1.00 | 2 |
| B zoom r25: stable-part rule alone | 100% | 100% | 80% | 70% | 70% | 85% | **84%** | 75% | 88% | 0.83 | 2 |
| B zoom r25: plain destination rule alone (run 31) | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 96% | 0.19 | 2 |
| B zoom r25: three rules | 95% | 100% | 75% | 75% | 40% | 95% | **80%** | 70% | 88% | 0.50 | 1 |
| B zoom r25: three rules + plain destination | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 88% | 0.69 | 1 |
| B zoom r25: three rules + stable-part rule | 100% | 100% | 90% | 95% | 90% | 100% | **96%** | 95% | 82% | 1.33 | 1 |
| B 512: stable-part rule alone | 95% | 100% | 100% | 90% | 60% | 60% | **84%** | 70% | 99% | 0.03 | 2 |
| B 512: plain destination rule alone (run 31) | 100% | 100% | 100% | 100% | 100% | 90% | **98%** | 97% | 95% | 0.42 | 2 |
| B 512: three rules | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 1 |
| B 512: three rules + plain destination | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.19 | 1 |
| B 512: three rules + stable-part rule | 100% | 100% | 100% | 100% | 70% | 100% | **95%** | 90% | 78% | 0.83 | 1 |
| C: stable-part rule alone | 80% | 100% | 90% | 85% | 80% | 100% | **89%** | 88% | 86% | 1.00 | 2 |
| C: plain destination rule alone (run 31) | 90% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 96% | 0.39 | 2 |
| C: three rules | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| C: three rules + plain destination | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 96% | 0.44 | 1 |
| C: three rules + stable-part rule | 100% | 100% | 100% | 100% | 80% | 100% | **97%** | 93% | 87% | 1.06 | 1 |
| E: stable-part rule alone | 70% | 100% | 60% | 80% | 40% | 0% | **58%** | 40% | 95% | 0.14 | 2 |
| E: plain destination rule alone (run 31) | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 88% | 0.83 | 2 |
| E: three rules | 95% | 100% | 95% | 100% | 35% | 100% | **88%** | 78% | 84% | 1.08 | 1 |
| E: three rules + plain destination | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.86 | 1 |
| E: three rules + stable-part rule | 95% | 100% | 95% | 100% | 50% | 100% | **90%** | 83% | 82% | 1.22 | 1 |
| site2 hard: stable-part rule alone | 95% | 100% | 95% | 100% | 90% | 100% | **97%** | 97% | 95% | 0.19 | 2 |
| site2 hard: plain destination rule alone (run 31) | 95% | 100% | 95% | 100% | 95% | 100% | **98%** | 98% | 92% | 0.36 | 2 |
| site2 hard: three rules | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 1 |
| site2 hard: three rules + plain destination | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 88% | 0.61 | 1 |
| site2 hard: three rules + stable-part rule | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 91% | 0.44 | 1 |

## 95% intervals

* site2 hard dynamic, stable-part rule alone minus plain destination rule alone (run 31): hard-case recall -37 to -10 points; false alarms -0.08 to 0.08 per 100 steps
* site2 hard dynamic, three rules + stable-part rule minus three rules + plain destination: hard-case recall -26 to -5 points; false alarms -0.08 to 0.08 per 100 steps
* site2 hard dynamic2, stable-part rule alone minus plain destination rule alone (run 31): hard-case recall -14 to 3 points; false alarms -0.14 to 0.25 per 100 steps
* site2 hard dynamic2, three rules + stable-part rule minus three rules + plain destination: hard-case recall -5 to 5 points; false alarms -0.14 to 0.28 per 100 steps
* B zoom r40, stable-part rule alone minus plain destination rule alone (run 31): hard-case recall -34 to -14 points; false alarms 0.06 to 0.50 per 100 steps
* B zoom r40, three rules + stable-part rule minus three rules + plain destination: hard-case recall -16 to -2 points; false alarms 0.03 to 0.47 per 100 steps
* B zoom r25, stable-part rule alone minus plain destination rule alone (run 31): hard-case recall -33 to -12 points; false alarms 0.31 to 1.00 per 100 steps
* B zoom r25, three rules + stable-part rule minus three rules + plain destination: hard-case recall -6 to 0 points; false alarms 0.31 to 1.00 per 100 steps
* B 512, stable-part rule alone minus plain destination rule alone (run 31): hard-case recall -38 to -16 points; false alarms -0.61 to -0.19 per 100 steps
* B 512, three rules + stable-part rule minus three rules + plain destination: hard-case recall -18 to -3 points; false alarms -0.58 to -0.17 per 100 steps
* C, stable-part rule alone minus plain destination rule alone (run 31): hard-case recall -19 to -3 points; false alarms 0.25 to 0.94 per 100 steps
* C, three rules + stable-part rule minus three rules + plain destination: hard-case recall -11 to 0 points; false alarms 0.25 to 0.94 per 100 steps
* E, stable-part rule alone minus plain destination rule alone (run 31): hard-case recall -72 to -47 points; false alarms -1.00 to -0.39 per 100 steps
* E, three rules + stable-part rule minus three rules + plain destination: hard-case recall -27 to -8 points; false alarms -0.97 to -0.33 per 100 steps
* site2 hard, stable-part rule alone minus plain destination rule alone (run 31): hard-case recall -6 to 0 points; false alarms -0.39 to 0.06 per 100 steps
* site2 hard, three rules + stable-part rule minus three rules + plain destination: hard-case recall -6 to 0 points; false alarms -0.39 to 0.06 per 100 steps
