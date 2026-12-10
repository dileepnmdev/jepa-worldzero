# All three simple rules combined (fixed settings), site B recordings

Trap sessions without any stuck label are left out (see the summary).

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard reader zoom r40: per-button + screen-hash | 80% | 100% | 85% | 80% | 30% | 100% | **79%** | 70% | 94% | 0.22 | 1 |
| site2 hard reader zoom r40: action repetition (k 3, W 4) | 75% | 85% | 80% | 65% | 25% | 85% | **69%** | 58% | 100% | 0.06 | 3 |
| site2 hard reader zoom r40: all three (repetition k 3, W 4) | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 1 |
| site2 hard reader zoom r40: all three (repetition k 4, W 5) | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.22 | 1 |

## Summary: [hard-case recall %, false alarms per 100 steps]

* site2 hard reader zoom r40: {'per-button + screen-hash': [70, 0.22], 'action repetition (k 3, W 4)': [58, 0.06], 'all three (repetition k 3, W 4)': [72, 0.25], 'all three (repetition k 4, W 5)': [72, 0.22], 'unlabelled trap sessions left out': 0}

## 95% intervals: all three (k 3, W 4) minus per-button + screen-hash

* site2 hard reader zoom r40: hard-case recall 0 to 5 points; false alarms 0.00 to 0.08 per 100 steps
