# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Django 81 (patient agent)

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 92% | 96% | 75% | 100% | 100% | **92%** | 98% | 0.11 | 3 | 7 | 0 |
| pause_grace | 83% | 92% | 71% | 100% | 100% | **89%** | 98% | 0.08 | 3 | 7 | 0 |

* pause_grace minus default, 95%: all-fault recall -7 to -1 points; false alarms -0.08 to 0.00 per 100 steps

