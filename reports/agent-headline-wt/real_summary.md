# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Wagtail seed 92 | 96% | 100% | 0.03 | 3 |
| Wagtail seed 93 | 98% | 99% | 0.03 | 3 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 48 | 100% | 100-100% |
| bounce_back | 48 | 98% | 94-100% |
| dead_clicks | 48 | 85% | 75-94% |
| save_error | 48 | 100% | 100-100% |
| save_hangs | 48 | 100% | 100-100% |
| all | 240 | 97% | 94-99% |

False alarms per 100 steps on 180 normal sessions: 0.03 (95%: 0.00-0.07)

Missed dead-click sessions: 7 of 48; with no failed click in the stuck window: 2; their mean stuck window: 4.9 steps (caught: 10.2)
