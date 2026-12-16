# How much warm-up does the detector need?

Hard-case catch rate / false alarms per 100 steps, by number of normal warm-up sessions N:

| Recording | N=0 | N=3 | N=5 | N=10 | N=20 | N=30 |
|---|---|---|---|---|---|---|
| C | 65% / 0.06 | 80% / 0.25 | 80% / 0.06 | 95% / 0.08 | 97% / 0.17 | 97% / 0.11 |
| site2 hard | 62% / 0.25 | 72% / 0.25 | 72% / 0.25 | 87% / 0.25 | 98% / 0.28 | 98% / 0.28 |
| B zoom r25 | 67% / 0.06 | 70% / 0.58 | 70% / 0.53 | 90% / 0.06 | 97% / 0.06 | 97% / 0.06 |
| C varied seed 48 | 25% / 0.11 | 68% / 0.75 | 72% / 0.72 | 88% / 0.67 | 87% / 0.42 | 87% / 0.42 |

## Full table

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C: warm-up 0 sessions (mode all) | 75% | 100% | 90% | 70% | 40% | 85% | **77%** | 65% | 100% | 0.06 | 3 |
| C: warm-up 3 sessions (mode all) | 90% | 100% | 95% | 95% | 45% | 100% | **88%** | 80% | 98% | 0.25 | 2 |
| C: warm-up 5 sessions (mode all) | 90% | 100% | 100% | 95% | 45% | 100% | **88%** | 80% | 98% | 0.06 | 2 |
| C: warm-up 10 sessions (mode all) | 95% | 100% | 100% | 95% | 90% | 100% | **97%** | 95% | 98% | 0.08 | 2 |
| C: warm-up 20 sessions (mode all) | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 96% | 0.17 | 2 |
| C: warm-up 30 sessions (mode all) | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 99% | 0.11 | 2 |
| site2 hard: warm-up 0 sessions (mode all) | 80% | 100% | 85% | 75% | 25% | 85% | **75%** | 62% | 95% | 0.25 | 3 |
| site2 hard: warm-up 3 sessions (mode all) | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 3 |
| site2 hard: warm-up 5 sessions (mode all) | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 3 |
| site2 hard: warm-up 10 sessions (mode all) | 85% | 100% | 90% | 90% | 70% | 100% | **89%** | 87% | 95% | 0.25 | 2 |
| site2 hard: warm-up 20 sessions (mode all) | 85% | 100% | 100% | 100% | 95% | 100% | **97%** | 98% | 95% | 0.28 | 2 |
| site2 hard: warm-up 30 sessions (mode all) | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 95% | 0.28 | 2 |
| B zoom r25: warm-up 0 sessions (mode all) | 75% | 100% | 65% | 75% | 30% | 95% | **73%** | 67% | 97% | 0.06 | 3 |
| B zoom r25: warm-up 3 sessions (mode all) | 95% | 100% | 75% | 75% | 40% | 95% | **80%** | 70% | 89% | 0.58 | 2 |
| B zoom r25: warm-up 5 sessions (mode all) | 100% | 100% | 80% | 75% | 40% | 95% | **82%** | 70% | 89% | 0.53 | 2 |
| B zoom r25: warm-up 10 sessions (mode masked) | 100% | 100% | 85% | 95% | 75% | 100% | **92%** | 90% | 98% | 0.06 | 2 |
| B zoom r25: warm-up 20 sessions (mode masked) | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 97% | 0.06 | 2 |
| B zoom r25: warm-up 30 sessions (mode masked) | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 97% | 0.06 | 2 |
| C varied seed 48: warm-up 0 sessions (mode all) | 30% | 100% | 30% | 30% | 25% | 20% | **39%** | 25% | 83% | 0.11 | 3 |
| C varied seed 48: warm-up 3 sessions (mode all) | 65% | 100% | 65% | 65% | 60% | 80% | **72%** | 68% | 85% | 0.75 | 3 |
| C varied seed 48: warm-up 5 sessions (mode all) | 65% | 100% | 65% | 60% | 75% | 80% | **74%** | 72% | 86% | 0.72 | 3 |
| C varied seed 48: warm-up 10 sessions (mode all) | 75% | 100% | 75% | 85% | 90% | 90% | **86%** | 88% | 90% | 0.67 | 3 |
| C varied seed 48: warm-up 20 sessions (mode all) | 75% | 100% | 80% | 80% | 90% | 90% | **86%** | 87% | 93% | 0.42 | 3 |
| C varied seed 48: warm-up 30 sessions (mode all) | 80% | 100% | 80% | 80% | 90% | 90% | **87%** | 87% | 93% | 0.42 | 3 |
