# Address-bar destinations, setting nav_dest (run 62)

## noisy intents, goal-done labels, seed 56

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | paths |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 0 |
| default + nav_dest | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 91% | 0.17 | 3 | 5 |

* nav_dest minus default, 95%: all-fault recall 1 to 7 points; false alarms 0.00 to 0.08 per 100 steps
* sessions gained {'blocking_modal': 4}, lost {}

## intents, goal-done labels, seed 57

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | paths |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 0 |
| default + nav_dest | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 93% | 0.47 | 2 | 5 |

* nav_dest minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.19 per 100 steps
* sessions gained {}, lost {}

