# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| TiddlyWiki seed 69 | 97% | 86% | 0.50 | 2 |
| TiddlyWiki seed 70 | 97% | 85% | 0.67 | 2 |
| TiddlyWiki seed 71 | 95% | 81% | 0.44 | 2 |
| TiddlyWiki seed 87 (patient agent) | 100% | 88% | 0.50 | 3 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 96 | 97% | 93-100% |
| bounce_close | 81 | 100% | 100-100% |
| dead_clicks | 96 | 91% | 84-96% |
| save_error | 96 | 100% | 100-100% |
| save_hangs | 96 | 98% | 95-100% |
| all | 465 | 97% | 95-98% |

False alarms per 100 steps on 360 normal sessions: 0.53 (95%: 0.41-0.65)

Missed dead-click sessions: 9 of 96; with no failed click in the stuck window: 0; their mean stuck window: 2.6 steps (caught: 10.3)
