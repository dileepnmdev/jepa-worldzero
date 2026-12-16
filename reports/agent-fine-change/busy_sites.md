# Rule 1 on small in-place changes (run 45)

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 harsh dynamic: shipped | 95% | 100% | 100% | 95% | 35% | 100% | **88%** | 77% | 77% | 0.64 | 2 |
| site2 harsh dynamic: a_patches | 95% | 100% | 100% | 95% | 30% | 100% | **87%** | 75% | 95% | 0.06 | 2 |
| site2 harsh dynamic: b_hash32 | 95% | 100% | 100% | 95% | 30% | 100% | **87%** | 75% | 81% | 0.56 | 2 |
| site2 harsh dynamic: ab | 95% | 100% | 100% | 95% | 30% | 100% | **87%** | 75% | 95% | 0.06 | 2 |
| site2 harsh dynamic: c_fine256 | 95% | 100% | 100% | 95% | 30% | 100% | **87%** | 75% | 95% | 0.11 | 2 |
| site2 mild dynamic: shipped | 90% | 100% | 100% | 95% | 65% | 100% | **92%** | 87% | 93% | 0.19 | 2 |
| site2 mild dynamic: a_patches | 90% | 100% | 100% | 95% | 65% | 100% | **92%** | 87% | 93% | 0.11 | 2 |
| site2 mild dynamic: b_hash32 | 90% | 100% | 100% | 95% | 65% | 100% | **92%** | 87% | 93% | 0.17 | 2 |
| site2 mild dynamic: ab | 90% | 100% | 100% | 95% | 65% | 100% | **92%** | 87% | 93% | 0.11 | 2 |
| site2 mild dynamic: c_fine256 | 90% | 100% | 100% | 95% | 65% | 100% | **92%** | 87% | 93% | 0.14 | 2 |
| E look-alikes: shipped | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 85% | 1.22 | 2 |
| E look-alikes: a_patches | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 86% | 1.14 | 2 |
| E look-alikes: b_hash32 | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 85% | 1.14 | 2 |
| E look-alikes: ab | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 86% | 1.14 | 2 |
| E look-alikes: c_fine256 | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 86% | 1.08 | 2 |
| site2 look-alikes: shipped | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 96% | 0.03 | 2 |
| site2 look-alikes: a_patches | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 98% | 0.03 | 2 |
| site2 look-alikes: b_hash32 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 97% | 0.03 | 2 |
| site2 look-alikes: ab | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 98% | 0.03 | 2 |
| site2 look-alikes: c_fine256 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 98% | 0.03 | 2 |

## Variant minus shipped (95% intervals)

* site2 harsh dynamic, a_patches: hard-case recall -1.7 points (-6 to 0); false alarms -0.58 per 100 steps (-0.83 to -0.36)
* site2 harsh dynamic, b_hash32: hard-case recall -1.7 points (-6 to 0); false alarms -0.08 per 100 steps (-0.25 to 0.11)
* site2 harsh dynamic, ab: hard-case recall -1.7 points (-6 to 0); false alarms -0.58 per 100 steps (-0.83 to -0.36)
* site2 harsh dynamic, c_fine256: hard-case recall -1.7 points (-6 to 0); false alarms -0.53 per 100 steps (-0.78 to -0.31)
* site2 mild dynamic, a_patches: hard-case recall +0.0 points (0 to 0); false alarms -0.08 per 100 steps (-0.19 to 0.00)
* site2 mild dynamic, b_hash32: hard-case recall +0.0 points (0 to 0); false alarms -0.03 per 100 steps (-0.14 to 0.06)
* site2 mild dynamic, ab: hard-case recall +0.0 points (0 to 0); false alarms -0.08 per 100 steps (-0.19 to 0.00)
* site2 mild dynamic, c_fine256: hard-case recall +0.0 points (0 to 0); false alarms -0.06 per 100 steps (-0.14 to 0.00)
* E look-alikes, a_patches: hard-case recall +0.0 points (0 to 0); false alarms -0.08 per 100 steps (-0.19 to 0.00)
* E look-alikes, b_hash32: hard-case recall +0.0 points (0 to 0); false alarms -0.08 per 100 steps (-0.19 to 0.00)
* E look-alikes, ab: hard-case recall +0.0 points (0 to 0); false alarms -0.08 per 100 steps (-0.19 to 0.00)
* E look-alikes, c_fine256: hard-case recall +0.0 points (0 to 0); false alarms -0.14 per 100 steps (-0.28 to -0.03)
* site2 look-alikes, a_patches: hard-case recall +0.0 points (0 to 0); false alarms +0.00 per 100 steps (0.00 to 0.00)
* site2 look-alikes, b_hash32: hard-case recall +0.0 points (0 to 0); false alarms +0.00 per 100 steps (0.00 to 0.00)
* site2 look-alikes, ab: hard-case recall +0.0 points (0 to 0); false alarms +0.00 per 100 steps (0.00 to 0.00)
* site2 look-alikes, c_fine256: hard-case recall +0.0 points (0 to 0); false alarms +0.00 per 100 steps (0.00 to 0.00)
