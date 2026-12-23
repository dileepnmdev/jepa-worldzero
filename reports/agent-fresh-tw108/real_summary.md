# Real app, shipped detector, honest labels (run 63)

## Per seed

| seed | all faults | precision | false alarms /100 steps | median delay |
|---|---|---|---|---|
| TiddlyWiki 108 | 98% | 85% | 0.33 | 2 |

## Pooled

| fault | sessions | caught | 95% interval |
|---|---|---|---|
| blocking_modal | 24 | 100% | 100-100% |
| bounce_close | 22 | 100% | 100-100% |
| dead_clicks | 24 | 96% | 88-100% |
| save_error | 24 | 100% | 100-100% |
| save_hangs | 24 | 96% | 88-100% |
| all | 118 | 98% | 96-100% |

False alarms per 100 steps on 90 normal sessions: 0.33 (95%: 0.17-0.53)

Missed dead-click sessions: 1 of 24; with no failed click in the stuck window: 0; their mean stuck window: 2.0 steps (caught: 9.6)
