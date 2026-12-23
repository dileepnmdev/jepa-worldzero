# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Wagtail 107

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| run111 | 96% | 92% | 88% | 100% | 100% | **95%** | 57% | 2.50 | 1 | 6 | 0 |
| run121 | 100% | 92% | 88% | 100% | 100% | **96%** | 57% | 2.47 | 1 | 6 | 0 |
| default | 100% | 92% | 88% | 100% | 100% | **96%** | 57% | 2.47 | 1 | 6 | 0 |

* run121 minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* default minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

