# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Datasette 100 (no position lookup) | 91% | 89% | 0.36 | 3 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 20 | 90% | 75-100% |
| bounce_back | 20 | 100% | 100-100% |
| dead_clicks | 20 | 55% | 35-75% |
| request_hangs | 20 | 100% | 100-100% |
| server_error | 20 | 100% | 100-100% |
| slow_then_error | 20 | 100% | 100-100% |
| all | 120 | 91% | 85-96% |

False alarms per 100 steps on 90 normal sessions: 0.36 (95%: 0.17-0.58)

Missed dead-click sessions: 9 of 20; with no failed click in the stuck window: 3; their mean stuck window: 5.0 steps (caught: 7.9)
