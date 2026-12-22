# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Datasette 105

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| run111 | 100% | 95% | 60% | 100% | 100% | 100% | **92%** | 88% | 0.47 | 3 | 11 | 0 |
| default | 100% | 95% | 70% | 100% | 100% | 100% | **94%** | 91% | 0.36 | 2 | 11 | 0 |

* default minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

