# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Django 95 | 96% | 98% | 0.06 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 24 | 100% | 100-100% |
| bounce_back | 24 | 100% | 100-100% |
| dead_clicks | 24 | 79% | 62-92% |
| save_error | 23 | 100% | 100-100% |
| save_hangs | 23 | 100% | 100-100% |
| all | 118 | 96% | 92-99% |

False alarms per 100 steps on 90 normal sessions: 0.06 (95%: 0.00-0.14)

Missed dead-click sessions: 5 of 24; with no failed click in the stuck window: 1; their mean stuck window: 2.6 steps (caught: 9.8)
