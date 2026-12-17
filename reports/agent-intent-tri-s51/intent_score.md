# Optional intent input, rule I1 (run 53): real app persistent + intents, seed 51

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 95% | 100% | 60% | 100% | 100% | 100% | **92%** | 87% | 0.25 | 3 | None |
| default + I1 | 100% | 100% | 85% | 100% | 100% | 100% | **98%** | 87% | 0.25 | 3 | 8 |
| default + I1, intents removed | 95% | 100% | 60% | 100% | 100% | 100% | **92%** | 87% | 0.25 | 3 | None |
| default + I1, first 3 words | 100% | 100% | 85% | 100% | 100% | 100% | **98%** | 88% | 0.25 | 3 | 8 |
| default + I1, word overlap | 100% | 100% | 85% | 100% | 100% | 100% | **98%** | 88% | 0.25 | 3 | 8 |
| default + I1, word overlap or letter groups | 100% | 100% | 85% | 100% | 100% | 100% | **98%** | 88% | 0.25 | 3 | 8 |

* I1 minus default, 95%: all-fault recall 2 to 9 points; false alarms 0.00 to 0.00 per 100 steps
* dead clicks: +25 points (5 sessions gained, 0 lost)
* sanity, intents removed == default: True
