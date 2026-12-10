# Packaged detector with the destination rule vs offline dest_rule.py

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B zoom r40: offline three rules + destination | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 85% | 0.75 | 1 |
| B zoom r40: online StuckDetector(destination=True) | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 85% | 0.75 | 2 |
| B zoom r25: offline three rules + destination | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 88% | 0.69 | 1 |
| B zoom r25: online StuckDetector(destination=True) | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 87% | 0.69 | 2 |
| B 512: offline three rules + destination | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.19 | 1 |
| B 512: online StuckDetector(destination=True) | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.22 | 1 |
| C: offline three rules + destination | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 96% | 0.44 | 1 |
| C: online StuckDetector(destination=True) | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 96% | 0.44 | 2 |
| E: offline three rules + destination | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.86 | 1 |
| E: online StuckDetector(destination=True) | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 78% | 1.86 | 2 |
| site2 hard: offline three rules + destination | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 88% | 0.61 | 1 |
| site2 hard: online StuckDetector(destination=True) | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 88% | 0.61 | 2 |
| site2 hard dynamic: offline three rules + destination | 90% | 100% | 100% | 95% | 75% | 100% | **93%** | 90% | 91% | 0.22 | 1 |
| site2 hard dynamic: online StuckDetector(destination=True) | 90% | 100% | 100% | 95% | 75% | 100% | **93%** | 90% | 91% | 0.22 | 2 |

## Checks

* B zoom r40: {'T_offline': 2.0, 'T_online': 2.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 43}
* B zoom r25: {'T_offline': 2.0, 'T_online': 2.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 70}
* B 512: {'T_offline': 1.0, 'T_online': 1.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 130}
* C: {'T_offline': 1.0, 'T_online': 1.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 40}
* E: {'T_offline': 2.949999999999932, 'T_online': 2.949999999999932, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 81}
* site2 hard: {'T_offline': 3.0, 'T_online': 3.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 81}
* site2 hard dynamic: {'T_offline': 20.0, 'T_online': 20.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 69}
