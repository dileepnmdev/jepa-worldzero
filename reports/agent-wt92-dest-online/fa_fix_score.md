# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Wagtail seed 92 (interleaved)

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 96% | 92% | 100% | 100% | **97%** | 71% | 1.53 | 1 | 6 | 0 |
| dest_online | 96% | 96% | 88% | 100% | 100% | **96%** | 95% | 0.14 | 3 | 6 | 0 |

* dest_online minus default, 95%: all-fault recall -2 to 0 points; false alarms -1.83 to -1.00 per 100 steps

