# Buttons without ids: rules keyed by screen position (64-px cells) vs element names (run 101)

## Django 97 (768x512) (4576 of 4802 clicks have a position; screen 768x512)

| Keys | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons |
|---|---|---|---|---|---|---|---|---|---|---|
| by name | 100.0% | 100.0% | 91.7% | 100.0% | 100.0% | **98.31%** | 100.0% | 0.03 | 2.0 | 7 |
| by position | 100.0% | 100.0% | 91.7% | 100.0% | 100.0% | **98.31%** | 100.0% | 0.03 | 3.0 | 8 |
| by position, retry at last seen spot | 100.0% | 100.0% | 91.7% | 100.0% | 100.0% | **98.31%** | 100.0% | 0.03 | 2.0 | 8 |
| by position, retry, cells 1/8 of screen | 100.0% | 100.0% | 91.7% | 100.0% | 100.0% | **98.31%** | 100.0% | 0.03 | 2.0 | 7 |
