# Rule 4 and content drift (run 68)

## TiddlyWiki seed 67

| Variant | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | FA events by third |
|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 100% | 92% | 100% | 96% | **96%** | 42% | 5.86 | 59 / 80 / 72 |
| rule 4 off | 96% | 94% | 88% | 96% | 96% | **94%** | 79% | 0.69 | 10 / 6 / 9 |
| spread warm-up | 96% | 94% | 88% | 96% | 96% | **94%** | 70% | 0.83 | 14 / 9 / 7 |

Drift (usual warm-up, dest_T = 39 bits): rule-4 button clicks in test normal sessions by thirds [466, 469, 465]; median distance to nearest learned destination [46.0, 63.0, 71.0]; share above dest_T [0.68, 1.0, 1.0].

## TiddlyWiki seed 66

| Variant | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | FA events by third |
|---|---|---|---|---|---|---|---|---|---|
| default | 92% | 100% | 96% | 96% | 100% | **97%** | 49% | 0.78 | 10 / 5 / 13 |
| rule 4 off | 88% | 100% | 96% | 96% | 96% | **95%** | 65% | 0.47 | 10 / 5 / 2 |
| spread warm-up | 92% | 100% | 96% | 96% | 100% | **97%** | 54% | 0.64 | 13 / 7 / 3 |

Drift (usual warm-up, dest_T = 32 bits): rule-4 button clicks in test normal sessions by thirds [466, 461, 476]; median distance to nearest learned destination [11.0, 12.0, 23.0]; share above dest_T [0.01, 0.01, 0.19].

