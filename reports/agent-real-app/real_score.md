# Stuck detector on a real web app (Datasette, run 47)

| Detector | request_hangs | server_error | slow_then_error | dead_clicks | blocking_modal | bounce_back | All | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|
| default (run 45) | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 95% | 0.08 | 2 |
| run 44 (fine_cells off) | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 92% | 0.19 | 2 |
| default, rule 4 off | 100% | 100% | 100% | 100% | 90% | 100% | **98%** | 95% | 0.08 | 3 |

Sessions: {'warm_up': 30, 'normal_test': 90, 'trap_with_label': 120, 'trap_without_label': 0}

* default (run 45): rules at the first alarm of caught stuck periods: {'clicks did not lead anywhere expected': 91, 'clicks did nothing': 64, 'screen unchanged': 29, 'same action repeated': 2, 'going back and forth': 1}
* run 44 (fine_cells off): rules at the first alarm of caught stuck periods: {'clicks did not lead anywhere expected': 85, 'clicks did nothing': 58, 'screen unchanged': 44, 'same action repeated': 2, 'going back and forth': 1}
* default, rule 4 off: rules at the first alarm of caught stuck periods: {'clicks did nothing': 88, 'screen unchanged': 47, 'same action repeated': 15, 'going back and forth': 1}
