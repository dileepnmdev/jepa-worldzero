# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Wagtail 102

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 71% | 100% | 100% | **94%** | 98% | 0.08 | 3 | 0 | 0 |
| quiet_keys | 100% | 100% | 71% | 100% | 100% | **94%** | 99% | 0.08 | 3 | 0 | 0 |

* quiet_keys minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Django 103

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 88% | 100% | 100% | **97%** | 95% | 0.14 | 2 | 7 | 0 |
| quiet_keys | 100% | 100% | 88% | 100% | 100% | **97%** | 98% | 0.06 | 2 | 7 | 0 |

* quiet_keys minus default, 95%: all-fault recall 0 to 0 points; false alarms -0.19 to 0.00 per 100 steps

## TiddlyWiki 104

| Detector | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 92% | 95% | 96% | 100% | 100% | **97%** | 88% | 0.58 | 2 | 6 | 0 |
| quiet_keys | 92% | 95% | 96% | 100% | 100% | **97%** | 91% | 0.33 | 2 | 6 | 0 |

* quiet_keys minus default, 95%: all-fault recall 0 to 0 points; false alarms -0.42 to -0.11 per 100 steps

