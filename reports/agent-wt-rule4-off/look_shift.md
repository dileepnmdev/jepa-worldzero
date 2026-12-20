# Warm-up look vs test look (run 75), settings {'destination': 0}

| row | caught (95%) | blocking_modal | bounce_back | dead_clicks | save_error | save_hangs | precision | false alarms /100 steps (95%) |
|---|---|---|---|---|---|---|---|---|
| Wagtail 92, rule 4 off | 95% (91-98) | 96% | 96% | 83% | 100% | 100% | 100% | 0.03 (0.00-0.08) |
| Wagtail 93, rule 4 off | 95% (91-98) | 96% | 92% | 88% | 100% | 100% | 99% | 0.06 (0.00-0.14) |

Test sessions where the look check turned rule 4 off: Wagtail 92, rule 4 off 0 of 210, Wagtail 93, rule 4 off 0 of 210

Alarm steps in normal test sessions, by the rule that raised them (a step can have several):

* Wagtail 92, rule 4 off: same action repeated 1
* Wagtail 93, rule 4 off: same action repeated 1, screen unchanged 1
