# Packaged detector with the destination rule vs offline dest_rule.py

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard dynamic2: offline three rules + destination | 95% | 100% | 100% | 95% | 40% | 100% | **88%** | 78% | 77% | 0.81 | 1 |
| site2 hard dynamic2: online StuckDetector(destination=True) | 95% | 100% | 100% | 95% | 40% | 100% | **88%** | 78% | 77% | 0.81 | 2 |

## Checks

* site2 hard dynamic2: {'T_offline': 42.0, 'T_online': 42.0, 'destinations_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 166}
