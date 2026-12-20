# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Wagtail seed 90

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 96% | 96% | 100% | 100% | **98%** | 55% | 0.08 | 1 | 6 | 0 |
| dest_online | 92% | 96% | 92% | 96% | 96% | **94%** | 96% | 0.11 | 3 | 6 | 0 |

* dest_online minus default, 95%: all-fault recall -8 to -1 points; false alarms 0.00 to 0.08 per 100 steps

