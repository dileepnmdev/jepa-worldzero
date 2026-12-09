# All three simple rules combined (fixed settings), site B recordings

Trap sessions without any stuck label are left out (see the summary).

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| scripted 512x512: per-button + screen-hash | 90% | 100% | 90% | 90% | 70% | 97% | **89%** | 86% | 76% | 1.61 | 1 |
| scripted 512x512: action repetition (k 3, W 4) | 30% | 33% | 40% | 3% | 10% | 20% | **23%** | 11% | 80% | 0.00 | 5 |
| scripted 512x512: all three (repetition k 3, W 4) | 93% | 100% | 90% | 90% | 70% | 97% | **90%** | 86% | 75% | 1.61 | 1 |
| scripted 512x512: all three (repetition k 4, W 5) | 90% | 100% | 90% | 90% | 70% | 97% | **89%** | 86% | 76% | 1.61 | 1 |
| scripted zoom: per-button + screen-hash | 45% | 100% | 75% | 65% | 75% | 90% | **75%** | 77% | 72% | 1.25 | 2 |
| scripted zoom: action repetition (k 3, W 4) | 15% | 25% | 15% | 5% | 30% | 15% | **18%** | 17% | 82% | 0.17 | 5 |
| scripted zoom: all three (repetition k 3, W 4) | 55% | 100% | 75% | 70% | 80% | 90% | **78%** | 80% | 73% | 1.28 | 2 |
| scripted zoom: all three (repetition k 4, W 5) | 45% | 100% | 75% | 65% | 75% | 90% | **75%** | 77% | 72% | 1.25 | 2 |
| reader 512x512 r40: per-button + screen-hash | 95% | 100% | 100% | 100% | 50% | 95% | **92%** | 82% | 87% | 0.56 | 1 |
| reader 512x512 r40: action repetition (k 3, W 4) | 80% | 90% | 80% | 75% | 64% | 100% | **82%** | 80% | 100% | 0.00 | 3 |
| reader 512x512 r40: all three (repetition k 3, W 4) | 95% | 100% | 100% | 100% | 64% | 100% | **95%** | 88% | 87% | 0.56 | 1 |
| reader 512x512 r40: all three (repetition k 4, W 5) | 95% | 100% | 100% | 100% | 50% | 100% | **93%** | 83% | 87% | 0.56 | 1 |
| reader zoom r40: per-button + screen-hash | 95% | 100% | 85% | 95% | 38% | 100% | **88%** | 78% | 82% | 1.06 | 1 |
| reader zoom r40: action repetition (k 3, W 4) | 90% | 80% | 85% | 75% | 77% | 95% | **84%** | 82% | 100% | 0.03 | 3 |
| reader zoom r40: all three (repetition k 3, W 4) | 100% | 100% | 95% | 95% | 77% | 100% | **96%** | 91% | 83% | 1.08 | 1 |
| reader zoom r40: all three (repetition k 4, W 5) | 100% | 100% | 85% | 95% | 38% | 100% | **89%** | 78% | 82% | 1.06 | 1 |
| reader zoom r25: per-button + screen-hash | 90% | 100% | 75% | 75% | 33% | 100% | **81%** | 69% | 91% | 0.42 | 2 |
| reader zoom r25: action repetition (k 3, W 4) | 60% | 80% | 75% | 60% | 53% | 70% | **67%** | 61% | 98% | 0.03 | 3 |
| reader zoom r25: all three (repetition k 3, W 4) | 90% | 100% | 90% | 80% | 60% | 100% | **88%** | 80% | 90% | 0.44 | 2 |
| reader zoom r25: all three (repetition k 4, W 5) | 90% | 100% | 80% | 75% | 40% | 100% | **83%** | 72% | 91% | 0.42 | 2 |
| reader zoom r10: per-button + screen-hash | 65% | 100% | 80% | 80% | 29% | 100% | **77%** | 70% | 79% | 0.94 | 2 |
| reader zoom r10: action repetition (k 3, W 4) | 70% | 70% | 45% | 55% | 35% | 75% | **59%** | 55% | 99% | 0.00 | 3 |
| reader zoom r10: all three (repetition k 3, W 4) | 75% | 100% | 85% | 85% | 41% | 100% | **82%** | 75% | 80% | 0.94 | 2 |
| reader zoom r10: all three (repetition k 4, W 5) | 70% | 100% | 80% | 85% | 35% | 100% | **79%** | 73% | 79% | 0.94 | 2 |
| reader zoom r25 fixed labels: per-button + screen-hash | 85% | 100% | 75% | 65% | 10% | 95% | **72%** | 57% | 88% | 0.50 | 2 |
| reader zoom r25 fixed labels: action repetition (k 3, W 4) | 65% | 75% | 60% | 70% | 30% | 80% | **63%** | 60% | 99% | 0.00 | 3 |
| reader zoom r25 fixed labels: all three (repetition k 3, W 4) | 95% | 100% | 75% | 75% | 40% | 95% | **80%** | 70% | 88% | 0.50 | 1 |
| reader zoom r25 fixed labels: all three (repetition k 4, W 5) | 85% | 100% | 75% | 75% | 30% | 95% | **77%** | 67% | 89% | 0.50 | 1 |

