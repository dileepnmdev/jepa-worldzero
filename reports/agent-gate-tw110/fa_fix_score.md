# False-alarm fixes dest_consistent and repeat_learned (run 67)

## TiddlyWiki 110

| Detector | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 92% | 100% | 100% | **98%** | 89% | 0.67 | 2 | 6 | 0 |
| no_gate | 100% | 100% | 92% | 100% | 100% | **98%** | 89% | 0.67 | 2 | 6 | 0 |

* no_gate minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

