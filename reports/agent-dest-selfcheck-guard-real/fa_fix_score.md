# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Datasette seed 56

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 11 | 0 |
| dest_selfcheck | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 11 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette seed 57

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 11 | 0 |
| dest_selfcheck | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 11 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Datasette seed 58

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 92% | 0.14 | 3 | 11 | 0 |
| dest_selfcheck | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 92% | 0.14 | 3 | 11 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## TiddlyWiki seed 69

| Detector | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 88% | 100% | 96% | **97%** | 86% | 0.50 | 2 | 6 | 0 |
| dest_selfcheck | 100% | 100% | 88% | 100% | 96% | **97%** | 86% | 0.50 | 2 | 6 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## TiddlyWiki seed 70

| Detector | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 92% | 100% | 92% | 100% | 100% | **97%** | 85% | 0.67 | 2 | 6 | 0 |
| dest_selfcheck | 92% | 100% | 92% | 100% | 100% | **97%** | 85% | 0.67 | 2 | 6 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## TiddlyWiki seed 71

| Detector | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 100% | 83% | 100% | 96% | **95%** | 81% | 0.44 | 2 | 6 | 0 |
| dest_selfcheck | 96% | 100% | 83% | 100% | 96% | **95%** | 81% | 0.44 | 2 | 6 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Django seed 73

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 79% | 100% | 95% | **95%** | 98% | 0.08 | 2 | 7 | 0 |
| dest_selfcheck | 100% | 100% | 79% | 100% | 95% | **95%** | 98% | 0.08 | 2 | 7 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Django seed 74

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 75% | 100% | 100% | **95%** | 98% | 0.19 | 2 | 7 | 0 |
| dest_selfcheck | 100% | 100% | 75% | 100% | 100% | **95%** | 98% | 0.19 | 2 | 7 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

## Django seed 75

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 92% | 100% | 83% | 100% | 100% | **95%** | 98% | 0.08 | 2 | 7 | 0 |
| dest_selfcheck | 92% | 100% | 83% | 100% | 100% | **95%** | 98% | 0.08 | 2 | 7 | 0 |

* dest_selfcheck minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

