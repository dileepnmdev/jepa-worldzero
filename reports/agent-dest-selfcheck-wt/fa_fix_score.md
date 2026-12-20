# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Wagtail 92

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 96% | 92% | 100% | 100% | **97%** | 71% | 1.53 | 1 | 6 | 0 |
| dest_selfcheck | 96% | 96% | 83% | 100% | 100% | **95%** | 100% | 0.03 | 3 | 0 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall -4 to 0 points; false alarms -1.97 to -1.06 per 100 steps

## Wagtail 93

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 92% | 88% | 100% | 100% | **96%** | 63% | 2.78 | 2 | 6 | 0 |
| dest_selfcheck | 96% | 92% | 88% | 100% | 100% | **95%** | 99% | 0.06 | 3 | 0 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall -2 to 0 points; false alarms -3.28 to -2.14 per 100 steps

## Wagtail 91 (normal first)

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 92% | 100% | 83% | 100% | 100% | **95%** | 47% | 0.83 | 1 | 6 | 0 |
| dest_selfcheck | 92% | 100% | 83% | 100% | 100% | **95%** | 47% | 0.83 | 1 | 6 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

