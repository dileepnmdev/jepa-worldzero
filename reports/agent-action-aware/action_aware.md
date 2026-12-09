# Action-aware rules: chosen on site A, tested once on site B

Selection on site A: highest hard-case recall with false alarms <= plain screen-hash on A (0.75 per 100 steps). 57 candidates, 45 within the limit. Chosen: aware Q2 neutral n=2 + button global (on A: hard 53% vs 30%, false alarms 0.67 vs 0.75).

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Site B (30/trap): screen-hash | 83% | 100% | 63% | 67% | 60% | 93% | **78%** | 73% | 81% | 0.86 | 1 |
| Site B (30/trap): run-9 combination (screen-hash + per-button) | 90% | 100% | 90% | 90% | 70% | 97% | **89%** | 86% | 76% | 1.61 | 1 |
| Site B (30/trap): chosen on A: aware Q2 neutral n=2 + button global | 77% | 97% | 73% | 73% | 40% | 97% | **76%** | 70% | 79% | 1.22 | 1 |

## 95% intervals, chosen minus screen-hash on B (2,000 bootstrap resamples of sessions)

* Hard-case recall: screen-hash 64% to 82%, chosen 60% to 79%, difference -14% to 8% points
* False alarms per 100 steps: screen-hash 0.58 to 1.14, chosen 0.92 to 1.56, difference 0.03 to 0.72

## Held-out traps (columns = the three new traps; 'Hard 3' = all three)

| Detector | wrong_page | form_clears | progress_forever | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|
| Site B held-out traps: screen-hash | 73% | 70% | 50% | **64%** | 64% | 75% | 0.86 | 2 |
| Site B held-out traps: run-9 combination (screen-hash + per-button) | 80% | 80% | 73% | **78%** | 78% | 69% | 1.61 | 2 |
| Site B held-out traps: chosen on A: aware Q2 neutral n=2 + button global | 43% | 67% | 57% | **56%** | 56% | 71% | 1.22 | 2 |

## Hash variants on site B (uses B's test data; for orientation only, not for choosing)

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| plain n=3 + button none | 83% | 100% | 63% | 67% | 60% | 93% | **78%** | 73% | 81% | 0.86 | 1 |
| plain n=3 + button global | 90% | 100% | 90% | 90% | 70% | 97% | **89%** | 86% | 76% | 1.61 | 1 |
| plain n=3 + button per-page | 90% | 100% | 90% | 90% | 70% | 97% | **89%** | 86% | 77% | 1.56 | 1 |
| aware Q1 neutral n=2 + button none | 93% | 100% | 83% | 83% | 77% | 100% | **89%** | 87% | 60% | 2.67 | 1 |
| aware Q1 neutral n=3 + button none | 73% | 97% | 53% | 63% | 43% | 83% | **69%** | 63% | 84% | 0.61 | 1 |
| aware Q1 neutral n=4 + button none | 27% | 97% | 30% | 33% | 27% | 63% | **46%** | 41% | 98% | 0.03 | 1 |
| aware Q1 break n=2 + button none | 90% | 97% | 80% | 83% | 77% | 100% | **88%** | 87% | 61% | 2.64 | 1 |
| aware Q1 break n=3 + button none | 63% | 90% | 53% | 53% | 43% | 80% | **64%** | 59% | 85% | 0.56 | 2 |
| aware Q1 break n=4 + button none | 20% | 73% | 27% | 23% | 23% | 50% | **36%** | 32% | 97% | 0.03 | 2 |
| aware Q2 neutral n=2 + button none | 60% | 93% | 33% | 40% | 20% | 90% | **56%** | 50% | 83% | 0.36 | 1 |
| aware Q2 neutral n=3 + button none | 17% | 90% | 17% | 20% | 7% | 67% | **36%** | 31% | 96% | 0.06 | 1 |
| aware Q2 neutral n=4 + button none | 3% | 53% | 3% | 7% | 7% | 37% | **18%** | 17% | 94% | 0.00 | 1 |
| aware Q2 break n=2 + button none | 43% | 80% | 27% | 33% | 17% | 83% | **47%** | 44% | 83% | 0.31 | 2 |
| aware Q2 break n=3 + button none | 10% | 27% | 0% | 10% | 7% | 50% | **17%** | 22% | 89% | 0.06 | 2 |
| aware Q2 break n=4 + button none | 0% | 7% | 0% | 3% | 0% | 23% | **6%** | 9% | 77% | 0.00 | 6 |
| aware Q3 neutral n=2 + button none | 30% | 90% | 17% | 17% | 17% | 90% | **43%** | 41% | 86% | 0.25 | 1 |
| aware Q3 neutral n=3 + button none | 7% | 73% | 13% | 7% | 3% | 67% | **28%** | 26% | 95% | 0.03 | 1 |
| aware Q3 neutral n=4 + button none | 0% | 37% | 3% | 3% | 3% | 37% | **14%** | 14% | 93% | 0.00 | 1 |
| aware Q3 break n=2 + button none | 17% | 67% | 10% | 7% | 13% | 83% | **33%** | 34% | 83% | 0.22 | 4 |
| aware Q3 break n=3 + button none | 0% | 10% | 0% | 3% | 3% | 50% | **11%** | 19% | 85% | 0.03 | 0 |
| aware Q3 break n=4 + button none | 0% | 0% | 0% | 0% | 0% | 23% | **4%** | 8% | 70% | 0.00 | 2 |

