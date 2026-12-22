# Late alarms on blocking_modal (run 117)

## Datasette: 23 of 59 caught periods flagged after more than 3 steps

First alarm's rule, all: {'clicks did not lead anywhere expected': 22, 'clicks did nothing': 12, 'screen unchanged': 10, 'clicks did not lead anywhere expected + clicks did nothing': 4, 'same goal for many steps': 4, 'clicks did not lead anywhere expected + clicks did nothing + screen unchanged': 3, 'clicks did nothing + screen unchanged': 2, 'clicks did not lead anywhere expected + clicks did nothing + going back and forth': 1, 'clicks did nothing + same goal for many steps + screen unchanged': 1}

First alarm's rule, late ones: {'screen unchanged': 7, 'clicks did nothing': 6, 'same goal for many steps': 4, 'clicks did not lead anywhere expected + clicks did nothing + screen unchanged': 2, 'clicks did not lead anywhere expected': 2, 'clicks did nothing + same goal for many steps + screen unchanged': 1, 'clicks did not lead anywhere expected + clicks did nothing': 1}

Kinds of the first 3 actions in late ones: {'click': 25, 'navigate': 13, 'key': 11, 'type': 11, 'wait': 7, 'scroll': 2}

| first-3 action in late ones | count |
|---|---|
| navigate:address-bar | 13 |
| key:reload | 11 |
| type:filter-value | 8 |
| wait:None | 7 |
| click:row-link | 4 |
| click:home bad | 3 |
| click:link:orders | 3 |
| click:home | 3 |
| type:sql-editor | 3 |
| click:filter-apply | 2 |

## Wagtail: 19 of 46 caught periods flagged after more than 3 steps

First alarm's rule, all: {'clicks did nothing': 21, 'clicks did nothing + same action repeated': 11, 'screen unchanged': 8, 'going back and forth': 3, 'same action repeated': 3}

First alarm's rule, late ones: {'clicks did nothing': 11, 'screen unchanged': 4, 'going back and forth': 3, 'same action repeated': 1}

Kinds of the first 3 actions in late ones: {'click': 20, 'key': 19, 'type': 11, 'wait': 3, 'scroll': 3, 'navigate': 1}

| first-3 action in late ones | count |
|---|---|
| type:intro | 11 |
| key:reload | 10 |
| key:None | 9 |
| click:page-link | 5 |
| click:page-link bad | 4 |
| click:section bad | 4 |
| click:section | 3 |
| wait:None | 3 |
| scroll:None | 3 |
| click:add-page | 2 |

## Django: 5 of 24 caught periods flagged after more than 3 steps

First alarm's rule, all: {'clicks did not lead anywhere expected': 17, 'screen unchanged': 5, 'going back and forth': 2}

First alarm's rule, late ones: {'screen unchanged': 2, 'going back and forth': 2, 'clicks did not lead anywhere expected': 1}

Kinds of the first 3 actions in late ones: {'type': 5, 'click': 3, 'key': 3, 'scroll': 2, 'navigate': 2}

| first-3 action in late ones | count |
|---|---|
| type:quantity | 5 |
| scroll:None | 2 |
| key:reload | 2 |
| navigate:address-bar | 2 |
| click:home | 1 |
| click:save | 1 |
| key:None | 1 |
| click:result | 1 |
