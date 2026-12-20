# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Django 80 (lingering start)

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 96% | 83% | 91% | 100% | **93%** | 62% | 2.06 | 1 | 7 | 0 |
| start_grace | 96% | 96% | 83% | 91% | 100% | **93%** | 89% | 0.81 | 1 | 7 | 0 |

* start_grace minus default, 95%: all-fault recall 0 to 0 points; false alarms -1.50 to -1.00 per 100 steps

## Django 81 (patient agent)

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 92% | 96% | 75% | 100% | 100% | **92%** | 98% | 0.11 | 3 | 7 | 0 |
| start_grace | 92% | 96% | 75% | 100% | 100% | **92%** | 98% | 0.11 | 3 | 7 | 0 |

* start_grace minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

