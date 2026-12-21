# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| TiddlyWiki 98 | 97% | 89% | 0.53 | 3 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 24 | 92% | 79-100% |
| bounce_close | 20 | 100% | 100-100% |
| dead_clicks | 24 | 96% | 88-100% |
| save_error | 24 | 96% | 88-100% |
| save_hangs | 24 | 100% | 100-100% |
| all | 116 | 97% | 93-99% |

False alarms per 100 steps on 90 normal sessions: 0.53 (95%: 0.31-0.78)

Missed dead-click sessions: 1 of 24; with no failed click in the stuck window: 0; their mean stuck window: 8.0 steps (caught: 8.9)
