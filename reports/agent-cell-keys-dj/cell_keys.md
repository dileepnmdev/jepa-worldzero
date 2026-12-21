# Buttons without ids: rules keyed by screen position (64-px cells) vs element names (run 101)

## Django 95 (4712 of 4932 clicks have a position)

| Keys | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons |
|---|---|---|---|---|---|---|---|---|---|---|
| by name | 100.0% | 100.0% | 79.2% | 100.0% | 100.0% | **95.76%** | 97.5% | 0.06 | 2.0 | 7 |
| by position | 100.0% | 100.0% | 79.2% | 100.0% | 91.3% | **94.07%** | 97.7% | 0.06 | 3.0 | 7 |
| by position, retry at last seen spot | 100.0% | 100.0% | 79.2% | 100.0% | 100.0% | **95.76%** | 97.5% | 0.06 | 2.0 | 7 |
