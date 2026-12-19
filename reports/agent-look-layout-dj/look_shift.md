# Warm-up look vs test look (run 75), settings {'look_layout': 1}

| row | caught (95%) | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | precision | false alarms /100 steps (95%) |
|---|---|---|---|---|---|---|---|---|
| zoom 77 warm-up, zoom 77 test | 93% (88-97) | 92% | 100% | 79% | 100% | 96% | 99% | 0.06 (0.00-0.14) |
| light 73 warm-up (zoom 1), zoom 77 test | 93% (88-97) | 92% | 100% | 79% | 100% | 96% | 99% | 0.06 (0.00-0.14) |
| light 74 warm-up (zoom 1), zoom 77 test | 93% (88-97) | 92% | 100% | 79% | 100% | 96% | 99% | 0.06 (0.00-0.14) |
| dark 76 warm-up, dark 76 test | 94% (90-97) | 100% | 100% | 71% | 100% | 100% | 97% | 0.11 (0.03-0.22) |
| light 73 warm-up, dark 76 test | 93% (88-97) | 100% | 100% | 67% | 100% | 100% | 99% | 0.06 (0.00-0.14) |
| reverse: dark 76 warm-up, light 73 test | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 98% | 0.08 (0.00-0.19) |
| control: 74 warm-up, 73 test | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 97% | 0.14 (0.03-0.28) |
| control: 73 on 73 | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 98% | 0.08 (0.00-0.19) |

Test sessions where the look check turned rule 4 off: zoom 77 warm-up, zoom 77 test 0 of 208, light 73 warm-up (zoom 1), zoom 77 test 208 of 208, light 74 warm-up (zoom 1), zoom 77 test 208 of 208, dark 76 warm-up, dark 76 test 0 of 208, light 73 warm-up, dark 76 test 208 of 208, reverse: dark 76 warm-up, light 73 test 206 of 206, control: 74 warm-up, 73 test 0 of 206, control: 73 on 73 0 of 206

Alarm steps in normal test sessions, by the rule that raised them (a step can have several):

* zoom 77 warm-up, zoom 77 test: screen unchanged 2
* light 73 warm-up (zoom 1), zoom 77 test: screen unchanged 2
* light 74 warm-up (zoom 1), zoom 77 test: screen unchanged 2
* dark 76 warm-up, dark 76 test: screen unchanged 2, clicks did not lead anywhere expected (last: filter) 2, clicks did not lead anywhere expected (last: home) 2, clicks did not lead anywhere expected (last: add-order) 1, clicks did not lead anywhere expected (last: link:orders) 1
* light 73 warm-up, dark 76 test: screen unchanged 2
* reverse: dark 76 warm-up, light 73 test: clicks did nothing (last: filter) 1, same action repeated 1, screen unchanged 1
* control: 74 warm-up, 73 test: clicks did nothing (last: filter) 3, clicks did nothing (last: home) 2, same action repeated 1, screen unchanged 1
* control: 73 on 73: clicks did nothing (last: filter) 1, same action repeated 1, screen unchanged 1