## Summary: [hard-case recall %, false alarms per 100 steps]

* scripted 512x512: {'per-button + screen-hash': [86, 1.61], 'action repetition (k 3, W 4)': [11, 0.0], 'all three (repetition k 3, W 4)': [86, 1.61], 'all three (repetition k 4, W 5)': [86, 1.61], 'unlabelled trap sessions left out': 0}
* scripted zoom: {'per-button + screen-hash': [77, 1.25], 'action repetition (k 3, W 4)': [17, 0.17], 'all three (repetition k 3, W 4)': [80, 1.28], 'all three (repetition k 4, W 5)': [77, 1.25], 'unlabelled trap sessions left out': 0}
* reader 512x512 r40: {'per-button + screen-hash': [82, 0.56], 'action repetition (k 3, W 4)': [80, 0.0], 'all three (repetition k 3, W 4)': [88, 0.56], 'all three (repetition k 4, W 5)': [83, 0.56], 'unlabelled trap sessions left out': 6}
* reader zoom r40: {'per-button + screen-hash': [78, 1.06], 'action repetition (k 3, W 4)': [82, 0.03], 'all three (repetition k 3, W 4)': [91, 1.08], 'all three (repetition k 4, W 5)': [78, 1.06], 'unlabelled trap sessions left out': 7}
* reader zoom r25: {'per-button + screen-hash': [69, 0.42], 'action repetition (k 3, W 4)': [61, 0.03], 'all three (repetition k 3, W 4)': [80, 0.44], 'all three (repetition k 4, W 5)': [72, 0.42], 'unlabelled trap sessions left out': 5}
* reader zoom r10: {'per-button + screen-hash': [70, 0.94], 'action repetition (k 3, W 4)': [55, 0.0], 'all three (repetition k 3, W 4)': [75, 0.94], 'all three (repetition k 4, W 5)': [73, 0.94], 'unlabelled trap sessions left out': 3}
* reader zoom r25 fixed labels: {'per-button + screen-hash': [57, 0.5], 'action repetition (k 3, W 4)': [60, 0.0], 'all three (repetition k 3, W 4)': [70, 0.5], 'all three (repetition k 4, W 5)': [67, 0.5], 'unlabelled trap sessions left out': 0}

## 95% intervals: all three (k 3, W 4) minus per-button + screen-hash

* scripted 512x512: hard-case recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* scripted zoom: hard-case recall 0 to 9 points; false alarms 0.00 to 0.08 per 100 steps
* reader 512x512 r40: hard-case recall 0 to 13 points; false alarms 0.00 to 0.00 per 100 steps
* reader zoom r40: hard-case recall 2 to 18 points; false alarms 0.00 to 0.08 per 100 steps
* reader zoom r25: hard-case recall 2 to 18 points; false alarms 0.00 to 0.08 per 100 steps
* reader zoom r10: hard-case recall 0 to 12 points; false alarms 0.00 to 0.00 per 100 steps
* reader zoom r25 fixed labels: hard-case recall 5 to 22 points; false alarms 0.00 to 0.00 per 100 steps
