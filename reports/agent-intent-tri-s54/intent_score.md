# Optional intent input, rule I1 (run 53): real app persistent + paraphrased intents, seed 54

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 90% | 100% | 50% | 100% | 100% | 100% | **90%** | 92% | 0.31 | 3 | None |
| default + I1 | 90% | 100% | 50% | 100% | 100% | 100% | **90%** | 92% | 0.31 | 3 | 6 |
| default + I1, intents removed | 90% | 100% | 50% | 100% | 100% | 100% | **90%** | 92% | 0.31 | 3 | None |
| default + I1, first 3 words | 90% | 100% | 55% | 100% | 100% | 100% | **91%** | 92% | 0.31 | 3 | 6 |
| default + I1, word overlap | 100% | 100% | 75% | 100% | 100% | 100% | **96%** | 92% | 0.33 | 3 | 6 |
| default + I1, word overlap or letter groups | 100% | 100% | 75% | 100% | 100% | 100% | **96%** | 92% | 0.36 | 3 | 6 |

* I1 minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dead clicks: +0 points (0 sessions gained, 0 lost)
* sanity, intents removed == default: True
