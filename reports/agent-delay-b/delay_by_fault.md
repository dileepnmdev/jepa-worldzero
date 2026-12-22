# Steps from the start of being stuck to the first alarm, caught stuck periods only (run 116)

| app | fault | caught | median delay | 90th pct | caught within 3 steps | median stuck length |
|---|---|---|---|---|---|---|
| Django | blocking_modal | 70 of 72 | 2 | 4 | 83% | 11 |
| Django | bounce_back | 72 of 72 | 2 | 3 | 93% | 11 |
| Django | dead_clicks | 57 of 72 | 2 | 4 | 86% | 9 |
| Django | save_error | 68 of 68 | 1 | 3 | 100% | 10 |
| Django | save_hangs | 66 of 67 | 1 | 3 | 98% | 11 |
| Wagtail | blocking_modal | 46 of 48 | 3 | 6 | 59% | 11 |
| Wagtail | bounce_back | 45 of 48 | 2 | 7 | 69% | 12 |
| Wagtail | dead_clicks | 41 of 48 | 2 | 4 | 76% | 10 |
| Wagtail | save_error | 48 of 48 | 3 | 3 | 98% | 11 |
| Wagtail | save_hangs | 48 of 48 | 3 | 5 | 71% | 11 |
