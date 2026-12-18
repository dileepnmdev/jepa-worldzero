# Rule 4 and content drift (run 68)

## TiddlyWiki seed 68

| Variant | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | FA events by third |
|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 100% | 100% | 100% | **100%** | 50% | 0.83 | 17 / 5 / 8 |
| rule 4 off | 100% | 100% | 100% | 100% | 100% | **100%** | 62% | 0.64 | 11 / 5 / 7 |
| spread warm-up | 100% | 100% | 100% | 100% | 100% | **100%** | 57% | 0.72 | 10 / 10 / 6 |

Drift (usual warm-up, dest_T = 49 bits): rule-4 button clicks in test normal sessions by thirds [464, 465, 469]; median distance to nearest learned destination [25.0, 28.0, 37.0]; share above dest_T [0.09, 0.08, 0.08].

