# Packaged online detector vs offline three-rule detector

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard dynamic2: offline three rules (combo3) | 90% | 100% | 75% | 90% | 25% | 100% | **80%** | 72% | 76% | 0.64 | 2 |
| site2 hard dynamic2: online StuckDetector | 90% | 100% | 75% | 90% | 25% | 100% | **80%** | 72% | 75% | 0.64 | 3 |
| site2 hard dynamic2: offline, mode chosen by pick_mode (all) | 90% | 100% | 75% | 90% | 25% | 100% | **80%** | 72% | 76% | 0.64 | 2 |
| site2 hard dynamic2: online StuckDetector, automatic mode (all) | 90% | 100% | 75% | 90% | 25% | 100% | **80%** | 72% | 75% | 0.64 | 3 |

## Checks

* site2 hard dynamic2: {'auto_mode': 'all', 'auto_warm_up_alarms': {'all': 1, 'masked': 39, 'new': 33}, 'pick_mode_alarms': {'all': 1, 'masked': 39, 'new': 33}, 'auto_online_alarm_steps_not_flagged_offline': 0, 'warm_up_stats_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 223, 'steps': 8400, 'ms_per_step': 0.39}
