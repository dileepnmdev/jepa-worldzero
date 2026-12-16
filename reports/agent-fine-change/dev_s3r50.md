# Rule 1 on small in-place changes (run 45)

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site3 seed 50 (dev): shipped | 95% | 100% | 90% | 100% | 100% | 100% | **98%** | 100% | 46% | 5.78 | 1 |
| site3 seed 50 (dev): a_patches | 95% | 100% | 90% | 100% | 100% | 100% | **98%** | 100% | 50% | 4.86 | 2 |
| site3 seed 50 (dev): b_hash32 | 95% | 100% | 90% | 100% | 100% | 100% | **98%** | 100% | 46% | 5.78 | 1 |
| site3 seed 50 (dev): ab | 95% | 100% | 90% | 100% | 100% | 100% | **98%** | 100% | 50% | 4.86 | 2 |
| site3 seed 50 (dev): c_fine256 | 95% | 90% | 90% | 100% | 100% | 100% | **96%** | 100% | 89% | 0.56 | 2 |

## Variant minus shipped (95% intervals)

* site3 seed 50 (dev), a_patches: hard-case recall +0.0 points (0 to 0); false alarms -0.92 per 100 steps (-1.25 to -0.61)
* site3 seed 50 (dev), b_hash32: hard-case recall +0.0 points (0 to 0); false alarms +0.00 per 100 steps (0.00 to 0.00)
* site3 seed 50 (dev), ab: hard-case recall +0.0 points (0 to 0); false alarms -0.92 per 100 steps (-1.25 to -0.61)
* site3 seed 50 (dev), c_fine256: hard-case recall +0.0 points (0 to 0); false alarms -5.22 per 100 steps (-5.81 to -4.64)
