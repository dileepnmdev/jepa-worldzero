# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Django admin seed 72 | 97% | 94% | 0.08 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 24 | 100% | 100-100% |
| bounce_back | 24 | 100% | 100-100% |
| dead_clicks | 24 | 88% | 75-100% |
| save_error | 23 | 100% | 100-100% |
| save_hangs | 22 | 100% | 100-100% |
| all | 117 | 97% | 94-100% |

False alarms per 100 steps on 90 normal sessions: 0.08 (95%: 0.00-0.19)

Missed dead-click sessions: 3 of 24; with no failed click in the stuck window: 2; their mean stuck window: 2.7 steps (caught: 9.0)
