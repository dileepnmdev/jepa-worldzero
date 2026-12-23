# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Wagtail 109

| Detector | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 88% | 92% | 100% | 96% | **94%** | 99% | 0.06 | 3 | 0 | 0 |
| gate_quiet | 96% | 88% | 92% | 100% | 96% | **94%** | 99% | 0.06 | 3 | 0 | 0 |

* gate_quiet minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps

