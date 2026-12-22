# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Datasette 56

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 11 | 0 |
| unknown_typ | 95% | 100% | 60% | 100% | 100% | 100% | **92%** | 91% | 0.14 | 2 | 11 | 0 |

* unknown_typ minus default, 95%: all-fault recall 0 to 6 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette 57

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 11 | 0 |
| unknown_typ | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 93% | 0.39 | 2 | 11 | 0 |

* unknown_typ minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette 58

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 92% | 0.14 | 3 | 11 | 0 |
| unknown_typ | 100% | 100% | 65% | 100% | 100% | 100% | **94%** | 91% | 0.14 | 2 | 11 | 0 |

* unknown_typ minus default, 95%: all-fault recall 0 to 2 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette 100

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 90% | 100% | 55% | 100% | 100% | 100% | **91%** | 89% | 0.36 | 3 | 11 | 0 |
| unknown_typ | 90% | 100% | 70% | 100% | 100% | 100% | **93%** | 89% | 0.36 | 2 | 11 | 0 |

* unknown_typ minus default, 95%: all-fault recall 0 to 6 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette 101

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 80% | 100% | 45% | 100% | 100% | 100% | **88%** | 92% | 0.36 | 3 | 11 | 0 |
| unknown_typ | 80% | 100% | 50% | 100% | 100% | 100% | **88%** | 91% | 0.36 | 2 | 11 | 0 |

* unknown_typ minus default, 95%: all-fault recall 0 to 2 points; false alarms 0.00 to 0.00 per 100 steps

