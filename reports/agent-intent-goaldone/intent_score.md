# Optional intent input, rule I1 (run 53): real app persistent + noisy intents, goal-done labels, seed 56

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 91% | 0.14 | 3 | None |
| default + I1 | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 91% | 0.14 | 3 | 6 |
| default + I1, intents removed | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 91% | 0.14 | 3 | None |
| default + I1, first 3 words | 80% | 100% | 65% | 100% | 100% | 100% | **91%** | 92% | 0.14 | 3 | 6 |
| default + I1, word overlap | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 8 |
| default + I1, word overlap or letter groups | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 8 |

* I1 minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dead clicks: +0 points (0 sessions gained, 0 lost)
* sanity, intents removed == default: True