## All candidates on site A

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| plain n=3 + button none | 30% | 100% | 50% | 20% | 40% | 30% | **45%** | 30% | 82% | 0.75 | 1 |
| plain n=3 + button global | 60% | 100% | 90% | 70% | 50% | 70% | **73%** | 63% | 78% | 1.33 | 1 |
| plain n=3 + button per-page | 50% | 100% | 80% | 70% | 50% | 70% | **70%** | 63% | 77% | 1.25 | 1 |
| aware Q1 neutral n=2 + button none | 50% | 100% | 80% | 30% | 70% | 40% | **62%** | 47% | 61% | 1.67 | 2 |
| aware Q1 neutral n=2 + button global | 70% | 100% | 100% | 80% | 70% | 70% | **82%** | 73% | 62% | 2.33 | 1 |
| aware Q1 neutral n=2 + button per-page | 60% | 100% | 100% | 80% | 70% | 70% | **80%** | 73% | 61% | 2.25 | 1 |
| aware Q1 neutral n=3 + button none | 20% | 100% | 40% | 0% | 40% | 20% | **37%** | 20% | 90% | 0.33 | 2 |
| aware Q1 neutral n=3 + button global | 60% | 100% | 80% | 60% | 50% | 70% | **70%** | 60% | 79% | 1.00 | 2 |
| aware Q1 neutral n=3 + button per-page | 50% | 100% | 70% | 50% | 50% | 60% | **63%** | 53% | 77% | 0.92 | 2 |
| aware Q1 neutral n=4 + button none | 10% | 80% | 10% | 0% | 0% | 20% | **20%** | 7% | 100% | 0.00 | 2 |
| aware Q1 neutral n=4 + button global | 50% | 100% | 80% | 60% | 10% | 70% | **62%** | 47% | 80% | 0.67 | 3 |
| aware Q1 neutral n=4 + button per-page | 40% | 100% | 70% | 50% | 10% | 60% | **55%** | 40% | 77% | 0.58 | 2 |
| aware Q1 break n=2 + button none | 50% | 90% | 70% | 20% | 70% | 30% | **55%** | 40% | 59% | 1.50 | 2 |
| aware Q1 break n=2 + button global | 70% | 100% | 90% | 80% | 70% | 70% | **80%** | 73% | 62% | 2.17 | 2 |
| aware Q1 break n=2 + button per-page | 60% | 100% | 90% | 70% | 70% | 60% | **75%** | 67% | 60% | 2.08 | 2 |
| aware Q1 break n=3 + button none | 20% | 70% | 40% | 0% | 40% | 20% | **32%** | 20% | 89% | 0.33 | 2 |
| aware Q1 break n=3 + button global | 60% | 100% | 80% | 60% | 50% | 70% | **70%** | 60% | 79% | 1.00 | 2 |
| aware Q1 break n=3 + button per-page | 50% | 100% | 70% | 50% | 50% | 60% | **63%** | 53% | 77% | 0.92 | 2 |
| aware Q1 break n=4 + button none | 10% | 70% | 10% | 0% | 0% | 20% | **18%** | 7% | 100% | 0.00 | 4 |
| aware Q1 break n=4 + button global | 50% | 100% | 80% | 60% | 10% | 70% | **62%** | 47% | 80% | 0.67 | 4 |
| aware Q1 break n=4 + button per-page | 40% | 100% | 70% | 50% | 10% | 60% | **55%** | 40% | 77% | 0.58 | 3 |
| aware Q2 neutral n=2 + button none | 40% | 100% | 60% | 10% | 40% | 10% | **43%** | 20% | 100% | 0.00 | 2 |
| aware Q2 neutral n=2 + button global | 60% | 100% | 90% | 60% | 50% | 50% | **68%** | 53% | 82% | 0.67 | 2 |
| aware Q2 neutral n=2 + button per-page | 50% | 100% | 80% | 60% | 50% | 40% | **63%** | 50% | 81% | 0.58 | 1 |
| aware Q2 neutral n=3 + button none | 0% | 90% | 10% | 0% | 10% | 0% | **18%** | 3% | 100% | 0.00 | 2 |
| aware Q2 neutral n=3 + button global | 50% | 100% | 80% | 60% | 20% | 50% | **60%** | 43% | 79% | 0.67 | 3 |
| aware Q2 neutral n=3 + button per-page | 40% | 100% | 70% | 50% | 20% | 40% | **53%** | 37% | 76% | 0.58 | 2 |
| aware Q2 neutral n=4 + button none | 0% | 70% | 0% | 0% | 0% | 0% | **12%** | 0% | 100% | 0.00 | 1 |
| aware Q2 neutral n=4 + button global | 50% | 100% | 80% | 60% | 10% | 50% | **58%** | 40% | 78% | 0.67 | 3 |
| aware Q2 neutral n=4 + button per-page | 40% | 100% | 70% | 50% | 10% | 40% | **52%** | 33% | 76% | 0.58 | 2 |
| aware Q2 break n=2 + button none | 40% | 80% | 30% | 0% | 40% | 10% | **33%** | 17% | 100% | 0.00 | 4 |
| aware Q2 break n=2 + button global | 60% | 100% | 80% | 60% | 50% | 50% | **67%** | 53% | 82% | 0.67 | 2 |
| aware Q2 break n=2 + button per-page | 50% | 100% | 70% | 50% | 50% | 40% | **60%** | 47% | 81% | 0.58 | 2 |
| aware Q2 break n=3 + button none | 0% | 30% | 0% | 0% | 10% | 0% | **7%** | 3% | 100% | 0.00 | 3 |
| aware Q2 break n=3 + button global | 50% | 100% | 80% | 60% | 20% | 50% | **60%** | 43% | 80% | 0.67 | 3 |
| aware Q2 break n=3 + button per-page | 40% | 100% | 70% | 50% | 20% | 40% | **53%** | 37% | 77% | 0.58 | 3 |
| aware Q2 break n=4 + button none | 0% | 10% | 0% | 0% | 0% | 0% | **2%** | 0% | 100% | 0.00 | 6 |
| aware Q2 break n=4 + button global | 50% | 100% | 80% | 60% | 10% | 50% | **58%** | 40% | 79% | 0.67 | 4 |
| aware Q2 break n=4 + button per-page | 40% | 100% | 70% | 50% | 10% | 40% | **52%** | 33% | 76% | 0.58 | 3 |
| aware Q3 neutral n=2 + button none | 0% | 90% | 20% | 10% | 0% | 10% | **22%** | 7% | 100% | 0.00 | 3 |
| aware Q3 neutral n=2 + button global | 50% | 100% | 80% | 60% | 10% | 50% | **58%** | 40% | 78% | 0.67 | 3 |
| aware Q3 neutral n=2 + button per-page | 40% | 100% | 70% | 60% | 10% | 40% | **53%** | 37% | 76% | 0.58 | 2 |
| aware Q3 neutral n=3 + button none | 0% | 90% | 0% | 0% | 0% | 0% | **15%** | 0% | 100% | 0.00 | 1 |
| aware Q3 neutral n=3 + button global | 50% | 100% | 80% | 60% | 10% | 50% | **58%** | 40% | 78% | 0.67 | 3 |
| aware Q3 neutral n=3 + button per-page | 40% | 100% | 70% | 50% | 10% | 40% | **52%** | 33% | 76% | 0.58 | 2 |
| aware Q3 neutral n=4 + button none | 0% | 70% | 0% | 0% | 0% | 0% | **12%** | 0% | 100% | 0.00 | 1 |
| aware Q3 neutral n=4 + button global | 50% | 100% | 80% | 60% | 10% | 50% | **58%** | 40% | 78% | 0.67 | 3 |
| aware Q3 neutral n=4 + button per-page | 40% | 100% | 70% | 50% | 10% | 40% | **52%** | 33% | 76% | 0.58 | 2 |
| aware Q3 break n=2 + button none | 0% | 80% | 20% | 0% | 0% | 10% | **18%** | 3% | 100% | 0.00 | 6 |
| aware Q3 break n=2 + button global | 50% | 100% | 80% | 60% | 10% | 50% | **58%** | 40% | 79% | 0.67 | 3 |
| aware Q3 break n=2 + button per-page | 40% | 100% | 70% | 50% | 10% | 40% | **52%** | 33% | 77% | 0.58 | 3 |
| aware Q3 break n=3 + button none | 0% | 30% | 0% | 0% | 0% | 0% | **5%** | 0% | 100% | 0.00 | 6 |
| aware Q3 break n=3 + button global | 50% | 100% | 80% | 60% | 10% | 50% | **58%** | 40% | 79% | 0.67 | 4 |
| aware Q3 break n=3 + button per-page | 40% | 100% | 70% | 50% | 10% | 40% | **52%** | 33% | 76% | 0.58 | 3 |
| aware Q3 break n=4 + button none | 0% | 10% | 0% | 0% | 0% | 0% | **2%** | 0% | 100% | 0.00 | 6 |
| aware Q3 break n=4 + button global | 50% | 100% | 80% | 60% | 10% | 50% | **58%** | 40% | 79% | 0.67 | 4 |
| aware Q3 break n=4 + button per-page | 40% | 100% | 70% | 50% | 10% | 40% | **52%** | 33% | 76% | 0.58 | 3 |
