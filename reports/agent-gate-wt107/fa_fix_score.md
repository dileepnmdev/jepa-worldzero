# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Wagtail 107

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 92% | 88% | 100% | 100% | **96%** | 57% | 2.47 | 1 | 6 | 0 |
| dest_gate | 100% | 92% | 88% | 100% | 100% | **96%** | 99% | 0.00 | 2 | 6 | 0 |
| dest_gate_on | 100% | 92% | 88% | 100% | 100% | **96%** | 99% | 0.00 | 2 | 6 | 0 |

* dest_gate minus default, 95%: all-fault recall 0 to 0 points; false alarms -2.92 to -2.00 per 100 steps
* dest_gate_on minus default, 95%: all-fault recall 0 to 0 points; false alarms -2.92 to -2.00 per 100 steps

