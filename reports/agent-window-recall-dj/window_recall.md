# Catch rate by length of the stuck period (run 71)

| app | fault | 1-2 steps | 3-4 steps | 5+ steps | any |
|---|---|---|---|---|---|
| Django admin | blocking_modal | - | - | 100% of 24 (100-100) | 100% of 24 (100-100) |
| Django admin | bounce_back | - | - | 100% of 24 (100-100) | 100% of 24 (100-100) |
| Django admin | dead_clicks | 0% of 2 (0-0) | 75% of 4 (25-100) | 100% of 18 (100-100) | 88% of 24 (75-100) |
| Django admin | save_error | - | 100% of 1 (100-100) | 100% of 22 (100-100) | 100% of 23 (100-100) |
| Django admin | save_hangs | - | 100% of 1 (100-100) | 100% of 21 (100-100) | 100% of 22 (100-100) |
| Django admin | all | 0% of 2 (0-0) | 83% of 6 (50-100) | 100% of 109 (100-100) | 97% of 117 (94-100) |
