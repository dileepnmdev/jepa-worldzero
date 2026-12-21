# Buttons without ids: rules keyed by screen position (64-px cells) vs element names (run 101)

## TiddlyWiki 98 (3465 of 3802 clicks have a position; screen 512x512)

| Keys | blocking_modal | bounce_close | dead_clicks | save_error | save_hangs | All | Precision | False alarms /100 steps | Median delay | rule-4 buttons |
|---|---|---|---|---|---|---|---|---|---|---|
| by name | 91.7% | 100.0% | 95.8% | 95.8% | 100.0% | **96.55%** | 89.0% | 0.53 | 3.0 | 0 |
| by position | 87.5% | 100.0% | 91.7% | 91.7% | 100.0% | **93.97%** | 86.9% | 0.56 | 3.0 | 11 |
| by position, retry at last seen spot | 87.5% | 100.0% | 95.8% | 95.8% | 100.0% | **95.69%** | 86.0% | 0.56 | 3.0 | 11 |
| by position, retry, cells 1/8 of screen | 87.5% | 100.0% | 95.8% | 95.8% | 100.0% | **95.69%** | 86.0% | 0.56 | 3.0 | 11 |
