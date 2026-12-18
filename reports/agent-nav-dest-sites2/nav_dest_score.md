# Address-bar destinations, setting nav_dest (run 62)

## site2 harsh dynamic

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | paths |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 30% | 100% | 95% | 100% | 95% | **87%** | 95% | 0.11 | 2 | 0 |
| default + nav_dest | 100% | 30% | 100% | 95% | 100% | 95% | **87%** | 95% | 0.11 | 2 | 1 |

* nav_dest minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* sessions gained {}, lost {}

## site3 seed 51

| Detector | blocking_modal | bounce_back | busy_but_stuck | dead_button | infinite_spinner | silent_fail_toast | All | Precision | False alarms /100 steps | Median delay | paths |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 100% | 85% | 100% | 95% | **97%** | 95% | 0.42 | 2 | 0 |
| default + nav_dest | 100% | 100% | 100% | 85% | 100% | 95% | **97%** | 95% | 0.42 | 2 | 1 |

* nav_dest minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* sessions gained {}, lost {}

## real app persistent seed 48

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | paths |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 80% | 100% | 75% | 100% | 100% | 100% | **92%** | 94% | 0.22 | 3 | 0 |
| default + nav_dest | 90% | 100% | 80% | 100% | 100% | 100% | **95%** | 93% | 0.25 | 2 | 5 |

* nav_dest minus default, 95%: all-fault recall 0 to 6 points; false alarms 0.00 to 0.08 per 100 steps
* sessions gained {'blocking_modal': 2, 'dead_clicks': 1}, lost {}

