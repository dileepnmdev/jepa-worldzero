# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| Wagtail seed 92 (interleaved) | 97% | 71% | 1.53 | 1 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 24 | 96% | 88-100% |
| bounce_back | 24 | 96% | 88-100% |
| dead_clicks | 24 | 92% | 79-100% |
| save_error | 24 | 100% | 100-100% |
| save_hangs | 24 | 100% | 100-100% |
| all | 120 | 97% | 93-99% |

False alarms per 100 steps on 90 normal sessions: 1.53 (95%: 1.11-1.97)

Missed dead-click sessions: 2 of 24; with no failed click in the stuck window: 0; their mean stuck window: 2.0 steps (caught: 10.1)
