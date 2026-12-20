# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Wagtail seed 90 | 98% | 55% | 0.08 | 1 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 24 | 100% | 100-100% |
| bounce_back | 24 | 96% | 88-100% |
| dead_clicks | 24 | 96% | 88-100% |
| save_error | 23 | 100% | 100-100% |
| save_hangs | 24 | 100% | 100-100% |
| all | 119 | 98% | 96-100% |

False alarms per 100 steps on 90 normal sessions: 0.08 (95%: 0.00-0.17)

Missed dead-click sessions: 1 of 24; with no failed click in the stuck window: 0; their mean stuck window: 2.0 steps (caught: 10.3)
