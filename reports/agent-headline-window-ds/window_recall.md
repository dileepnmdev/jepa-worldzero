# Catch rate by length of the stuck period (run 71)

| app | fault | 1-2 steps | 3-4 steps | 5+ steps | any |
|---|---|---|---|---|---|
| Datasette | blocking_modal | - | - | 93% of 60 (87-98) | 93% of 60 (87-98) |
| Datasette | bounce_back | - | - | 100% of 60 (100-100) | 100% of 60 (100-100) |
| Datasette | dead_clicks | 0% of 2 (0-0) | 45% of 20 (25-65) | 82% of 38 (68-92) | 67% of 60 (55-78) |
| Datasette | request_hangs | - | - | 100% of 60 (100-100) | 100% of 60 (100-100) |
| Datasette | server_error | - | - | 100% of 60 (100-100) | 100% of 60 (100-100) |
| Datasette | slow_then_error | - | - | 100% of 60 (100-100) | 100% of 60 (100-100) |
| Datasette | all | 0% of 2 (0-0) | 45% of 20 (25-65) | 97% of 338 (95-99) | 93% of 360 (91-96) |
