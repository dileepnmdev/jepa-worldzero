# False-alarm fixes dest_consistent and repeat_learned (run 67)

## C

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 90% | 100% | 95% | 100% | 100% | **98%** | 99% | 0.03 | 2 | 15 | 0 |
| dest_consistent | 100% | 90% | 100% | 95% | 100% | 100% | **98%** | 99% | 0.03 | 2 | 15 | 0 |
| repeat_learned | 100% | 90% | 100% | 95% | 100% | 100% | **98%** | 99% | 0.03 | 2 | 15 | 0 |
| both | 100% | 90% | 100% | 95% | 100% | 100% | **98%** | 99% | 0.03 | 2 | 15 | 0 |

* dest_consistent minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* repeat_learned minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* both minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* exempt keys (repeat_learned): none

## site2 hard

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 95% | 100% | 95% | 100% | 100% | **98%** | 98% | 0.08 | 2 | 13 | 0 |
| dest_consistent | 100% | 95% | 100% | 95% | 100% | 100% | **98%** | 98% | 0.08 | 2 | 13 | 0 |
| repeat_learned | 100% | 95% | 100% | 95% | 100% | 100% | **98%** | 98% | 0.08 | 2 | 13 | 0 |
| both | 100% | 95% | 100% | 95% | 100% | 100% | **98%** | 98% | 0.08 | 2 | 13 | 0 |

* dest_consistent minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* repeat_learned minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* both minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* exempt keys (repeat_learned): none

## C varied seed 48

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 90% | 90% | 90% | 75% | 75% | 80% | **83%** | 92% | 0.36 | 4 | 15 | 0 |
| dest_consistent | 90% | 90% | 90% | 75% | 75% | 80% | **83%** | 92% | 0.36 | 4 | 15 | 0 |
| repeat_learned | 90% | 90% | 90% | 75% | 75% | 80% | **83%** | 92% | 0.36 | 4 | 15 | 0 |
| both | 90% | 90% | 90% | 75% | 75% | 80% | **83%** | 92% | 0.36 | 4 | 15 | 0 |

* dest_consistent minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* repeat_learned minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* both minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* exempt keys (repeat_learned): none

## site2 harsh dynamic

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 30% | 100% | 95% | 100% | 95% | **87%** | 95% | 0.11 | 2 | 13 | 0 |
| dest_consistent | 100% | 30% | 100% | 95% | 100% | 95% | **87%** | 95% | 0.11 | 2 | 13 | 0 |
| repeat_learned | 100% | 30% | 100% | 95% | 100% | 95% | **87%** | 95% | 0.11 | 2 | 13 | 0 |
| both | 100% | 30% | 100% | 95% | 100% | 95% | **87%** | 95% | 0.11 | 2 | 13 | 0 |

* dest_consistent minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* repeat_learned minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* both minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* exempt keys (repeat_learned): none

## site3 seed 51

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 100% | 85% | 100% | 95% | **97%** | 95% | 0.42 | 2 | 38 | 0 |
| dest_consistent | 100% | 100% | 100% | 85% | 100% | 95% | **97%** | 95% | 0.42 | 2 | 35 | 0 |
| repeat_learned | 100% | 100% | 100% | 85% | 100% | 95% | **97%** | 95% | 0.42 | 2 | 38 | 2 |
| both | 100% | 100% | 100% | 85% | 100% | 95% | **97%** | 95% | 0.42 | 2 | 35 | 2 |

* dest_consistent minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* repeat_learned minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* both minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* exempt keys (repeat_learned): ('click', '#add-1', None), ('click', '#add-2', None)

