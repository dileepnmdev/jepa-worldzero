# All three simple rules combined (fixed settings), site B recordings

Trap sessions without any stuck label are left out (see the summary).

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| reader site C zoom r40: per-button + screen-hash | 85% | 100% | 95% | 90% | 20% | 100% | **82%** | 70% | 100% | 0.06 | 2 |
| reader site C zoom r40: action repetition (k 3, W 4) | 75% | 95% | 90% | 70% | 40% | 85% | **76%** | 65% | 100% | 0.00 | 3 |
| reader site C zoom r40: all three (repetition k 3, W 4) | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| reader site C zoom r40: all three (repetition k 4, W 5) | 90% | 100% | 95% | 90% | 35% | 100% | **85%** | 75% | 100% | 0.06 | 2 |
| reader site E zoom r40: per-button + screen-hash | 95% | 100% | 95% | 100% | 25% | 100% | **86%** | 75% | 84% | 1.08 | 1 |
| reader site E zoom r40: action repetition (k 3, W 4) | 70% | 80% | 65% | 80% | 30% | 90% | **69%** | 67% | 100% | 0.00 | 3 |
| reader site E zoom r40: all three (repetition k 3, W 4) | 95% | 100% | 95% | 100% | 35% | 100% | **88%** | 78% | 84% | 1.08 | 1 |
| reader site E zoom r40: all three (repetition k 4, W 5) | 95% | 100% | 95% | 100% | 25% | 100% | **86%** | 75% | 84% | 1.08 | 1 |

## Summary: [hard-case recall %, false alarms per 100 steps]

* reader site C zoom r40: {'per-button + screen-hash': [70, 0.06], 'action repetition (k 3, W 4)': [65, 0.0], 'all three (repetition k 3, W 4)': [77, 0.06], 'all three (repetition k 4, W 5)': [75, 0.06], 'unlabelled trap sessions left out': 0}
* reader site E zoom r40: {'per-button + screen-hash': [75, 1.08], 'action repetition (k 3, W 4)': [67, 0.0], 'all three (repetition k 3, W 4)': [78, 1.08], 'all three (repetition k 4, W 5)': [75, 1.08], 'unlabelled trap sessions left out': 0}

## 95% intervals: all three (k 3, W 4) minus per-button + screen-hash

* reader site C zoom r40: hard-case recall 2 to 14 points; false alarms 0.00 to 0.00 per 100 steps
* reader site E zoom r40: hard-case recall 0 to 8 points; false alarms 0.00 to 0.00 per 100 steps
