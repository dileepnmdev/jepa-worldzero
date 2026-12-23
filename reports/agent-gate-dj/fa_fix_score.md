# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Django 73

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 83% | 100% | 95% | **96%** | 98% | 0.06 | 2 | 7 | 0 |
| dest_gate | 100% | 100% | 83% | 100% | 95% | **96%** | 98% | 0.06 | 2 | 7 | 0 |
| dest_gate_on | 100% | 100% | 83% | 100% | 95% | **96%** | 98% | 0.06 | 2 | 7 | 0 |

* dest_gate minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dest_gate_on minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Django 74

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 75% | 100% | 100% | **95%** | 99% | 0.17 | 2 | 7 | 0 |
| dest_gate | 100% | 100% | 75% | 100% | 100% | **95%** | 99% | 0.17 | 2 | 7 | 0 |
| dest_gate_on | 100% | 100% | 75% | 100% | 100% | **95%** | 99% | 0.17 | 2 | 7 | 0 |

* dest_gate minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dest_gate_on minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Django 75

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 92% | 100% | 83% | 100% | 100% | **95%** | 99% | 0.08 | 2 | 7 | 0 |
| dest_gate | 92% | 100% | 83% | 100% | 100% | **95%** | 99% | 0.08 | 2 | 7 | 0 |
| dest_gate_on | 92% | 100% | 83% | 100% | 100% | **95%** | 99% | 0.08 | 2 | 7 | 0 |

* dest_gate minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dest_gate_on minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Django 106

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 71% | 96% | 100% | **93%** | 98% | 0.06 | 1 | 7 | 0 |
| dest_gate | 100% | 100% | 71% | 96% | 100% | **93%** | 98% | 0.06 | 2 | 7 | 0 |
| dest_gate_on | 100% | 100% | 71% | 96% | 100% | **93%** | 98% | 0.06 | 2 | 7 | 0 |

* dest_gate minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dest_gate_on minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

