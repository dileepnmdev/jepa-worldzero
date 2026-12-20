# Catch rate by length of the stuck period (run 71)

| app | fault | 1-2 steps | 3-4 steps | 5+ steps | any |
|---|---|---|---|---|---|
| Wagtail | blocking_modal | - | - | 96% of 48 (90-100) | 96% of 48 (90-100) |
| Wagtail | bounce_back | - | - | 94% of 48 (85-100) | 94% of 48 (85-100) |
| Wagtail | dead_clicks | 0% of 4 (0-0) | 0% of 1 (0-0) | 95% of 43 (88-100) | 85% of 48 (75-94) |
| Wagtail | save_error | - | - | 100% of 48 (100-100) | 100% of 48 (100-100) |
| Wagtail | save_hangs | - | - | 100% of 48 (100-100) | 100% of 48 (100-100) |
| Wagtail | all | 0% of 4 (0-0) | 0% of 1 (0-0) | 97% of 235 (94-99) | 95% of 240 (92-98) |
