# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Datasette 101 (no position lookup) | 88% | 92% | 0.36 | 3 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 20 | 80% | 60-95% |
| bounce_back | 20 | 100% | 100-100% |
| dead_clicks | 20 | 45% | 25-65% |
| request_hangs | 20 | 100% | 100-100% |
| server_error | 20 | 100% | 100-100% |
| slow_then_error | 20 | 100% | 100-100% |
| all | 120 | 88% | 82-93% |

False alarms per 100 steps on 90 normal sessions: 0.36 (95%: 0.19-0.56)

Missed dead-click sessions: 11 of 20; with no failed click in the stuck window: 5; their mean stuck window: 4.3 steps (caught: 8.1)
