# False-alarm fixes dest_consistent and repeat_learned (run 67)

## Datasette seed 56

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 11 | 0 |
| dest_consistent | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 11 | 0 |
| repeat_learned | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 11 | 0 |
| both | 80% | 100% | 60% | 100% | 100% | 100% | **90%** | 92% | 0.14 | 3 | 11 | 0 |
| dest_online | 65% | 100% | 60% | 100% | 100% | 100% | **88%** | 91% | 0.14 | 3 | 11 | 0 |

* dest_consistent minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* repeat_learned minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* both minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dest_online minus default, 95%: all-fault recall -6 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* exempt keys (repeat_learned): none

## Datasette seed 57

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 11 | 0 |
| dest_consistent | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 11 | 0 |
| repeat_learned | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 11 | 0 |
| both | 100% | 100% | 80% | 100% | 100% | 100% | **97%** | 95% | 0.39 | 3 | 11 | 0 |
| dest_online | 90% | 95% | 80% | 100% | 100% | 100% | **94%** | 95% | 0.39 | 3 | 11 | 0 |

* dest_consistent minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* repeat_learned minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* both minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dest_online minus default, 95%: all-fault recall -6 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* exempt keys (repeat_learned): none

## Datasette seed 58

| Detector | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 91% | 0.14 | 3 | 11 | 0 |
| dest_consistent | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 91% | 0.14 | 3 | 11 | 0 |
| repeat_learned | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 91% | 0.14 | 3 | 11 | 0 |
| both | 100% | 100% | 60% | 100% | 100% | 100% | **93%** | 91% | 0.14 | 3 | 11 | 0 |
| dest_online | 100% | 100% | 55% | 100% | 100% | 100% | **92%** | 91% | 0.14 | 3 | 11 | 0 |

* dest_consistent minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* repeat_learned minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* both minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* dest_online minus default, 95%: all-fault recall -2 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* exempt keys (repeat_learned): none

