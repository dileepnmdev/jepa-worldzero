# Per-button rule ignoring always-moving areas

Patches left out in 'masked' mode: {'B': {'patches_masked_of_64': 30}, 'C': {'patches_masked_of_64': 29}, 'E': {'patches_masked_of_64': 13}}.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B: per-button (all) alone | 85% | 100% | 70% | 65% | 15% | 100% | **72%** | 60% | 87% | 0.47 | 3 |
| B: three rules, per-button (all) | 95% | 100% | 85% | 75% | 55% | 100% | **85%** | 77% | 89% | 0.50 | 2 |
| B: per-button (new) alone | 45% | 25% | 65% | 65% | 25% | 100% | **54%** | 63% | 62% | 1.39 | 2 |
| B: three rules, per-button (new) | 90% | 100% | 95% | 85% | 65% | 100% | **89%** | 83% | 74% | 1.42 | 2 |
| B: per-button (masked) alone | 90% | 100% | 75% | 65% | 20% | 40% | **65%** | 42% | 100% | 0.00 | 2 |
| B: three rules, per-button (masked) | 95% | 100% | 85% | 80% | 55% | 95% | **85%** | 77% | 100% | 0.03 | 2 |
| C: per-button (all) alone | 85% | 100% | 95% | 90% | 20% | 100% | **82%** | 70% | 100% | 0.00 | 2 |
| C: three rules, per-button (all) | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| C: per-button (new) alone | 80% | 30% | 75% | 70% | 50% | 100% | **68%** | 73% | 60% | 2.58 | 2 |
| C: three rules, per-button (new) | 95% | 100% | 100% | 100% | 70% | 100% | **94%** | 90% | 68% | 2.64 | 1 |
| C: per-button (masked) alone | 35% | 100% | 65% | 50% | 55% | 70% | **62%** | 58% | 51% | 2.81 | 2 |
| C: three rules, per-button (masked) | 80% | 100% | 100% | 90% | 75% | 90% | **89%** | 85% | 62% | 2.83 | 2 |
| E: per-button (all) alone | 95% | 100% | 95% | 100% | 20% | 100% | **85%** | 73% | 84% | 0.94 | 2 |
| E: three rules, per-button (all) | 95% | 100% | 95% | 100% | 35% | 100% | **88%** | 78% | 84% | 1.08 | 1 |
| E: per-button (new) alone | 60% | 55% | 70% | 75% | 20% | 100% | **63%** | 65% | 65% | 2.14 | 2 |
| E: three rules, per-button (new) | 100% | 100% | 90% | 90% | 45% | 100% | **88%** | 78% | 73% | 2.25 | 1 |
| E: per-button (masked) alone | 95% | 100% | 95% | 100% | 40% | 100% | **88%** | 80% | 68% | 2.22 | 2 |
| E: three rules, per-button (masked) | 95% | 100% | 95% | 100% | 70% | 100% | **93%** | 90% | 69% | 2.31 | 1 |
