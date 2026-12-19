# Warm-up look vs test look (run 75)

| row | caught (95%) | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | precision | false alarms /100 steps (95%) |
|---|---|---|---|---|---|---|---|---|
| dark 76 warm-up, dark 76 test | 94% (90-97) | 100% | 100% | 71% | 100% | 100% | 97% | 0.11 (0.03-0.22) |
| light 73 warm-up, dark 76 test | 97% (93-99) | 100% | 100% | 83% | 100% | 100% | 36% | 6.92 (6.08-7.72) |
| light 74 warm-up, dark 76 test | 97% (93-99) | 100% | 100% | 83% | 100% | 100% | 36% | 6.92 (6.08-7.72) |
| control: light 73 on light 73 | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 98% | 0.08 (0.00-0.19) |
| control: light 74 warm-up, light 73 test | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 97% | 0.14 (0.03-0.28) |
| reverse: dark 76 warm-up, light 73 test | 96% (91-99) | 100% | 100% | 83% | 100% | 95% | 43% | 7.11 (6.28-7.94) |

Alarm steps in normal test sessions, by the rule that raised them (a step can have several):

* dark 76 warm-up, dark 76 test: screen unchanged 2, clicks did not lead anywhere expected (last: filter) 2, clicks did not lead anywhere expected (last: home) 2, clicks did not lead anywhere expected (last: add-order) 1, clicks did not lead anywhere expected (last: link:orders) 1
* light 73 warm-up, dark 76 test: clicks did not lead anywhere expected (last: home) 209, clicks did not lead anywhere expected (last: link:customers) 80, clicks did not lead anywhere expected (last: result) 67, clicks did not lead anywhere expected (last: search) 47, clicks did not lead anywhere expected (last: link:orders) 46, clicks did not lead anywhere expected 21, clicks did not lead anywhere expected (last: add-order) 19, clicks did not lead anywhere expected (last: filter) 16, clicks did not lead anywhere expected (last: enter) 14, clicks did not lead anywhere expected (last: customer) 11, screen unchanged 2, clicks did not lead anywhere expected (last: address-bar) 1
* light 74 warm-up, dark 76 test: clicks did not lead anywhere expected (last: home) 209, clicks did not lead anywhere expected (last: link:customers) 80, clicks did not lead anywhere expected (last: result) 67, clicks did not lead anywhere expected (last: search) 47, clicks did not lead anywhere expected (last: link:orders) 46, clicks did not lead anywhere expected 21, clicks did not lead anywhere expected (last: add-order) 19, clicks did not lead anywhere expected (last: filter) 16, clicks did not lead anywhere expected (last: enter) 14, clicks did not lead anywhere expected (last: customer) 11, screen unchanged 2, clicks did not lead anywhere expected (last: address-bar) 1
* control: light 73 on light 73: clicks did nothing (last: filter) 1, same action repeated 1, screen unchanged 1
* control: light 74 warm-up, light 73 test: clicks did nothing (last: filter) 3, clicks did nothing (last: home) 2, same action repeated 1, screen unchanged 1
* reverse: dark 76 warm-up, light 73 test: clicks did not lead anywhere expected (last: home) 226, clicks did not lead anywhere expected (last: link:customers) 99, clicks did not lead anywhere expected (last: result) 78, clicks did not lead anywhere expected (last: link:orders) 44, clicks did not lead anywhere expected (last: search) 42, clicks did not lead anywhere expected (last: filter) 26, clicks did not lead anywhere expected (last: add-order) 18, clicks did not lead anywhere expected 17, clicks did not lead anywhere expected (last: customer) 17, clicks did not lead anywhere expected (last: enter) 11, clicks did nothing (last: filter) 1, same action repeated 1, screen unchanged 1
