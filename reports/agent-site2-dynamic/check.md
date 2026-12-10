# Packaged online detector vs offline three-rule detector

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard dynamic: offline three rules (combo3) | 90% | 100% | 90% | 85% | 15% | 100% | **80%** | 67% | 92% | 0.19 | 1 |
| site2 hard dynamic: online StuckDetector | 90% | 100% | 90% | 85% | 15% | 100% | **80%** | 67% | 92% | 0.19 | 2 |
| site2 hard dynamic: offline, mode chosen by pick_mode (all) | 90% | 100% | 90% | 85% | 15% | 100% | **80%** | 67% | 92% | 0.19 | 1 |
| site2 hard dynamic: online StuckDetector, automatic mode (all) | 90% | 100% | 90% | 85% | 15% | 100% | **80%** | 67% | 92% | 0.19 | 2 |

## Checks

* site2 hard dynamic: {'auto_mode': 'all', 'auto_warm_up_alarms': {'all': 2, 'masked': 13, 'new': 40}, 'pick_mode_alarms': {'all': 2, 'masked': 13, 'new': 40}, 'auto_online_alarm_steps_not_flagged_offline': 0, 'warm_up_stats_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 96, 'steps': 8400, 'ms_per_step': 0.49}
