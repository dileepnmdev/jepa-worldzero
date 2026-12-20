# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Wagtail seed 92 | 97% | 71% | 1.53 | 1 |
| Wagtail seed 93 | 96% | 63% | 2.78 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 48 | 98% | 94-100% |
| bounce_back | 48 | 94% | 85-100% |
| dead_clicks | 48 | 90% | 79-98% |
| save_error | 48 | 100% | 100-100% |
| save_hangs | 48 | 100% | 100-100% |
| all | 240 | 96% | 93-98% |

False alarms per 100 steps on 180 normal sessions: 2.15 (95%: 1.82-2.51)

Missed dead-click sessions: 5 of 48; with no failed click in the stuck window: 2; their mean stuck window: 3.6 steps (caught: 10.1)
