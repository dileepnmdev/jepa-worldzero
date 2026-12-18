# Optional intent input, rule I1 (run 53): real app persistent + intents, goal-done labels, seed 57

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 95% | 100% | 75% | 100% | 100% | 100% | **95%** | 94% | 0.39 | 3 | None |
| default + I1 | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.42 | 3 | 6 |
| default + I1, intents removed | 95% | 100% | 75% | 100% | 100% | 100% | **95%** | 94% | 0.39 | 3 | None |
| default + I1, first 3 words | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.42 | 3 | 6 |
| default + I1, word overlap | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 8 |
| default + I1, word overlap or letter groups | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 8 |

* I1 minus default, 95%: all-fault recall 0 to 4 points; false alarms 0.00 to 0.08 per 100 steps
* dead clicks: +5 points (1 sessions gained, 0 lost)
* sanity, intents removed == default: True
