# Rule 1 on small in-place changes (run 45)

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C: shipped | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 99% | 0.08 | 2 |
| C: a_patches | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 99% | 0.03 | 2 |
| C: b_hash32 | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 99% | 0.08 | 2 |
| C: ab | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 99% | 0.03 | 2 |
| C: c_fine256 | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 99% | 0.03 | 2 |
| site2 hard: shipped | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 94% | 0.28 | 2 |
| site2 hard: a_patches | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 98% | 0.08 | 2 |
| site2 hard: b_hash32 | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 98% | 0.08 | 2 |
| site2 hard: ab | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 98% | 0.08 | 2 |
| site2 hard: c_fine256 | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 98% | 0.08 | 2 |
| B zoom r25: shipped | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 97% | 0.06 | 2 |
| B zoom r25: a_patches | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 97% | 0.03 | 2 |
| B zoom r25: b_hash32 | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 96% | 0.06 | 2 |
| B zoom r25: ab | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 97% | 0.03 | 2 |
| B zoom r25: c_fine256 | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 97% | 0.03 | 2 |
| C varied seed 48: shipped | 80% | 100% | 80% | 80% | 90% | 90% | **87%** | 87% | 92% | 0.42 | 3 |
| C varied seed 48: a_patches | 75% | 95% | 75% | 80% | 90% | 90% | **84%** | 87% | 92% | 0.36 | 4 |
| C varied seed 48: b_hash32 | 80% | 100% | 80% | 80% | 90% | 90% | **87%** | 87% | 92% | 0.42 | 3 |
| C varied seed 48: ab | 75% | 95% | 75% | 80% | 90% | 90% | **84%** | 87% | 92% | 0.36 | 4 |
| C varied seed 48: c_fine256 | 75% | 90% | 75% | 80% | 90% | 90% | **83%** | 87% | 92% | 0.36 | 4 |

## Variant minus shipped (95% intervals)

* C, a_patches: hard-case recall +0.0 points (0 to 0); false alarms -0.06 per 100 steps (-0.14 to 0.00)
* C, b_hash32: hard-case recall +0.0 points (0 to 0); false alarms +0.00 per 100 steps (0.00 to 0.00)
* C, ab: hard-case recall +0.0 points (0 to 0); false alarms -0.06 per 100 steps (-0.14 to 0.00)
* C, c_fine256: hard-case recall +0.0 points (0 to 0); false alarms -0.06 per 100 steps (-0.14 to 0.00)
* site2 hard, a_patches: hard-case recall +0.0 points (0 to 0); false alarms -0.19 per 100 steps (-0.36 to -0.08)
* site2 hard, b_hash32: hard-case recall +0.0 points (0 to 0); false alarms -0.19 per 100 steps (-0.36 to -0.08)
* site2 hard, ab: hard-case recall +0.0 points (0 to 0); false alarms -0.19 per 100 steps (-0.36 to -0.08)
* site2 hard, c_fine256: hard-case recall +0.0 points (0 to 0); false alarms -0.19 per 100 steps (-0.36 to -0.08)
* B zoom r25, a_patches: hard-case recall +0.0 points (0 to 0); false alarms -0.03 per 100 steps (-0.08 to 0.00)
* B zoom r25, b_hash32: hard-case recall +0.0 points (0 to 0); false alarms +0.00 per 100 steps (-0.08 to 0.08)
* B zoom r25, ab: hard-case recall +0.0 points (0 to 0); false alarms -0.03 per 100 steps (-0.08 to 0.00)
* B zoom r25, c_fine256: hard-case recall +0.0 points (0 to 0); false alarms -0.03 per 100 steps (-0.08 to 0.00)
* C varied seed 48, a_patches: hard-case recall +0.0 points (0 to 0); false alarms -0.06 per 100 steps (-0.14 to 0.00)
* C varied seed 48, b_hash32: hard-case recall +0.0 points (0 to 0); false alarms +0.00 per 100 steps (0.00 to 0.00)
* C varied seed 48, ab: hard-case recall +0.0 points (0 to 0); false alarms -0.06 per 100 steps (-0.14 to 0.00)
* C varied seed 48, c_fine256: hard-case recall +0.0 points (0 to 0); false alarms -0.06 per 100 steps (-0.14 to 0.00)
