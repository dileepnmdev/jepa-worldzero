# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Wagtail seed 92 | 95% | 100% | 0.03 | 3 |
| Wagtail seed 93 | 95% | 99% | 0.06 | 3 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 48 | 96% | 90-100% |
| bounce_back | 48 | 94% | 85-100% |
| dead_clicks | 48 | 85% | 75-94% |
| save_error | 48 | 100% | 100-100% |
| save_hangs | 48 | 100% | 100-100% |
| all | 240 | 95% | 92-98% |

False alarms per 100 steps on 180 normal sessions: 0.04 (95%: 0.00-0.10)

Missed dead-click sessions: 7 of 48; with no failed click in the stuck window: 2; their mean stuck window: 4.9 steps (caught: 10.2)
