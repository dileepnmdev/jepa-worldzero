# Destination rule on by default?

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site3 reader seed 50: detector, destination off (mode all) | 95% | 100% | 90% | 100% | 100% | 100% | **98%** | 100% | 45% | 5.75 | 1 |
| site3 reader seed 50: detector, destination on (mode all) | 95% | 100% | 90% | 100% | 100% | 100% | **98%** | 100% | 46% | 5.78 | 1 |

## 95% intervals, on minus off

* site3 reader seed 50: hard-case recall 0 to 0 points; false alarms 0.00 to 0.08 per 100 steps

Decision (rule written before recording): {'site3 reader seed 50': {'hard_gain_points': 0.0, 'fa_change': 0.02777777777777768, 'turn_on': False}}
