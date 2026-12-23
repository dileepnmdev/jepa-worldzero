# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Wagtail 92

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 96% | 83% | 100% | 100% | **96%** | 100% | 0.03 | 3 | 0 | 0 |
| typing_judged | 100% | 100% | 83% | 100% | 100% | **97%** | 100% | 0.03 | 3 | 0 | 0 |

* typing_judged minus default, 95%: all-fault recall 0 to 2 points; false alarms 0.00 to 0.00 per 100 steps

## Wagtail 93

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 92% | 88% | 100% | 100% | **95%** | 99% | 0.03 | 3 | 0 | 0 |
| typing_judged | 96% | 100% | 88% | 100% | 100% | **97%** | 99% | 0.03 | 3 | 0 | 0 |

* typing_judged minus default, 95%: all-fault recall 0 to 4 points; false alarms 0.00 to 0.00 per 100 steps

## Wagtail 102

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 71% | 100% | 100% | **94%** | 99% | 0.08 | 3 | 0 | 0 |
| typing_judged | 100% | 100% | 71% | 100% | 100% | **94%** | 99% | 0.08 | 3 | 0 | 0 |

* typing_judged minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

