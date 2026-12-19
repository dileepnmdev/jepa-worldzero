# Warm-up look vs test look (run 75)

| row | caught (95%) | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | precision | false alarms /100 steps (95%) |
|---|---|---|---|---|---|---|---|---|
| 768x512 warm-up, 768x512 test | 97% (93-99) | 100% | 100% | 83% | 100% | 100% | 99% | 0.06 (0.00-0.14) |
| 512x512 warm-up (73), 768x512 test | 97% (93-99) | 100% | 100% | 83% | 100% | 100% | 99% | 0.06 (0.00-0.14) |
| 512x512 warm-up (74), 768x512 test | 97% (93-99) | 100% | 100% | 83% | 100% | 100% | 99% | 0.06 (0.00-0.14) |
| control: 74 warm-up, 73 test | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 97% | 0.14 (0.03-0.28) |
| reverse: 768x512 warm-up, 512x512 test (73) | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 97% | 0.25 (0.11-0.42) |

Test sessions where the look check turned rule 4 off: 768x512 warm-up, 768x512 test 0 of 207, 512x512 warm-up (73), 768x512 test 207 of 207, 512x512 warm-up (74), 768x512 test 207 of 207, control: 74 warm-up, 73 test 0 of 206, reverse: 768x512 warm-up, 512x512 test (73) 206 of 206

Alarm steps in normal test sessions, by the rule that raised them (a step can have several):

* 768x512 warm-up, 768x512 test: screen unchanged 2
* 512x512 warm-up (73), 768x512 test: screen unchanged 2
* 512x512 warm-up (74), 768x512 test: screen unchanged 2
* control: 74 warm-up, 73 test: clicks did nothing (last: filter) 3, clicks did nothing (last: home) 2, same action repeated 1, screen unchanged 1
* reverse: 768x512 warm-up, 512x512 test (73): clicks did nothing (last: filter) 7, clicks did nothing (last: home) 5, same action repeated 1, screen unchanged 1
