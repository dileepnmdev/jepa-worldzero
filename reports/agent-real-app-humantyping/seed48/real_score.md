# Stuck detector on a real web app (Datasette, run 47)

| Detector | request_hangs | server_error | slow_then_error | dead_clicks | blocking_modal | bounce_back | All | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|
| default (run 45) | 100% | 100% | 100% | 75% | 90% | 100% | **94%** | 94% | 0.22 | 3 |
| run 44 (fine_cells off) | 100% | 100% | 100% | 80% | 100% | 100% | **97%** | 82% | 0.69 | 2 |
| default, rule 4 off | 100% | 100% | 100% | 70% | 85% | 100% | **92%** | 94% | 0.22 | 3 |

Sessions: {'warm_up': 30, 'normal_test': 90, 'trap_with_label': 120, 'trap_without_label': 0}

* default (run 45): rules at the first alarm of caught stuck periods: {'screen unchanged': 75, 'clicks did not lead anywhere expected': 38, 'clicks did nothing': 35, 'going back and forth': 3}
* run 44 (fine_cells off): rules at the first alarm of caught stuck periods: {'screen unchanged': 88, 'clicks did not lead anywhere expected': 30, 'clicks did nothing': 26, 'going back and forth': 2}
* default, rule 4 off: rules at the first alarm of caught stuck periods: {'screen unchanged': 84, 'clicks did nothing': 43, 'same action repeated': 5, 'going back and forth': 3}
