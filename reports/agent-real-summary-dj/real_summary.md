# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Django admin seed 73 | 95% | 98% | 0.08 | 2 |
| Django admin seed 74 | 95% | 98% | 0.19 | 2 |
| Django admin seed 75 | 95% | 98% | 0.08 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 72 | 97% | 93-100% |
| bounce_back | 72 | 100% | 100-100% |
| dead_clicks | 72 | 79% | 69-89% |
| save_error | 68 | 100% | 100-100% |
| save_hangs | 67 | 99% | 96-100% |
| all | 351 | 95% | 93-97% |

False alarms per 100 steps on 270 normal sessions: 0.12 (95%: 0.06-0.19)

Missed dead-click sessions: 15 of 72; with no failed click in the stuck window: 7; their mean stuck window: 2.8 steps (caught: 9.6)
