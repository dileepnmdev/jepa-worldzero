# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Wagtail 102 (no position lookup) | 94% | 98% | 0.08 | 3 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 24 | 100% | 100-100% |
| bounce_back | 24 | 100% | 100-100% |
| dead_clicks | 24 | 71% | 50-88% |
| save_error | 22 | 100% | 100-100% |
| save_hangs | 24 | 100% | 100-100% |
| all | 118 | 94% | 90-97% |

False alarms per 100 steps on 90 normal sessions: 0.08 (95%: 0.00-0.19)

Missed dead-click sessions: 7 of 24; with no failed click in the stuck window: 1; their mean stuck window: 3.1 steps (caught: 10.4)
