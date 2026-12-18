# Rule 4 and content drift (run 68)

## TiddlyWiki seed 69 (drafts kept per session)

| Variant | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | FA events by third |
|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 88% | 100% | 96% | **97%** | 86% | 0.50 | 7 / 7 / 4 |
| rule 4 off | 100% | 100% | 83% | 100% | 96% | **96%** | 92% | 0.33 | 5 / 5 / 2 |
| spread warm-up | 100% | 100% | 88% | 100% | 96% | **97%** | 89% | 0.56 | 9 / 7 / 4 |

Drift (usual warm-up, dest_T = 34 bits): rule-4 button clicks in test normal sessions by thirds [472, 464, 463]; median distance to nearest learned destination [10.0, 11.0, 13.0]; share above dest_T [0.07, 0.06, 0.09].

