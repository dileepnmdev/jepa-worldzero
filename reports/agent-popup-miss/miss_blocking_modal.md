# Why blocking_modal sessions are missed (run 61)

## noisy intents, goal-done labels, seed 56

Rule I1 alarm events on 90 normal test sessions: word overlap 0 (K=8), exact 0 (K=6)

| group | n | goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| missed | 4 | 5.0 | 0.0 | 9.8 | 3.0 | 1.2 | 0.5 | 0.5 | 0.8 | 4.2 | 2.2 | 2.0 | 0.5 | 1.2 | 3.8 | 8.0 |
| caught | 16 | 4.4 | 0.6 | 11.1 | 4.2 | 3.1 | 2.2 | 0.9 | 1.2 | 3.6 | 2.1 | 4.2 | 1.7 | 2.0 | 5.9 | 8.0 |

Missed sessions, one per row:

| goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | False | 9 | 2 | 1 | 1 | 0 | 2 | 4 | 2 | 2 | 1 | 1 | 3 | 8 |
| 5 | False | 8 | 2 | 1 | 0 | 1 | 0 | 4 | 2 | 2 | 0 | 1 | 3 | 8 |
| None | None | 10 | 3 | 1 | 0 | 0 | 1 | 4 | 2 | 2 | 0 | 1 | 4 | 8 |
| 8 | False | 12 | 5 | 2 | 1 | 1 | 0 | 5 | 3 | 2 | 1 | 2 | 5 | 8 |

## intents, goal-done labels, seed 57

Rule I1 alarm events on 90 normal test sessions: word overlap 0 (K=8), exact 1 (K=6)

| group | n | goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| missed | 0 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| caught | 20 | 3.6 | 0.6 | 11.0 | 4.0 | 2.9 | 2.0 | 0.9 | 1.6 | 3.3 | 2.2 | 4.3 | 1.6 | 2.0 | 7.1 | 8.0 |

Missed sessions, one per row:

| goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

