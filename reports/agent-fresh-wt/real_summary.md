# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Wagtail 94 | 98% | 65% | 2.58 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 24 | 96% | 88-100% |
| bounce_back | 24 | 92% | 79-100% |
| dead_clicks | 24 | 100% | 100-100% |
| save_error | 24 | 100% | 100-100% |
| save_hangs | 24 | 100% | 100-100% |
| all | 120 | 98% | 94-100% |

False alarms per 100 steps on 90 normal sessions: 2.58 (95%: 2.06-3.14)

Missed dead-click sessions: 0 of 24; with no failed click in the stuck window: 0; their mean stuck window: nan steps (caught: 10.3)
