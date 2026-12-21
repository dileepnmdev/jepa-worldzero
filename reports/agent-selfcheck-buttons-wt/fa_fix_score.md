# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Wagtail 91

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 92% | 100% | 83% | 100% | 100% | **95%** | 47% | 0.83 | 1 | 6 | 0 |
| selfcheck_buttons | 92% | 100% | 83% | 100% | 96% | **94%** | 98% | 0.22 | 3 | 3 | 0 |

* selfcheck_buttons minus default, 95%: all-fault recall -3 to 0 points; false alarms -0.86 to -0.39 per 100 steps

## Wagtail 92

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 96% | 83% | 100% | 100% | **95%** | 100% | 0.03 | 3 | 0 | 0 |
| selfcheck_buttons | 96% | 96% | 83% | 100% | 100% | **95%** | 100% | 0.03 | 2 | 3 | 0 |

* selfcheck_buttons minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Wagtail 93

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 92% | 88% | 100% | 100% | **95%** | 99% | 0.06 | 3 | 0 | 0 |
| selfcheck_buttons | 100% | 92% | 88% | 100% | 100% | **96%** | 99% | 0.06 | 3 | 3 | 0 |

* selfcheck_buttons minus default, 95%: all-fault recall 0 to 2 points; false alarms 0.00 to 0.00 per 100 steps

## Wagtail 94

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 92% | 100% | 100% | 100% | **98%** | 65% | 2.58 | 2 | 6 | 0 |
| selfcheck_buttons | 96% | 88% | 100% | 100% | 100% | **97%** | 98% | 0.08 | 2 | 4 | 0 |

* selfcheck_buttons minus default, 95%: all-fault recall -2 to 0 points; false alarms -3.06 to -1.97 per 100 steps

