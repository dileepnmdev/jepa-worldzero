# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Wagtail seed 92 (interleaved)

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 96% | 92% | 100% | 100% | **97%** | 71% | 1.53 | 1 | 6 | 0 |
| dest_confirm | 96% | 96% | 88% | 100% | 100% | **96%** | 94% | 0.03 | 2 | 6 | 0 |

* dest_confirm minus default, 95%: all-fault recall -2 to 0 points; false alarms -1.97 to -1.06 per 100 steps

