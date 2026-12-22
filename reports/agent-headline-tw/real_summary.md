# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| TiddlyWiki seed 69 | 97% | 88% | 0.33 | 2 |
| TiddlyWiki seed 70 | 98% | 89% | 0.47 | 2 |
| TiddlyWiki seed 71 | 96% | 86% | 0.36 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 72 | 100% | 100-100% |
| bounce_close | 61 | 100% | 100-100% |
| dead_clicks | 72 | 88% | 79-94% |
| save_error | 72 | 100% | 100-100% |
| save_hangs | 72 | 97% | 93-100% |
| all | 349 | 97% | 95-98% |

False alarms per 100 steps on 270 normal sessions: 0.39 (95%: 0.28-0.51)

Missed dead-click sessions: 9 of 72; with no failed click in the stuck window: 0; their mean stuck window: 2.6 steps (caught: 10.2)
