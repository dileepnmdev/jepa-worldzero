# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Django 73

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 79% | 100% | 95% | **95%** | 98% | 0.08 | 2 | 7 | 0 |
| selfcheck_buttons | 100% | 100% | 79% | 100% | 95% | **95%** | 98% | 0.08 | 2 | 7 | 0 |

* selfcheck_buttons minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Django 74

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 75% | 100% | 100% | **95%** | 98% | 0.19 | 2 | 7 | 0 |
| selfcheck_buttons | 100% | 100% | 75% | 100% | 100% | **95%** | 98% | 0.19 | 2 | 7 | 0 |

* selfcheck_buttons minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Django 75

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 92% | 100% | 83% | 100% | 100% | **95%** | 98% | 0.08 | 2 | 7 | 0 |
| selfcheck_buttons | 92% | 100% | 83% | 100% | 100% | **95%** | 98% | 0.08 | 2 | 7 | 0 |

* selfcheck_buttons minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

