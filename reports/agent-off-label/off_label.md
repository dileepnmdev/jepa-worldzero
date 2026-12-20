# Alarms in fault sessions that match no stuck label (run 90)

## Wagtail seed 90

Alarm events in 119 fault sessions: 237; matching no label: 106

| place | how the label before it ended | events | median steps from label |
|---|---|---|---|
| after last label | gave up or end | 63 | 9 |
| before first label | - | 42 | 7 |
| after last label | goal_reached | 1 | 17 |

By fault: blocking_modal 27, dead_clicks 22, bounce_back 21, save_error 19, save_hangs 17

Rules at the first alarm step: clicks did not lead anywhere expected 103, screen unchanged 2, same action repeated 1

Agent action at that step: click:section 102, wait:None 1, key:enter 1, click:save-draft 1, scroll:None 1

## Wagtail seed 91

Alarm events in 117 fault sessions: 254; matching no label: 134

| place | how the label before it ended | events | median steps from label |
|---|---|---|---|
| after last label | gave up or end | 68 | 10 |
| before first label | - | 56 | 8 |
| after last label | goal_reached | 10 | 8 |

By fault: dead_clicks 35, bounce_back 30, save_hangs 25, save_error 24, blocking_modal 20

Rules at the first alarm step: clicks did not lead anywhere expected 133, screen unchanged 1

Agent action at that step: click:section 133, wait:None 1

## Django seed 73

Alarm events in 116 fault sessions: 116; matching no label: 2

| place | how the label before it ended | events | median steps from label |
|---|---|---|---|
| before first label | - | 2 | 5 |

By fault: blocking_modal 1, save_hangs 1

Rules at the first alarm step: same action repeated 2

Agent action at that step: wait:None 2

