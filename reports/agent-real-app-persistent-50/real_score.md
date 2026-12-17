# Stuck detector on a real web app (Datasette, run 47)

| Detector | request_hangs | server_error | slow_then_error | dead_clicks | blocking_modal | bounce_back | All | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|
| default (run 45) | 100% | 100% | 100% | 80% | 85% | 100% | **94%** | 88% | 0.56 | 2 |
| run 44 (fine_cells off) | 100% | 100% | 100% | 85% | 100% | 100% | **98%** | 82% | 0.86 | 2 |
| default, rule 4 off | 100% | 100% | 100% | 75% | 75% | 100% | **92%** | 88% | 0.56 | 3 |

Sessions: {'warm_up': 30, 'normal_test': 90, 'trap_with_label': 120, 'trap_without_label': 0}

* default (run 45): rules at the first alarm of caught stuck periods: {'screen unchanged': 78, 'clicks did nothing': 33, 'clicks did not lead anywhere expected': 31, 'going back and forth': 2}
* run 44 (fine_cells off): rules at the first alarm of caught stuck periods: {'screen unchanged': 88, 'clicks did nothing': 30, 'clicks did not lead anywhere expected': 26, 'going back and forth': 1}
* default, rule 4 off: rules at the first alarm of caught stuck periods: {'screen unchanged': 84, 'clicks did nothing': 42, 'same action repeated': 2, 'going back and forth': 2}
