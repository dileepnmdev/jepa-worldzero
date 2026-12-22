# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Django 103 (no position lookup) | 97% | 95% | 0.14 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 24 | 100% | 100-100% |
| bounce_back | 24 | 100% | 100-100% |
| dead_clicks | 24 | 88% | 75-100% |
| save_error | 22 | 100% | 100-100% |
| save_hangs | 24 | 100% | 100-100% |
| all | 118 | 97% | 94-100% |

False alarms per 100 steps on 90 normal sessions: 0.14 (95%: 0.03-0.28)

Missed dead-click sessions: 3 of 24; with no failed click in the stuck window: 1; their mean stuck window: 2.3 steps (caught: 8.7)
