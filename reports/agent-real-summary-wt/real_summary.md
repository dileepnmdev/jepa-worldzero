# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Wagtail seed 90 | 98% | 55% | 0.08 | 1 |
| Wagtail seed 91 | 95% | 47% | 0.83 | 1 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 48 | 96% | 90-100% |
| bounce_back | 47 | 98% | 94-100% |
| dead_clicks | 48 | 90% | 81-98% |
| save_error | 46 | 100% | 100-100% |
| save_hangs | 47 | 100% | 100-100% |
| all | 236 | 97% | 94-99% |

False alarms per 100 steps on 180 normal sessions: 0.46 (95%: 0.32-0.61)

Missed dead-click sessions: 5 of 48; with no failed click in the stuck window: 0; their mean stuck window: 3.0 steps (caught: 9.9)
