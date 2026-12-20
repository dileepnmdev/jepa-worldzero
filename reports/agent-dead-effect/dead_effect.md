# Dead-button clicks: measured screen change vs the button's typical change (run 87)

Rule 2 counts a click as 'did nothing' when ratio < 0.5 and needs 2 such clicks in the last 5 steps.

## Pooled over all seeds

| clicks in | n | unknown button | ratio 0-0.25 | ratio 0.25-0.5 | ratio 0.5-1.0 | ratio 1.0-2.0 | ratio 2.0-inf | counted bad |
|---|---|---|---|---|---|---|---|---|
| missed dead-click windows | 45 | 11 | 19 | 0 | 3 | 8 | 4 | 19 (42%) |
| caught dead-click windows | 175 | 44 | 106 | 0 | 11 | 13 | 1 | 106 (61%) |
| normal sessions | 9022 | 0 | 150 | 0 | 1546 | 6909 | 417 | 150 (2%) |

**missed sessions (26)**: mean stuck steps 4.6, clicks 1.7, counted bad 0.7; with 0 clicks 0, 1 click 13, 2+ clicks but <2 bad 13

**caught sessions (54)**: mean stuck steps 7.7, clicks 3.2, counted bad 2.0; with 0 clicks 0, 1 click 3, 2+ clicks but <2 bad 15

Buttons clicked in missed windows (clicks / not counted bad): crumb:data 11/11, filter-apply 7/3, home 7/7, link:data 5/1, row-link 5/0, next-page 4/4, run-sql 2/0, facet-value 2/0, link:orders 1/0, facet:city 1/0

Share of normal clicks counted 'did nothing', per button: home 0% of 2121, link:orders 0% of 1249, filter-apply 13% of 1134, row-link 0% of 1079, link:data 0% of 603, link:products 0% of 572, next-page 0% of 569, run-sql 0% of 569, facet-value 0% of 551, facet:status 0% of 290, facet:city 0% of 285
