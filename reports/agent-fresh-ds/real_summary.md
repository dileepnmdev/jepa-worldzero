# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Datasette 96 | 96% | 86% | 0.56 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 20 | 100% | 100-100% |
| bounce_back | 20 | 100% | 100-100% |
| dead_clicks | 20 | 75% | 55-90% |
| request_hangs | 20 | 100% | 100-100% |
| server_error | 20 | 100% | 100-100% |
| slow_then_error | 20 | 100% | 100-100% |
| all | 120 | 96% | 92-99% |

False alarms per 100 steps on 90 normal sessions: 0.56 (95%: 0.33-0.81)

Missed dead-click sessions: 5 of 20; with no failed click in the stuck window: 1; their mean stuck window: 2.4 steps (caught: 7.3)
