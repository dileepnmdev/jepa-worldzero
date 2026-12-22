# Dead-button clicks: measured screen change vs the button's typical change (run 87)

Rule 2 counts a click as 'did nothing' when ratio < 0.5 and needs 2 such clicks in the last 5 steps.

## Pooled over all seeds

| clicks in | n | unknown button | ratio 0-0.25 | ratio 0.25-0.5 | ratio 0.5-1.0 | ratio 1.0-2.0 | ratio 2.0-inf | counted bad |
|---|---|---|---|---|---|---|---|---|
| missed dead-click windows | 72 | 17 | 25 | 0 | 6 | 15 | 9 | 25 (35%) |
| caught dead-click windows | 228 | 58 | 131 | 0 | 18 | 17 | 4 | 131 (57%) |
| normal sessions | 11290 | 0 | 150 | 0 | 1885 | 8718 | 537 | 150 (1%) |

**missed sessions (40)**: mean stuck steps 4.7, clicks 1.8, counted bad 0.6; with 0 clicks 0, 1 click 18, 2+ clicks but <2 bad 22

**caught sessions (60)**: mean stuck steps 7.4, clicks 3.8, counted bad 2.2; with 0 clicks 0, 1 click 1, 2+ clicks but <2 bad 15

Buttons clicked in missed windows (clicks / not counted bad): crumb:data 17/17, home 14/14, filter-apply 10/6, next-page 9/9, link:data 6/1, row-link 5/0, link:orders 5/0, run-sql 3/0, facet:city 1/0, facet-value 1/0, facet:status 1/0

Share of normal clicks counted 'did nothing', per button: home 0% of 2663, link:orders 0% of 1523, filter-apply 11% of 1426, row-link 0% of 1361, link:data 0% of 764, link:products 0% of 746, run-sql 0% of 715, facet-value 0% of 693, next-page 0% of 684, facet:city 0% of 372, facet:status 0% of 343
