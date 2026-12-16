# Rule 1 on small in-place changes (run 45)

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site3 seed 50 (dev): shipped | 95% | 100% | 90% | 100% | 100% | 100% | **98%** | 100% | 46% | 5.78 | 1 |
| site3 seed 50 (dev): a_patches | 95% | 100% | 90% | 100% | 100% | 100% | **98%** | 100% | 50% | 4.86 | 2 |
| site3 seed 50 (dev): b_hash32 | 95% | 100% | 90% | 100% | 100% | 100% | **98%** | 100% | 46% | 5.78 | 1 |
| site3 seed 50 (dev): ab | 95% | 100% | 90% | 100% | 100% | 100% | **98%** | 100% | 50% | 4.86 | 2 |
| site3 seed 50 (dev): c_fine256 | 95% | 90% | 90% | 100% | 100% | 100% | **96%** | 100% | 89% | 0.56 | 2 |
| site3 seed 50 (dev): d_fine_clicks | 95% | 90% | 90% | 100% | 100% | 100% | **96%** | 100% | 85% | 0.67 | 2 |
| C varied seed 48: shipped | 80% | 100% | 80% | 80% | 90% | 90% | **87%** | 87% | 92% | 0.42 | 3 |
| C varied seed 48: a_patches | 75% | 95% | 75% | 80% | 90% | 90% | **84%** | 87% | 92% | 0.36 | 4 |
| C varied seed 48: b_hash32 | 80% | 100% | 80% | 80% | 90% | 90% | **87%** | 87% | 92% | 0.42 | 3 |
| C varied seed 48: ab | 75% | 95% | 75% | 80% | 90% | 90% | **84%** | 87% | 92% | 0.36 | 4 |
| C varied seed 48: c_fine256 | 75% | 90% | 75% | 80% | 90% | 90% | **83%** | 87% | 92% | 0.36 | 4 |
| C varied seed 48: d_fine_clicks | 75% | 100% | 75% | 80% | 90% | 90% | **85%** | 87% | 92% | 0.36 | 3 |
| site2 harsh dynamic: shipped | 95% | 100% | 100% | 95% | 35% | 100% | **88%** | 77% | 77% | 0.64 | 2 |
| site2 harsh dynamic: a_patches | 95% | 100% | 100% | 95% | 30% | 100% | **87%** | 75% | 95% | 0.06 | 2 |
| site2 harsh dynamic: b_hash32 | 95% | 100% | 100% | 95% | 30% | 100% | **87%** | 75% | 81% | 0.56 | 2 |
| site2 harsh dynamic: ab | 95% | 100% | 100% | 95% | 30% | 100% | **87%** | 75% | 95% | 0.06 | 2 |
| site2 harsh dynamic: c_fine256 | 95% | 100% | 100% | 95% | 30% | 100% | **87%** | 75% | 95% | 0.11 | 2 |
| site2 harsh dynamic: d_fine_clicks | 95% | 100% | 100% | 95% | 35% | 100% | **88%** | 77% | 78% | 0.47 | 2 |

## Variant minus shipped (95% intervals)

* site3 seed 50 (dev), a_patches: hard-case recall +0.0 points (0 to 0); false alarms -0.92 per 100 steps (-1.25 to -0.61)
* site3 seed 50 (dev), b_hash32: hard-case recall +0.0 points (0 to 0); false alarms +0.00 per 100 steps (0.00 to 0.00)
* site3 seed 50 (dev), ab: hard-case recall +0.0 points (0 to 0); false alarms -0.92 per 100 steps (-1.25 to -0.61)
* site3 seed 50 (dev), c_fine256: hard-case recall +0.0 points (0 to 0); false alarms -5.22 per 100 steps (-5.81 to -4.64)
* site3 seed 50 (dev), d_fine_clicks: hard-case recall +0.0 points (0 to 0); false alarms -5.11 per 100 steps (-5.69 to -4.55)
* C varied seed 48, a_patches: hard-case recall +0.0 points (0 to 0); false alarms -0.06 per 100 steps (-0.14 to 0.00)
* C varied seed 48, b_hash32: hard-case recall +0.0 points (0 to 0); false alarms +0.00 per 100 steps (0.00 to 0.00)
* C varied seed 48, ab: hard-case recall +0.0 points (0 to 0); false alarms -0.06 per 100 steps (-0.14 to 0.00)
* C varied seed 48, c_fine256: hard-case recall +0.0 points (0 to 0); false alarms -0.06 per 100 steps (-0.14 to 0.00)
* C varied seed 48, d_fine_clicks: hard-case recall +0.0 points (0 to 0); false alarms -0.06 per 100 steps (-0.14 to 0.00)
* site2 harsh dynamic, a_patches: hard-case recall -1.7 points (-6 to 0); false alarms -0.58 per 100 steps (-0.83 to -0.36)
* site2 harsh dynamic, b_hash32: hard-case recall -1.7 points (-6 to 0); false alarms -0.08 per 100 steps (-0.25 to 0.11)
* site2 harsh dynamic, ab: hard-case recall -1.7 points (-6 to 0); false alarms -0.58 per 100 steps (-0.83 to -0.36)
* site2 harsh dynamic, c_fine256: hard-case recall -1.7 points (-6 to 0); false alarms -0.53 per 100 steps (-0.78 to -0.31)
* site2 harsh dynamic, d_fine_clicks: hard-case recall +0.0 points (0 to 0); false alarms -0.17 per 100 steps (-0.31 to -0.06)
