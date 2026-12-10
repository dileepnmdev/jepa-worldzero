# Packaged online detector vs offline three-rule detector

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 reader zoom r40: offline three rules (combo3) | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 97% | 0.00 | 1 |
| site2 reader zoom r40: online StuckDetector | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 96% | 0.00 | 2 |
| site2 reader zoom r40: offline, mode chosen by pick_mode (all) | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 97% | 0.00 | 1 |
| site2 reader zoom r40: online StuckDetector, automatic mode (all) | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 96% | 0.00 | 2 |

## Checks

* site2 reader zoom r40: {'auto_mode': 'all', 'auto_warm_up_alarms': {'all': 0, 'masked': 27, 'new': 55}, 'pick_mode_alarms': {'all': 0, 'masked': 27, 'new': 55}, 'auto_online_alarm_steps_not_flagged_offline': 0, 'warm_up_stats_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 101, 'steps': 8400, 'ms_per_step': 0.39}
