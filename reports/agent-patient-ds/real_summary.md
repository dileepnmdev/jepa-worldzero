# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Datasette seed 56 | 90% | 92% | 0.14 | 3 |
| Datasette seed 57 | 97% | 95% | 0.39 | 3 |
| Datasette seed 58 | 93% | 92% | 0.14 | 3 |
| Datasette seed 86 (patient agent) | 93% | 92% | 0.19 | 3 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 80 | 94% | 88-99% |
| bounce_back | 80 | 99% | 96-100% |
| dead_clicks | 80 | 68% | 56-78% |
| request_hangs | 80 | 100% | 100-100% |
| server_error | 80 | 100% | 100-100% |
| slow_then_error | 80 | 100% | 100-100% |
| all | 480 | 93% | 91-95% |

False alarms per 100 steps on 360 normal sessions: 0.22 (95%: 0.15-0.29)

Missed dead-click sessions: 26 of 80; with no failed click in the stuck window: 7; their mean stuck window: 4.6 steps (caught: 7.7)
