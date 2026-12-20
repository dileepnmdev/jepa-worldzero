# Catch rate by length of the stuck period (run 71)

| app | fault | 1-2 steps | 3-4 steps | 5+ steps | any |
|---|---|---|---|---|---|
| Wagtail | blocking_modal | - | - | 98% of 48 (94-100) | 98% of 48 (94-100) |
| Wagtail | bounce_back | - | - | 94% of 48 (85-100) | 94% of 48 (85-100) |
| Wagtail | dead_clicks | 0% of 4 (0-0) | 100% of 1 (100-100) | 98% of 43 (93-100) | 90% of 48 (79-98) |
| Wagtail | save_error | - | - | 100% of 48 (100-100) | 100% of 48 (100-100) |
| Wagtail | save_hangs | - | - | 100% of 48 (100-100) | 100% of 48 (100-100) |
| Wagtail | all | 0% of 4 (0-0) | 100% of 1 (100-100) | 98% of 235 (96-100) | 96% of 240 (93-98) |
