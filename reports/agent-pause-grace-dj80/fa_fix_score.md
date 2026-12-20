# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Django 80 (lingering start)

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 96% | 83% | 91% | 100% | **93%** | 62% | 2.06 | 1 | 7 | 0 |
| pause_grace | 96% | 96% | 83% | 91% | 100% | **93%** | 90% | 0.81 | 1 | 7 | 0 |

* pause_grace minus default, 95%: all-fault recall 0 to 0 points; false alarms -1.50 to -1.00 per 100 steps

