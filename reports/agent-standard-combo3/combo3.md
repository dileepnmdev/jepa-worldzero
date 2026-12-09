# All three simple rules combined (fixed settings), site B recordings

Trap sessions without any stuck label are left out (see the summary).

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| reader 512x512 r40: per-button + screen-hash | 95% | 100% | 95% | 95% | 40% | 100% | **88%** | 78% | 78% | 0.78 | 1 |
| reader 512x512 r40: action repetition (k 3, W 4) | 80% | 70% | 80% | 80% | 45% | 95% | **75%** | 73% | 99% | 0.03 | 3 |
| reader 512x512 r40: all three (repetition k 3, W 4) | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 1 |
| reader 512x512 r40: all three (repetition k 4, W 5) | 95% | 100% | 100% | 95% | 50% | 100% | **90%** | 82% | 79% | 0.78 | 1 |
| reader zoom r40: per-button + screen-hash | 85% | 100% | 75% | 70% | 15% | 100% | **74%** | 62% | 87% | 0.50 | 2 |
| reader zoom r40: action repetition (k 3, W 4) | 80% | 85% | 65% | 65% | 50% | 80% | **71%** | 65% | 100% | 0.00 | 3 |
| reader zoom r40: all three (repetition k 3, W 4) | 95% | 100% | 85% | 75% | 55% | 100% | **85%** | 77% | 89% | 0.50 | 2 |
| reader zoom r40: all three (repetition k 4, W 5) | 95% | 100% | 85% | 70% | 35% | 100% | **81%** | 68% | 88% | 0.50 | 2 |
| reader zoom r25: per-button + screen-hash | 85% | 100% | 75% | 65% | 10% | 95% | **72%** | 57% | 88% | 0.50 | 2 |
| reader zoom r25: action repetition (k 3, W 4) | 65% | 75% | 60% | 70% | 30% | 80% | **63%** | 60% | 99% | 0.00 | 3 |
| reader zoom r25: all three (repetition k 3, W 4) | 95% | 100% | 75% | 75% | 40% | 95% | **80%** | 70% | 88% | 0.50 | 1 |
| reader zoom r25: all three (repetition k 4, W 5) | 85% | 100% | 75% | 75% | 30% | 95% | **77%** | 67% | 89% | 0.50 | 1 |

## Summary: [hard-case recall %, false alarms per 100 steps]

* reader 512x512 r40: {'per-button + screen-hash': [78, 0.78], 'action repetition (k 3, W 4)': [73, 0.03], 'all three (repetition k 3, W 4)': [83, 0.81], 'all three (repetition k 4, W 5)': [82, 0.78], 'unlabelled trap sessions left out': 0}
* reader zoom r40: {'per-button + screen-hash': [62, 0.5], 'action repetition (k 3, W 4)': [65, 0.0], 'all three (repetition k 3, W 4)': [77, 0.5], 'all three (repetition k 4, W 5)': [68, 0.5], 'unlabelled trap sessions left out': 0}
* reader zoom r25: {'per-button + screen-hash': [57, 0.5], 'action repetition (k 3, W 4)': [60, 0.0], 'all three (repetition k 3, W 4)': [70, 0.5], 'all three (repetition k 4, W 5)': [67, 0.5], 'unlabelled trap sessions left out': 0}

## 95% intervals: all three (k 3, W 4) minus per-button + screen-hash

* reader 512x512 r40: hard-case recall 0 to 11 points; false alarms 0.00 to 0.08 per 100 steps
* reader zoom r40: hard-case recall 6 to 25 points; false alarms 0.00 to 0.00 per 100 steps
* reader zoom r25: hard-case recall 5 to 22 points; false alarms 0.00 to 0.00 per 100 steps
