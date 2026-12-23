# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Django 106 | 93% | 98% | 0.06 | 1 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 24 | 100% | 100-100% |
| bounce_back | 24 | 100% | 100-100% |
| dead_clicks | 24 | 71% | 50-88% |
| save_error | 24 | 96% | 88-100% |
| save_hangs | 23 | 100% | 100-100% |
| all | 119 | 93% | 88-97% |

False alarms per 100 steps on 90 normal sessions: 0.06 (95%: 0.00-0.14)

Missed dead-click sessions: 7 of 24; with no failed click in the stuck window: 4; their mean stuck window: 3.1 steps (caught: 9.4)
