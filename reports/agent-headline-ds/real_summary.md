# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Datasette seed 56 | 93% | 94% | 0.11 | 2 |
| Datasette seed 57 | 97% | 93% | 0.17 | 2 |
| Datasette seed 58 | 94% | 93% | 0.14 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 60 | 100% | 100-100% |
| bounce_back | 60 | 100% | 100-100% |
| dead_clicks | 60 | 68% | 57-80% |
| request_hangs | 60 | 100% | 100-100% |
| server_error | 60 | 100% | 100-100% |
| slow_then_error | 60 | 100% | 100-100% |
| all | 360 | 95% | 92-97% |

False alarms per 100 steps on 270 normal sessions: 0.14 (95%: 0.07-0.21)

Missed dead-click sessions: 19 of 60; with no failed click in the stuck window: 7; their mean stuck window: 4.7 steps (caught: 7.1)
