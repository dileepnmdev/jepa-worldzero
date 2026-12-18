# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| TiddlyWiki seed 66 | 97% | 49% | 0.78 | 0 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 24 | 92% | 79-100% |
| bounce_close | 21 | 100% | 100-100% |
| dead_clicks | 24 | 96% | 88-100% |
| save_error | 24 | 96% | 88-100% |
| save_hangs | 24 | 100% | 100-100% |
| all | 117 | 97% | 93-99% |

False alarms per 100 steps on 90 normal sessions: 0.78 (95%: 0.47-1.11)

Missed dead-click sessions: 1 of 24; with no failed click in the stuck window: 0; their mean stuck window: 2.0 steps (caught: 10.3)
