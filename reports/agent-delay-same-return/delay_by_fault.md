# Steps from the start of being stuck to the first alarm, caught stuck periods only (run 116)

| app | fault | caught | median delay | 90th pct | caught within 3 steps | median stuck length |
|---|---|---|---|---|---|---|
| Datasette | blocking_modal | 60 of 60 | 3 | 4 | 83% | 11 |
| Datasette | bounce_back | 60 of 60 | 1 | 5 | 80% | 10 |
| Datasette | dead_clicks | 41 of 60 | 2 | 4 | 88% | 6 |
| Datasette | request_hangs | 60 of 60 | 2 | 3 | 97% | 11 |
| Datasette | server_error | 60 of 60 | 3 | 3 | 100% | 11 |
| Datasette | slow_then_error | 60 of 60 | 3 | 3 | 100% | 11 |
| Wagtail | blocking_modal | 47 of 48 | 3 | 5 | 60% | 11 |
| Wagtail | bounce_back | 45 of 48 | 2 | 7 | 69% | 12 |
| Wagtail | dead_clicks | 41 of 48 | 2 | 4 | 76% | 10 |
| Wagtail | save_error | 48 of 48 | 3 | 3 | 98% | 11 |
| Wagtail | save_hangs | 48 of 48 | 3 | 5 | 71% | 11 |
