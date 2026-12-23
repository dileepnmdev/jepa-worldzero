# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Wagtail 92

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 96% | 83% | 100% | 100% | **96%** | 100% | 0.03 | 3 | 0 | 0 |
| gate_on_all | 100% | 96% | 88% | 100% | 100% | **97%** | 92% | 0.39 | 1 | 6 | 0 |

* gate_on_all minus default, 95%: all-fault recall 0 to 2 points; false alarms 0.14 to 0.64 per 100 steps

## Wagtail 93

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 88% | 100% | 100% | **98%** | 99% | 0.03 | 3 | 0 | 0 |
| gate_on_all | 100% | 96% | 88% | 100% | 100% | **97%** | 96% | 0.31 | 2 | 6 | 0 |

* gate_on_all minus default, 95%: all-fault recall -2 to 0 points; false alarms 0.08 to 0.53 per 100 steps

## Wagtail 102

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 71% | 100% | 100% | **94%** | 99% | 0.08 | 3 | 0 | 0 |
| gate_on_all | 100% | 100% | 79% | 100% | 100% | **96%** | 94% | 0.33 | 2 | 6 | 0 |

* gate_on_all minus default, 95%: all-fault recall 0 to 4 points; false alarms 0.06 to 0.50 per 100 steps

