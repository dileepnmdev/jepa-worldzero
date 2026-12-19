# Catch rate by length of the stuck period (run 71)

| app | fault | 1-2 steps | 3-4 steps | 5+ steps | any |
|---|---|---|---|---|---|
| Django admin | blocking_modal | - | - | 97% of 72 (93-100) | 97% of 72 (93-100) |
| Django admin | bounce_back | - | - | 100% of 72 (100-100) | 100% of 72 (100-100) |
| Django admin | dead_clicks | 0% of 10 (0-0) | 75% of 8 (38-100) | 94% of 54 (87-100) | 79% of 72 (69-89) |
| Django admin | save_error | - | 100% of 1 (100-100) | 100% of 67 (100-100) | 100% of 68 (100-100) |
| Django admin | save_hangs | 0% of 1 (0-0) | 100% of 1 (100-100) | 100% of 65 (100-100) | 99% of 67 (96-100) |
| Django admin | all | 0% of 11 (0-0) | 80% of 10 (50-100) | 98% of 330 (97-100) | 95% of 351 (93-97) |
