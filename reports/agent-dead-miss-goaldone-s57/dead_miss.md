# Why dead-button sessions are missed (run 58)

## intents, goal-done labels, seed 57

Rule I1 alarm events on 90 normal test sessions: word overlap 0 (K=8), exact 1 (K=6)

| group | n | goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| missed | 4 | 3.0 | 0.0 | 5.2 | 1.8 | 1.5 | 0.8 | 0.8 | 0.5 | 1.5 | 1.8 | 1.2 | 0.8 | 1.5 | 3.5 | 8.0 |
| caught | 16 | 4.7 | 1.0 | 6.9 | 3.5 | 2.6 | 2.1 | 0.8 | 0.4 | 1.6 | 2.4 | 2.9 | 1.9 | 1.8 | 5.8 | 8.0 |

Missed sessions, one per row:

| goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | False | 7 | 2 | 2 | 1 | 3 | 0 | 2 | 2 | 1 | 1 | 1 | 4 | 8 |
| 1 | False | 2 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 2 | 8 |
| None | None | 9 | 3 | 2 | 1 | 0 | 2 | 2 | 3 | 2 | 1 | 2 | 5 | 8 |
| 2 | False | 3 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 2 | 1 | 2 | 3 | 8 |

