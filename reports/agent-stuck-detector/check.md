# Packaged online detector vs offline three-rule detector

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| reader zoom r25: offline three rules (combo3) | 95% | 100% | 75% | 75% | 40% | 95% | **80%** | 70% | 88% | 0.50 | 1 |
| reader zoom r25: online StuckDetector | 95% | 100% | 75% | 75% | 40% | 95% | **80%** | 70% | 89% | 0.50 | 2 |
| reader zoom r25: offline, mode chosen by pick_mode (masked) | 90% | 100% | 65% | 90% | 40% | 95% | **80%** | 75% | 97% | 0.06 | 1 |
| reader zoom r25: online StuckDetector, automatic mode (masked) | 90% | 100% | 65% | 90% | 40% | 95% | **80%** | 75% | 97% | 0.06 | 2 |
| reader 512x512 r40: offline three rules (combo3) | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 1 |
| reader 512x512 r40: online StuckDetector | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 2 |
| reader 512x512 r40: offline, mode chosen by pick_mode (all) | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 1 |
| reader 512x512 r40: online StuckDetector, automatic mode (all) | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 2 |
| reader zoom r40: offline three rules (combo3) | 95% | 100% | 85% | 75% | 55% | 100% | **85%** | 77% | 89% | 0.50 | 2 |
| reader zoom r40: online StuckDetector | 95% | 100% | 85% | 75% | 55% | 100% | **85%** | 77% | 89% | 0.50 | 2 |
| reader zoom r40: offline, mode chosen by pick_mode (masked) | 95% | 100% | 85% | 80% | 55% | 95% | **85%** | 77% | 100% | 0.03 | 2 |
| reader zoom r40: online StuckDetector, automatic mode (masked) | 95% | 100% | 85% | 80% | 55% | 95% | **85%** | 77% | 100% | 0.03 | 2 |
| site C: offline three rules (combo3) | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| site C: online StuckDetector | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| site C: offline, mode chosen by pick_mode (all) | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| site C: online StuckDetector, automatic mode (all) | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| site E: offline three rules (combo3) | 95% | 100% | 95% | 100% | 35% | 100% | **88%** | 78% | 84% | 1.08 | 1 |
| site E: online StuckDetector | 95% | 100% | 95% | 100% | 35% | 100% | **88%** | 78% | 85% | 1.08 | 2 |
| site E: offline, mode chosen by pick_mode (all) | 95% | 100% | 95% | 100% | 35% | 100% | **88%** | 78% | 84% | 1.08 | 1 |
| site E: online StuckDetector, automatic mode (all) | 95% | 100% | 95% | 100% | 35% | 100% | **88%** | 78% | 85% | 1.08 | 2 |

## Checks

* reader zoom r25: {'auto_mode': 'masked', 'auto_warm_up_alarms': {'all': 1, 'masked': 0, 'new': 20}, 'pick_mode_alarms': {'all': 1, 'masked': 0, 'new': 20}, 'auto_online_alarm_steps_not_flagged_offline': 0, 'warm_up_stats_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 109, 'steps': 8400, 'ms_per_step': 0.4}
* reader 512x512 r40: {'auto_mode': 'all', 'auto_warm_up_alarms': {'all': 6, 'masked': 22, 'new': 54}, 'pick_mode_alarms': {'all': 6, 'masked': 22, 'new': 54}, 'auto_online_alarm_steps_not_flagged_offline': 0, 'warm_up_stats_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 151, 'steps': 8400, 'ms_per_step': 0.37}
* reader zoom r40: {'auto_mode': 'masked', 'auto_warm_up_alarms': {'all': 11, 'masked': 0, 'new': 34}, 'pick_mode_alarms': {'all': 11, 'masked': 0, 'new': 34}, 'auto_online_alarm_steps_not_flagged_offline': 0, 'warm_up_stats_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 78, 'steps': 8400, 'ms_per_step': 0.42}
* site C: {'auto_mode': 'all', 'auto_warm_up_alarms': {'all': 0, 'masked': 31, 'new': 34}, 'pick_mode_alarms': {'all': 0, 'masked': 31, 'new': 34}, 'auto_online_alarm_steps_not_flagged_offline': 0, 'warm_up_stats_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 49, 'steps': 8400, 'ms_per_step': 0.47}
* site E: {'auto_mode': 'all', 'auto_warm_up_alarms': {'all': 11, 'masked': 25, 'new': 16}, 'pick_mode_alarms': {'all': 11, 'masked': 25, 'new': 16}, 'auto_online_alarm_steps_not_flagged_offline': 0, 'warm_up_stats_identical': True, 'online_alarm_steps_not_flagged_offline': 0, 'offline_steps_flagged_only_retroactively': 100, 'steps': 8400, 'ms_per_step': 0.39}
