# False-alarm fixes dest_consistent and repeat_learned (run 67)

## TiddlyWiki seed 67 (fresh)

| Detector | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 96% | 100% | 92% | 100% | 96% | **96%** | 42% | 5.86 | 1 | 6 | 0 |
| dest_consistent | 96% | 100% | 92% | 100% | 96% | **96%** | 42% | 5.86 | 1 | 6 | 0 |
| repeat_learned | 96% | 100% | 92% | 100% | 96% | **96%** | 42% | 5.97 | 1 | 6 | 2 |
| both | 96% | 100% | 92% | 100% | 96% | **96%** | 42% | 5.97 | 1 | 6 | 2 |

* dest_consistent minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* repeat_learned minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.03 to 0.22 per 100 steps
* both minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.03 to 0.22 per 100 steps
* exempt keys (repeat_learned): ('key', 'escape', 'Escape'), ('wait', None, None)

## TiddlyWiki seed 66 (seen in run 66)

| Detector | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons | exempt keys |
|---|---|---|---|---|---|---|---|---|---|---|---|
| default | 92% | 100% | 96% | 96% | 100% | **97%** | 49% | 0.78 | 0 | 6 | 0 |
| dest_consistent | 92% | 100% | 96% | 96% | 100% | **97%** | 49% | 0.78 | 0 | 6 | 0 |
| repeat_learned | 92% | 100% | 96% | 96% | 100% | **97%** | 49% | 0.78 | 0 | 6 | 1 |
| both | 92% | 100% | 96% | 96% | 100% | **97%** | 49% | 0.78 | 0 | 6 | 1 |

* dest_consistent minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* repeat_learned minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* both minus default, 95%: all-fault recall 0 to 0 points; false alarms 0.00 to 0.00 per 100 steps
* exempt keys (repeat_learned): ('key', 'escape', 'Escape')

