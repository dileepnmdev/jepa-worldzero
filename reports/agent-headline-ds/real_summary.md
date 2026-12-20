# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Datasette seed 56 | 90% | 92% | 0.14 | 3 |
| Datasette seed 57 | 97% | 95% | 0.39 | 3 |
| Datasette seed 58 | 93% | 92% | 0.14 | 3 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 60 | 93% | 87-98% |
| bounce_back | 60 | 100% | 100-100% |
| dead_clicks | 60 | 67% | 55-78% |
| request_hangs | 60 | 100% | 100-100% |
| server_error | 60 | 100% | 100-100% |
| slow_then_error | 60 | 100% | 100-100% |
| all | 360 | 93% | 91-96% |

False alarms per 100 steps on 270 normal sessions: 0.22 (95%: 0.14-0.31)

Missed dead-click sessions: 20 of 60; with no failed click in the stuck window: 7; their mean stuck window: 4.8 steps (caught: 7.1)
