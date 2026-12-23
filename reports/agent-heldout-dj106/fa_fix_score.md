# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Django 106

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| run111 | 96% | 100% | 71% | 96% | 100% | **92%** | 98% | 0.06 | 1 | 7 | 0 |
| default | 100% | 100% | 71% | 96% | 100% | **93%** | 98% | 0.06 | 1 | 7 | 0 |

* default minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

