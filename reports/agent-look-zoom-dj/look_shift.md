# Warm-up look vs test look (run 75)

| row | caught (95%) | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | precision | false alarms /100 steps (95%) |
|---|---|---|---|---|---|---|---|---|
| zoom 77 warm-up, zoom 77 test | 93% (88-97) | 92% | 100% | 79% | 100% | 96% | 99% | 0.06 (0.00-0.14) |
| light 73 warm-up (zoom 1), zoom 77 test | 93% (88-97) | 92% | 100% | 79% | 100% | 96% | 97% | 0.33 (0.08-0.64) |
| light 74 warm-up (zoom 1), zoom 77 test | 93% (88-97) | 92% | 100% | 79% | 100% | 96% | 97% | 0.33 (0.08-0.64) |
| control: 74 warm-up, 73 test | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 97% | 0.14 (0.03-0.28) |
| reverse: zoom 77 warm-up, 73 test | 96% (91-99) | 100% | 100% | 83% | 100% | 95% | 98% | 0.08 (0.00-0.19) |

Test sessions where the look check turned rule 4 off: zoom 77 warm-up, zoom 77 test 0 of 208, light 73 warm-up (zoom 1), zoom 77 test 200 of 208, light 74 warm-up (zoom 1), zoom 77 test 200 of 208, control: 74 warm-up, 73 test 0 of 206, reverse: zoom 77 warm-up, 73 test 205 of 206

Alarm steps in normal test sessions, by the rule that raised them (a step can have several):

* zoom 77 warm-up, zoom 77 test: screen unchanged 2
* light 73 warm-up (zoom 1), zoom 77 test: clicks did not lead anywhere expected (last: home) 9, clicks did not lead anywhere expected 4, clicks did not lead anywhere expected (last: result) 3, screen unchanged 2, clicks did not lead anywhere expected (last: link:customers) 2, clicks did not lead anywhere expected (last: link:orders) 1, clicks did not lead anywhere expected (last: filter) 1, clicks did not lead anywhere expected (last: add-order) 1
* light 74 warm-up (zoom 1), zoom 77 test: clicks did not lead anywhere expected (last: home) 9, clicks did not lead anywhere expected 4, clicks did not lead anywhere expected (last: result) 3, screen unchanged 2, clicks did not lead anywhere expected (last: link:customers) 2, clicks did not lead anywhere expected (last: link:orders) 1, clicks did not lead anywhere expected (last: filter) 1, clicks did not lead anywhere expected (last: add-order) 1
* control: 74 warm-up, 73 test: clicks did nothing (last: filter) 3, clicks did nothing (last: home) 2, same action repeated 1, screen unchanged 1
* reverse: zoom 77 warm-up, 73 test: clicks did nothing (last: filter) 1, same action repeated 1, screen unchanged 1
