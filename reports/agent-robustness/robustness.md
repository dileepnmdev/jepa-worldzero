# Robustness of the simple rules to window size and zoom (site B)

Fixed settings: screen-hash h 2, N 3; per-button {'ratio': 0.5, 'k': 2, 'w': 5}. Sessions: {'512x512 (reference, b2)': {'clean_sessions': 90, 'trap_sessions': 180, 'buttons_known_own': 15, 'buttons_known_old': 15}, '800x600 window': {'clean_sessions': 90, 'trap_sessions': 120, 'buttons_known_own': 15, 'buttons_known_old': 15}, 'zoom 125%': {'clean_sessions': 90, 'trap_sessions': 120, 'buttons_known_own': 15, 'buttons_known_old': 15}}.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 512x512 (reference, b2): screen-hash | 83% | 100% | 63% | 67% | 60% | 93% | **78%** | 73% | 81% | 0.86 | 1 |
| 512x512 (reference, b2): per-button + screen-hash, own warm-up | 90% | 100% | 90% | 90% | 70% | 97% | **89%** | 86% | 76% | 1.61 | 1 |
| 800x600 window: screen-hash | 85% | 100% | 65% | 70% | 70% | 100% | **82%** | 80% | 74% | 1.69 | 1 |
| 800x600 window: per-button + screen-hash, own warm-up | 95% | 100% | 95% | 85% | 90% | 100% | **94%** | 92% | 70% | 2.75 | 1 |
| 800x600 window: per-button + screen-hash, old 512x512 warm-up | 95% | 100% | 95% | 95% | 100% | 100% | **98%** | 98% | 63% | 4.42 | 1 |
| zoom 125%: screen-hash | 30% | 95% | 35% | 45% | 45% | 25% | **46%** | 38% | 79% | 0.39 | 1 |
| zoom 125%: per-button + screen-hash, own warm-up | 45% | 100% | 75% | 65% | 75% | 90% | **75%** | 77% | 72% | 1.25 | 2 |
| zoom 125%: per-button + screen-hash, old 512x512 warm-up | 45% | 100% | 75% | 65% | 75% | 80% | **73%** | 73% | 69% | 1.53 | 2 |

## 95% intervals per condition (2,000 bootstrap resamples of sessions)

* 512x512 (reference, b2): hard-case recall screen-hash 64% to 82%, per-button + screen-hash 78% to 93%; false alarms 0.58 to 1.14 vs 1.25 to 2.00 per 100 steps
* 800x600 window: hard-case recall screen-hash 70% to 90%, per-button + screen-hash 85% to 98%; false alarms 1.31 to 2.11 vs 2.28 to 3.22 per 100 steps
* zoom 125%: hard-case recall screen-hash 26% to 51%, per-button + screen-hash 66% to 87%; false alarms 0.22 to 0.58 vs 0.92 to 1.61 per 100 steps
