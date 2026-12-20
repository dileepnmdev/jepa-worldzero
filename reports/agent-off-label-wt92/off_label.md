# Alarms in fault sessions that match no stuck label (run 90)

## Wagtail seed 92 (interleaved)

Alarm events in 120 fault sessions: 173; matching no label: 50

| place | how the label before it ended | events | median steps from label |
|---|---|---|---|
| after last label | gave up or end | 26 | 8 |
| before first label | - | 23 | 7 |
| after last label | goal_reached | 1 | 17 |

By fault: save_error 13, bounce_back 12, save_hangs 11, dead_clicks 7, blocking_modal 7

Rules at the first alarm step: clicks did not lead anywhere expected 50

Agent action at that step: click:section 50

