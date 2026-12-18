# Rule 4 and content drift (run 68)

## Datasette seed 57

| Variant | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | FA events by third |
|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 7 / 4 / 3 |
| rule 4 off | 90% | 95% | 80% | 100% | 100% | 100% | **94%** | 94% | 0.39 | 7 / 4 / 3 |
| spread warm-up | 100% | 100% | 75% | 100% | 100% | 100% | **96%** | 96% | 0.28 | 4 / 5 / 1 |

Drift (usual warm-up, dest_T = 0 bits): rule-4 button clicks in test normal sessions by thirds [727, 740, 742]; median distance to nearest learned destination [0.0, 0.0, 0.0]; share above dest_T [0.01, 0.0, 0.0].

## Datasette seed 58

| Variant | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | FA events by third |
|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 91% | 0.14 | 2 / 2 / 1 |
| rule 4 off | 100% | 100% | 55% | 100% | 100% | 100% | **92%** | 91% | 0.14 | 2 / 2 / 1 |
| spread warm-up | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 87% | 0.22 | 3 / 2 / 3 |

Drift (usual warm-up, dest_T = 0 bits): rule-4 button clicks in test normal sessions by thirds [734, 766, 737]; median distance to nearest learned destination [0.0, 0.0, 0.0]; share above dest_T [0.0, 0.0, 0.0].

