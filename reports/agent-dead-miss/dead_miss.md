# Why dead-button sessions are missed (run 58)

## noisy intents, seed 53

Rule I1 alarm events on 90 normal test sessions: word overlap 0 (K=6), exact 0 (K=6)

| group | n | goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| missed | 1 | 5.0 | 0.0 | 9.0 | 3.0 | 2.0 | 2.0 | 2.0 | 1.0 | 2.0 | 2.0 | 2.0 | 1.0 | 2.0 | 4.0 | 6.0 |
| caught | 19 | 4.5 | 0.6 | 10.6 | 4.6 | 3.1 | 2.2 | 0.8 | 0.7 | 3.4 | 2.7 | 2.5 | 1.9 | 1.9 | 6.1 | 6.0 |

Missed sessions, one per row:

| goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | False | 9 | 3 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 4 | 6 |

## paraphrased intents, seed 55

Rule I1 alarm events on 90 normal test sessions: word overlap 0 (K=6), exact 0 (K=6)

| group | n | goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| missed | 8 | 2.5 | 0.0 | 10.1 | 3.2 | 2.0 | 1.0 | 0.6 | 1.0 | 3.8 | 2.6 | 1.6 | 1.0 | 1.6 | 3.8 | 6.0 |
| caught | 12 | 4.4 | 0.8 | 9.9 | 4.2 | 2.9 | 1.6 | 0.6 | 0.6 | 3.1 | 2.5 | 2.4 | 1.3 | 1.8 | 5.0 | 6.0 |

Missed sessions, one per row:

| goal_nav | caught_before_goal_nav | steps | clicks | clicks_known | clicks_low_effect | waits_scrolls | typing | navigate | distinct_buttons | max_unchanged_run | max_bad_clicks | max_same_action | max_intent_run | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | False | 14 | 5 | 2 | 1 | 0 | 1 | 6 | 3 | 1 | 1 | 2 | 4 | 6 |
| None | None | 13 | 4 | 3 | 1 | 2 | 2 | 4 | 3 | 2 | 1 | 1 | 3 | 6 |
| 3 | False | 8 | 2 | 1 | 1 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 4 | 6 |
| 1 | False | 8 | 1 | 1 | 1 | 1 | 0 | 4 | 1 | 2 | 1 | 2 | 5 | 6 |
| 6 | False | 8 | 3 | 2 | 1 | 0 | 1 | 2 | 3 | 2 | 1 | 2 | 4 | 6 |
| None | None | 10 | 3 | 2 | 1 | 0 | 3 | 4 | 3 | 2 | 1 | 1 | 3 | 6 |
| 2 | False | 9 | 3 | 2 | 1 | 0 | 0 | 4 | 3 | 2 | 1 | 1 | 3 | 6 |
| 2 | False | 11 | 5 | 3 | 1 | 0 | 0 | 4 | 3 | 1 | 1 | 2 | 4 | 6 |

