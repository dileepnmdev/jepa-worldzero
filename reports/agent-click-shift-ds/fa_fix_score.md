# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Datasette seed 56

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 11 | 0 |
| click_shift | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 11 | 0 |

* click_shift minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette seed 57

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 11 | 0 |
| click_shift | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 11 | 0 |

* click_shift minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette seed 58

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 92% | 0.14 | 3 | 11 | 0 |
| click_shift | 100% | 100% | 70% | 100% | 100% | 100% | **95%** | 92% | 0.14 | 2 | 11 | 0 |

* click_shift minus default, 95%: all-fault recall 0 to 4 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette seed 86 (patient)

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 95% | 95% | 70% | 100% | 100% | 100% | **93%** | 92% | 0.19 | 3 | 11 | 0 |
| click_shift | 95% | 95% | 70% | 100% | 100% | 100% | **93%** | 92% | 0.19 | 3 | 11 | 0 |

* click_shift minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

