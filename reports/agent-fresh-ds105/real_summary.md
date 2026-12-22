# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Datasette 105 | 94% | 91% | 0.36 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 20 | 100% | 100-100% |
| bounce_back | 20 | 95% | 85-100% |
| dead_clicks | 20 | 70% | 50-90% |
| request_hangs | 20 | 100% | 100-100% |
| server_error | 20 | 100% | 100-100% |
| slow_then_error | 20 | 100% | 100-100% |
| all | 120 | 94% | 90-98% |

False alarms per 100 steps on 90 normal sessions: 0.36 (95%: 0.17-0.58)

Missed dead-click sessions: 6 of 20; with no failed click in the stuck window: 1; their mean stuck window: 2.7 steps (caught: 7.4)
