# Destination rule on by default?

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C varied seed 48: detector, destination off (mode all) | 65% | 100% | 65% | 60% | 55% | 85% | **72%** | 67% | 92% | 0.39 | 3 |
| C varied seed 48: detector, destination on (mode all) | 80% | 100% | 80% | 80% | 90% | 90% | **87%** | 87% | 93% | 0.42 | 3 |

## 95% intervals, on minus off

* C varied seed 48: hard-case recall 10 to 30 points; false alarms 0.00 to 0.08 per 100 steps

Decision (rule written before recording): {'C varied seed 48': {'hard_gain_points': 20.000000000000007, 'fa_change': 0.02777777777777779, 'turn_on': True}}
