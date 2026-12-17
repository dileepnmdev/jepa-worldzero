# Optional intent input, rule I1 (run 53): real app persistent + noisy intents, seed 52

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 90% | 65% | 100% | 100% | 100% | **92%** | 91% | 0.47 | 3 | None |
| default + I1 | 100% | 90% | 70% | 100% | 100% | 100% | **93%** | 91% | 0.47 | 3 | 6 |
| default + I1, intents removed | 100% | 90% | 65% | 100% | 100% | 100% | **92%** | 91% | 0.47 | 3 | None |
| default + I1, first 3 words | 100% | 90% | 75% | 100% | 100% | 100% | **94%** | 91% | 0.47 | 3 | 6 |
| default + I1, word overlap | 100% | 95% | 80% | 100% | 100% | 100% | **96%** | 91% | 0.47 | 3 | 6 |

* I1 minus default, 95%: all-fault recall 0 to 2 points; false alarms 0.00 to 0.00 per 100 steps
* dead clicks: +5 points (1 sessions gained, 0 lost)
* sanity, intents removed == default: True
