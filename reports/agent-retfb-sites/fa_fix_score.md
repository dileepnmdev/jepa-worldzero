# False-alarm fixes dest_consistent and repeat_learned (run 67)

## C

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 90% | 100% | 95% | 100% | 100% | **98%** | 99% | 0.03 | 2 | 15 | 0 |
| return_fallback | 100% | 90% | 100% | 95% | 100% | 100% | **98%** | 99% | 0.03 | 2 | 15 | 0 |

* return_fallback minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## site2 hard

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 95% | 100% | 95% | 100% | 100% | **98%** | 98% | 0.08 | 2 | 13 | 0 |
| return_fallback | 100% | 95% | 100% | 95% | 100% | 100% | **98%** | 98% | 0.08 | 2 | 13 | 0 |

* return_fallback minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## C varied seed 48

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 95% | 90% | 95% | 85% | 75% | 80% | **87%** | 93% | 0.36 | 3 | 15 | 0 |
| return_fallback | 95% | 90% | 95% | 85% | 75% | 80% | **87%** | 93% | 0.36 | 3 | 15 | 0 |

* return_fallback minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## site2 harsh dynamic

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 30% | 100% | 95% | 100% | 95% | **87%** | 96% | 0.06 | 2 | 13 | 0 |
| return_fallback | 100% | 30% | 100% | 95% | 100% | 95% | **87%** | 96% | 0.06 | 2 | 13 | 0 |

* return_fallback minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## site3 seed 51

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 100% | 85% | 100% | 95% | **97%** | 94% | 0.42 | 2 | 38 | 0 |
| return_fallback | 100% | 100% | 100% | 85% | 100% | 95% | **97%** | 94% | 0.42 | 2 | 38 | 0 |

* return_fallback minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

