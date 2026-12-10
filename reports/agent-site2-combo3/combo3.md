# All three simple rules combined (fixed settings), site B recordings

Trap sessions without any stuck label are left out (see the summary).

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 reader zoom r40: per-button + screen-hash | 100% | 100% | 95% | 95% | 40% | 100% | **88%** | 78% | 97% | 0.00 | 1 |
| site2 reader zoom r40: action repetition (k 3, W 4) | 85% | 95% | 85% | 80% | 95% | 80% | **87%** | 85% | 99% | 0.00 | 3 |
| site2 reader zoom r40: all three (repetition k 3, W 4) | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 97% | 0.00 | 1 |
| site2 reader zoom r40: all three (repetition k 4, W 5) | 100% | 100% | 95% | 95% | 85% | 100% | **96%** | 93% | 98% | 0.00 | 1 |

## Summary: [hard-case recall %, false alarms per 100 steps]

* site2 reader zoom r40: {'per-button + screen-hash': [78, 0.0], 'action repetition (k 3, W 4)': [85, 0.0], 'all three (repetition k 3, W 4)': [97, 0.0], 'all three (repetition k 4, W 5)': [93, 0.0], 'unlabelled trap sessions left out': 0}

## 95% intervals: all three (k 3, W 4) minus per-button + screen-hash

* site2 reader zoom r40: hard-case recall 9 to 29 points; false alarms 0.00 to 0.00 per 100 steps
