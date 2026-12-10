# Packaged online detector vs offline three-rule detector

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard reader zoom r40: offline three rules (combo3) | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 1 |
| site2 hard reader zoom r40: online StuckDetector | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 3 |
| site2 hard reader zoom r40: offline, mode chosen by pick_mode (all) | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 1 |
| site2 hard reader zoom r40: online StuckDetector, automatic mode (all) | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 3 |

## Checks

* site2 hard reader zoom r40: {'auto_mode': 'all', 'auto_warm_up_alarms': {'all': 0, 'masked': 1, 'new': 34}, 'pick_mode_alarms': {'all': 0, 'masked': 1, 'new': 34}, 'auto_online_alarm_steps_not_flagged_offline': 0, 'warm_up_stats_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 111, 'steps': 8400, 'ms_per_step': 0.4}
