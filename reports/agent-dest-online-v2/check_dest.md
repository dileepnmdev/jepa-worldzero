# Packaged detector with the destination rule vs offline dest_rule.py

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B zoom r40: offline three rules + destination | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 89% | 0.56 | 2 |
| B zoom r40: online StuckDetector(destination=True) | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 89% | 0.56 | 2 |
| B zoom r25: offline three rules + destination | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 90% | 0.50 | 1 |
| B zoom r25: online StuckDetector(destination=True) | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 90% | 0.50 | 2 |
| B 512: offline three rules + destination | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 80% | 0.89 | 1 |
| B 512: online StuckDetector(destination=True) | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 80% | 0.89 | 1 |
| C: offline three rules + destination | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 99% | 0.11 | 1 |
| C: online StuckDetector(destination=True) | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 99% | 0.11 | 2 |
| E: offline three rules + destination | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 84% | 1.22 | 1 |
| E: online StuckDetector(destination=True) | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 84% | 1.22 | 2 |
| site2 hard: offline three rules + destination | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 95% | 0.28 | 1 |
| site2 hard: online StuckDetector(destination=True) | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 95% | 0.28 | 2 |
| site2 hard dynamic: offline three rules + destination | 90% | 100% | 100% | 95% | 60% | 100% | **91%** | 85% | 93% | 0.19 | 1 |
| site2 hard dynamic: online StuckDetector(destination=True) | 90% | 100% | 100% | 95% | 60% | 100% | **91%** | 85% | 93% | 0.19 | 2 |
| site2 hard dynamic2: offline three rules + destination | 95% | 100% | 100% | 95% | 35% | 100% | **88%** | 77% | 78% | 0.64 | 1 |
| site2 hard dynamic2: online StuckDetector(destination=True) | 95% | 100% | 100% | 95% | 35% | 100% | **88%** | 77% | 77% | 0.64 | 2 |

## Checks

* B zoom r40: {'T_offline': 2.0, 'T_online': 2.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 49}
* B zoom r25: {'T_offline': 2.0, 'T_online': 2.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 83}
* B 512: {'T_offline': 1.0, 'T_online': 1.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 134}
* C: {'T_offline': 1.0, 'T_online': 1.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 44}
* E: {'T_offline': 2.949999999999932, 'T_online': 2.949999999999932, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 87}
* site2 hard: {'T_offline': 3.0, 'T_online': 3.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 82}
* site2 hard dynamic: {'T_offline': 20.0, 'T_online': 20.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 70}
* site2 hard dynamic2: {'T_offline': 42.0, 'T_online': 42.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 171}
