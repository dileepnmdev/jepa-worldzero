# Catch rate by length of the stuck period (run 71)

| app | fault | 1-2 steps | 3-4 steps | 5+ steps | any |
|---|---|---|---|---|---|
| Datasette | blocking_modal | - | - | 98% of 60 (95-100) | 98% of 60 (95-100) |
| Datasette | bounce_back | - | - | 100% of 60 (100-100) | 100% of 60 (100-100) |
| Datasette | dead_clicks | 0% of 2 (0-0) | 45% of 20 (25-65) | 84% of 38 (71-95) | 68% of 60 (57-80) |
| Datasette | request_hangs | - | - | 100% of 60 (100-100) | 100% of 60 (100-100) |
| Datasette | server_error | - | - | 100% of 60 (100-100) | 100% of 60 (100-100) |
| Datasette | slow_then_error | - | - | 100% of 60 (100-100) | 100% of 60 (100-100) |
| Datasette | all | 0% of 2 (0-0) | 45% of 20 (25-65) | 98% of 338 (96-99) | 94% of 360 (92-97) |
