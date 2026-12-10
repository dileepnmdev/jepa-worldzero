# Choosing the effect mode per site from normal warm-up sessions only

Choices: {'B': {'warm_up_leave_one_out_alarms': {'all': 11, 'masked': 0, 'new': 34}, 'chosen': 'masked'}, 'C': {'warm_up_leave_one_out_alarms': {'all': 0, 'masked': 31, 'new': 34}, 'chosen': 'all'}, 'E': {'warm_up_leave_one_out_alarms': {'all': 11, 'masked': 25, 'new': 16}, 'chosen': 'all'}, 'B 512': {'warm_up_leave_one_out_alarms': {'all': 6, 'masked': 22, 'new': 54}, 'chosen': 'all'}}

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B: three rules, per-button (all) | 95% | 100% | 85% | 75% | 55% | 100% | **85%** | 77% | 89% | 0.50 | 2 |
| B: three rules, per-button (masked) (chosen) | 95% | 100% | 85% | 80% | 55% | 95% | **85%** | 77% | 100% | 0.03 | 2 |
| B: three rules, per-button (new) | 90% | 100% | 95% | 85% | 65% | 100% | **89%** | 83% | 74% | 1.42 | 2 |
| C: three rules, per-button (all) (chosen) | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| C: three rules, per-button (masked) | 80% | 100% | 100% | 90% | 75% | 90% | **89%** | 85% | 62% | 2.83 | 2 |
| C: three rules, per-button (new) | 95% | 100% | 100% | 100% | 70% | 100% | **94%** | 90% | 68% | 2.64 | 1 |
| E: three rules, per-button (all) (chosen) | 95% | 100% | 95% | 100% | 35% | 100% | **88%** | 78% | 84% | 1.08 | 1 |
| E: three rules, per-button (masked) | 95% | 100% | 95% | 100% | 70% | 100% | **93%** | 90% | 69% | 2.31 | 1 |
| E: three rules, per-button (new) | 100% | 100% | 90% | 90% | 45% | 100% | **88%** | 78% | 73% | 2.25 | 1 |
| B 512: three rules, per-button (all) (chosen) | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 1 |
| B 512: three rules, per-button (masked) | 100% | 100% | 90% | 95% | 55% | 100% | **90%** | 83% | 80% | 1.08 | 1 |
| B 512: three rules, per-button (new) | 100% | 100% | 100% | 95% | 70% | 100% | **94%** | 88% | 53% | 4.39 | 0 |
