# Rule 1 on small in-place changes (run 45)

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site3 seed 51 (new): shipped | 95% | 100% | 100% | 95% | 100% | 100% | **98%** | 98% | 45% | 4.56 | 2 |
| site3 seed 51 (new): a_patches | 95% | 100% | 100% | 95% | 100% | 100% | **98%** | 98% | 48% | 3.94 | 2 |
| site3 seed 51 (new): b_hash32 | 95% | 100% | 100% | 95% | 100% | 100% | **98%** | 98% | 45% | 4.56 | 2 |
| site3 seed 51 (new): ab | 95% | 100% | 100% | 95% | 100% | 100% | **98%** | 98% | 48% | 3.94 | 2 |
| site3 seed 51 (new): c_fine256 | 85% | 100% | 100% | 95% | 100% | 100% | **97%** | 98% | 95% | 0.42 | 2 |

## Variant minus shipped (95% intervals)

* site3 seed 51 (new), a_patches: hard-case recall +0.0 points (0 to 0); false alarms -0.61 per 100 steps (-0.86 to -0.39)
* site3 seed 51 (new), b_hash32: hard-case recall +0.0 points (0 to 0); false alarms +0.00 per 100 steps (0.00 to 0.00)
* site3 seed 51 (new), ab: hard-case recall +0.0 points (0 to 0); false alarms -0.61 per 100 steps (-0.86 to -0.39)
* site3 seed 51 (new), c_fine256: hard-case recall +0.0 points (0 to 0); false alarms -4.14 per 100 steps (-4.67 to -3.61)
