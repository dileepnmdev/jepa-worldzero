# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Django admin seed 73 | 95% | 98% | 0.08 | 2 |
| Django admin seed 74 | 95% | 98% | 0.19 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 48 | 100% | 100-100% |
| bounce_back | 48 | 100% | 100-100% |
| dead_clicks | 48 | 77% | 65-88% |
| save_error | 46 | 100% | 100-100% |
| save_hangs | 45 | 98% | 93-100% |
| all | 235 | 95% | 92-97% |

False alarms per 100 steps on 180 normal sessions: 0.14 (95%: 0.06-0.22)

Missed dead-click sessions: 11 of 48; with no failed click in the stuck window: 5; their mean stuck window: 2.7 steps (caught: 9.8)
