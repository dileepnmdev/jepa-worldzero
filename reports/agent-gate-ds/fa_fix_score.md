# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Datasette 56

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 94% | 0.11 | 2 | 11 | 0 |
| dest_gate | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 94% | 0.11 | 2 | 11 | 0 |
| dest_gate_on | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 94% | 0.11 | 2 | 11 | 0 |

* dest_gate minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dest_gate_on minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette 57

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 93% | 0.17 | 2 | 11 | 0 |
| dest_gate | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 93% | 0.17 | 2 | 11 | 0 |
| dest_gate_on | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 93% | 0.17 | 2 | 11 | 0 |

* dest_gate minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dest_gate_on minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette 58

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 65% | 100% | 100% | 100% | **94%** | 93% | 0.14 | 2 | 11 | 0 |
| dest_gate | 100% | 100% | 65% | 100% | 100% | 100% | **94%** | 93% | 0.14 | 2 | 11 | 0 |
| dest_gate_on | 100% | 100% | 65% | 100% | 100% | 100% | **94%** | 93% | 0.14 | 2 | 11 | 0 |

* dest_gate minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dest_gate_on minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette 105

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 95% | 70% | 100% | 100% | 100% | **94%** | 91% | 0.36 | 2 | 11 | 0 |
| dest_gate | 100% | 95% | 70% | 100% | 100% | 100% | **94%** | 91% | 0.36 | 2 | 11 | 0 |
| dest_gate_on | 100% | 95% | 70% | 100% | 100% | 100% | **94%** | 91% | 0.36 | 2 | 11 | 0 |

* dest_gate minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dest_gate_on minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

