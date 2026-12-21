# Buttons without ids: rules keyed by screen position (64-px cells) vs element names (run 101)

## Wagtail 94 (4445 of 4740 clicks have a position)

| Keys | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons |
|---|---|---|---|---|---|---|---|---|---|---|
| by name | 95.8% | 91.7% | 100.0% | 100.0% | 100.0% | **97.50%** | 64.7% | 2.58 | 2.0 | 6 |
| by position | 91.7% | 83.3% | 100.0% | 100.0% | 95.8% | **94.17%** | 85.1% | 0.97 | 3.0 | 16 |
| by position, retry at last seen spot | 95.8% | 91.7% | 100.0% | 100.0% | 100.0% | **97.50%** | 85.5% | 0.97 | 2.0 | 16 |
