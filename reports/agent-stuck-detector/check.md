# Packaged online detector vs offline three-rule detector

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| reader zoom r25: offline three rules (combo3) | 95% | 100% | 75% | 75% | 40% | 95% | **80%** | 70% | 88% | 0.50 | 1 |
| reader zoom r25: online StuckDetector | 95% | 100% | 75% | 75% | 40% | 95% | **80%** | 70% | 89% | 0.50 | 2 |
| reader 512x512 r40: offline three rules (combo3) | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 1 |
| reader 512x512 r40: online StuckDetector | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 2 |

## Checks

* reader zoom r25: {'warm_up_stats_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 109, 'steps': 8400, 'ms_per_step': 0.49}
* reader 512x512 r40: {'warm_up_stats_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 151, 'steps': 8400, 'ms_per_step': 0.47}
