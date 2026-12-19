# Warm-up look vs test look (run 75)

| row | caught (95%) | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | precision | false alarms /100 steps (95%) |
|---|---|---|---|---|---|---|---|---|
| linger warm-up, linger test | 93% (89-97) | 96% | 96% | 83% | 91% | 100% | 62% | 2.06 (1.64-2.50) |
| home-start warm-up (73), linger test | 92% (87-97) | 96% | 96% | 83% | 87% | 100% | 66% | 1.28 (1.00-1.56) |
| home-start warm-up (74), linger test | 93% (89-97) | 96% | 96% | 83% | 91% | 100% | 64% | 1.36 (1.08-1.64) |
| control: 74 warm-up, 73 test | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 97% | 0.14 (0.03-0.28) |
| reverse: linger warm-up, home-start test (73) | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 94% | 0.42 (0.22-0.64) |

Test sessions where the look check turned rule 4 off: linger warm-up, linger test 0 of 209, home-start warm-up (73), linger test 19 of 209, home-start warm-up (74), linger test 0 of 209, control: 74 warm-up, 73 test 0 of 206, reverse: linger warm-up, home-start test (73) 0 of 206

Alarm steps in normal test sessions, by the rule that raised them (a step can have several):

* linger warm-up, linger test: screen unchanged 46, clicks did nothing (last: link:orders) 24, same action repeated 17, clicks did nothing (last: home) 10, clicks did nothing (last: filter) 10, clicks did nothing (last: search) 8, clicks did nothing (last: enter) 4, clicks did nothing (last: add-order) 3, clicks did nothing (last: link:customers) 3, clicks did nothing (last: result) 2, clicks did nothing (last: customer) 2, clicks did nothing 2, clicks did nothing (last: item) 1
* home-start warm-up (73), linger test: screen unchanged 46, same action repeated 17
* home-start warm-up (74), linger test: screen unchanged 46, same action repeated 17, clicks did nothing (last: filter) 3, clicks did nothing (last: home) 2
* control: 74 warm-up, 73 test: clicks did nothing (last: filter) 3, clicks did nothing (last: home) 2, same action repeated 1, screen unchanged 1
* reverse: linger warm-up, home-start test (73): clicks did nothing (last: link:orders) 11, clicks did nothing (last: filter) 5, clicks did nothing (last: home) 3, clicks did nothing (last: link:customers) 3, clicks did nothing (last: search) 3, clicks did nothing (last: enter) 3, same action repeated 1, clicks did nothing 1, screen unchanged 1
