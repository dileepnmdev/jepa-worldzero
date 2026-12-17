# Stuck detector on a real web app (Datasette, run 47)

| Detector | request_hangs | server_error | slow_then_error | dead_clicks | blocking_modal | bounce_back | All | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|
| default (run 45) | 100% | 100% | 100% | 70% | 100% | 95% | **94%** | 91% | 0.36 | 3 |
| run 44 (fine_cells off) | 100% | 100% | 100% | 80% | 100% | 95% | **96%** | 84% | 0.78 | 3 |
| default, rule 4 off | 100% | 100% | 100% | 70% | 85% | 95% | **92%** | 91% | 0.33 | 3 |

Sessions: {'warm_up': 30, 'normal_test': 90, 'trap_with_label': 120, 'trap_without_label': 0}

* default (run 45): rules at the first alarm of caught stuck periods: {'screen unchanged': 85, 'clicks did not lead anywhere expected': 34, 'clicks did nothing': 33}
* run 44 (fine_cells off): rules at the first alarm of caught stuck periods: {'screen unchanged': 95, 'clicks did nothing': 30, 'clicks did not lead anywhere expected': 27}
* default, rule 4 off: rules at the first alarm of caught stuck periods: {'screen unchanged': 89, 'clicks did nothing': 37, 'same action repeated': 1, 'going back and forth': 1}
