# False-alarm fixes dest_consistent and repeat_learned (run 67)

## C

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 90% | 100% | 95% | 100% | 100% | **98%** | 99% | 0.03 | 2 | 15 | 0 |
| dest_confirm | 100% | 60% | 100% | 90% | 100% | 90% | **90%** | 99% | 0.00 | 2 | 15 | 0 |

* dest_confirm minus default, 95%: all-fault recall -12 to -3 points; false alarms -0.08 to 0.00 per 100 steps

## site2 hard

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 95% | 100% | 95% | 100% | 100% | **98%** | 98% | 0.08 | 2 | 13 | 0 |
| dest_confirm | 100% | 45% | 100% | 80% | 90% | 95% | **85%** | 99% | 0.06 | 3 | 13 | 0 |

* dest_confirm minus default, 95%: all-fault recall -20 to -8 points; false alarms -0.08 to 0.00 per 100 steps

## C varied seed 48

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 90% | 90% | 90% | 75% | 75% | 80% | **83%** | 92% | 0.36 | 4 | 15 | 0 |
| dest_confirm | 85% | 65% | 85% | 65% | 65% | 65% | **72%** | 92% | 0.33 | 4 | 15 | 0 |

* dest_confirm minus default, 95%: all-fault recall -18 to -7 points; false alarms -0.08 to 0.00 per 100 steps

## site2 harsh dynamic

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 30% | 100% | 95% | 100% | 95% | **87%** | 95% | 0.11 | 2 | 13 | 0 |
| dest_confirm | 100% | 30% | 100% | 95% | 85% | 95% | **84%** | 95% | 0.11 | 2 | 13 | 0 |

* dest_confirm minus default, 95%: all-fault recall -6 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## site3 seed 51

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 100% | 85% | 100% | 95% | **97%** | 95% | 0.42 | 2 | 38 | 0 |
| dest_confirm | 100% | 100% | 100% | 85% | 100% | 95% | **97%** | 95% | 0.39 | 2 | 38 | 0 |

* dest_confirm minus default, 95%: all-fault recall 0 to 0 points; false alarms -0.08 to 0.00 per 100 steps

