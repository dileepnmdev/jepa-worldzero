# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Datasette 99 | 95% | 93% | 0.69 | 3 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 20 | 100% | 100-100% |
| bounce_back | 20 | 100% | 100-100% |
| dead_clicks | 20 | 70% | 50-90% |
| request_hangs | 20 | 100% | 100-100% |
| server_error | 20 | 100% | 100-100% |
| slow_then_error | 20 | 100% | 100-100% |
| all | 120 | 95% | 91-98% |

False alarms per 100 steps on 90 normal sessions: 0.69 (95%: 0.44-0.95)

Missed dead-click sessions: 6 of 20; with no failed click in the stuck window: 0; their mean stuck window: 3.2 steps (caught: 6.9)
