# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Datasette 57

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 93% | 0.17 | 2 | 11 | 0 |
| gate_clean | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 93% | 0.17 | 2 | 11 | 0 |

* gate_clean minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette 105

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 95% | 70% | 100% | 100% | 100% | **94%** | 91% | 0.36 | 2 | 11 | 0 |
| gate_clean | 100% | 95% | 70% | 100% | 100% | 100% | **94%** | 91% | 0.36 | 2 | 11 | 0 |

* gate_clean minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Django 106

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 71% | 96% | 100% | **93%** | 98% | 0.06 | 1 | 7 | 0 |
| gate_clean | 100% | 100% | 71% | 96% | 100% | **93%** | 98% | 0.06 | 1 | 7 | 0 |

* gate_clean minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

