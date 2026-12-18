# Address-bar destinations, setting nav_dest (run 62)

## intents, goal-done labels, seed 58 (fresh)

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | paths |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 91% | 0.14 | 3 | 0 |
| default + nav_dest | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 90% | 0.14 | 2 | 5 |

* nav_dest minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* sessions gained {}, lost {}

