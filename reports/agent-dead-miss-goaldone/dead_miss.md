# Why dead-button sessions are missed (run 58)

## noisy intents, goal-done labels, seed 56

Rule I1 alarm events on 90 normal test sessions: word overlap 0 (K=8), exact 0 (K=6)

| group | n | goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| missed | 8 | 3.4 | 0.0 | 5.5 | 2.0 | 1.2 | 0.6 | 0.4 | 0.8 | 1.4 | 1.8 | 1.1 | 0.6 | 1.4 | 4.5 | 8.0 |
| caught | 12 | 4.8 | 1.0 | 7.1 | 3.8 | 2.8 | 2.5 | 0.2 | 0.3 | 2.0 | 2.3 | 2.8 | 2.2 | 1.8 | 4.3 | 8.0 |

Missed sessions, one per row:

| goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | False | 3 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 2 | 1 | 2 | 2 | 8 |
| 6 | False | 7 | 3 | 2 | 1 | 1 | 0 | 2 | 2 | 2 | 1 | 1 | 4 | 8 |
| None | None | 13 | 4 | 2 | 1 | 1 | 3 | 2 | 3 | 1 | 1 | 2 | 7 | 8 |
| 5 | False | 6 | 2 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 7 | 8 |
| 5 | False | 6 | 2 | 1 | 0 | 0 | 1 | 1 | 2 | 1 | 0 | 2 | 6 | 8 |
| 2 | False | 3 | 2 | 1 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 1 | 5 | 8 |
| 1 | False | 2 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 2 | 1 | 1 | 2 | 8 |
| 3 | False | 4 | 1 | 1 | 0 | 0 | 1 | 2 | 1 | 0 | 0 | 1 | 3 | 8 |

