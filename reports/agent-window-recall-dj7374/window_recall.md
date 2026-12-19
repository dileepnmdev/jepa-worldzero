# Catch rate by length of the stuck period (run 71)

| app | fault | 1-2 steps | 3-4 steps | 5+ steps | any |
|---|---|---|---|---|---|
| Django admin | blocking_modal | - | - | 100% of 48 (100-100) | 100% of 48 (100-100) |
| Django admin | bounce_back | - | - | 100% of 48 (100-100) | 100% of 48 (100-100) |
| Django admin | dead_clicks | 0% of 8 (0-0) | 75% of 4 (25-100) | 94% of 36 (86-100) | 77% of 48 (65-88) |
| Django admin | save_error | - | 100% of 1 (100-100) | 100% of 45 (100-100) | 100% of 46 (100-100) |
| Django admin | save_hangs | 0% of 1 (0-0) | - | 100% of 44 (100-100) | 98% of 45 (93-100) |
| Django admin | all | 0% of 9 (0-0) | 80% of 5 (40-100) | 99% of 221 (98-100) | 95% of 235 (92-97) |
