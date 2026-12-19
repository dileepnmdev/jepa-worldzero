# Warm-up look vs test look (run 75)

| row | caught (95%) | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | precision | false alarms /100 steps (95%) |
|---|---|---|---|---|---|---|---|---|
| random start warm-up, random start test | 91% (86-96) | 92% | 100% | 67% | 100% | 96% | 96% | 0.11 (0.00-0.25) |
| home-start warm-up (73), random-start test | 91% (86-96) | 92% | 100% | 67% | 100% | 96% | 96% | 0.08 (0.00-0.22) |
| home-start warm-up (74), random-start test | 92% (86-96) | 92% | 100% | 71% | 100% | 96% | 93% | 0.19 (0.06-0.36) |
| control: 74 warm-up, 73 test | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 97% | 0.14 (0.03-0.28) |
| reverse: random-start warm-up, home-start test (73) | 95% (91-98) | 100% | 100% | 79% | 100% | 95% | 98% | 0.08 (0.00-0.19) |

Test sessions where the look check turned rule 4 off: random start warm-up, random start test 0 of 208, home-start warm-up (73), random-start test 0 of 208, home-start warm-up (74), random-start test 0 of 208, control: 74 warm-up, 73 test 0 of 206, reverse: random-start warm-up, home-start test (73) 0 of 206

Alarm steps in normal test sessions, by the rule that raised them (a step can have several):

* random start warm-up, random start test: clicks did nothing (last: filter) 2, screen unchanged 2, clicks did nothing 1, clicks did nothing (last: home) 1
* home-start warm-up (73), random-start test: screen unchanged 2, clicks did nothing (last: filter) 1, clicks did nothing (last: home) 1
* home-start warm-up (74), random-start test: clicks did nothing (last: filter) 5, clicks did nothing (last: home) 4, screen unchanged 2, clicks did nothing 1
* control: 74 warm-up, 73 test: clicks did nothing (last: filter) 3, clicks did nothing (last: home) 2, same action repeated 1, screen unchanged 1
* reverse: random-start warm-up, home-start test (73): clicks did nothing (last: filter) 1, same action repeated 1, screen unchanged 1
