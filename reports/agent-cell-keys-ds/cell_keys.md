# Buttons without ids: rules keyed by screen position (64-px cells) vs element names (run 101)

## Datasette 96 (5449 of 5696 clicks have a position)

| Keys | blocking_modal | bounce_back | dead_clicks | request_hangs | server_error | slow_then_error | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons |
|---|---|---|---|---|---|---|---|---|---|---|---|
| by name | 100.0% | 100.0% | 75.0% | 100.0% | 100.0% | 100.0% | **95.83%** | 85.5% | 0.56 | 2.0 | 11 |
| by position | 100.0% | 100.0% | 75.0% | 100.0% | 100.0% | 100.0% | **95.83%** | 85.8% | 0.56 | 3.0 | 12 |
| by position, retry at last seen spot | 100.0% | 100.0% | 75.0% | 100.0% | 100.0% | 100.0% | **95.83%** | 85.7% | 0.56 | 2.0 | 12 |
