# Scripted robot vs less scripted 'reader' agent (site B)

Sessions: {'reader retry 10%': {'clean': 90, 'trap': 120, 'stuck_steps': 1286}, 'reader retry 25%': {'clean': 90, 'trap': 120, 'stuck_steps': 1237}, 'reader retry 40%': {'clean': 90, 'trap': 120, 'stuck_steps': 1271}}.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| reader retry 10%: screen-hash | 45% | 90% | 55% | 50% | 18% | 55% | **53%** | 41% | 98% | 0.00 | 2 |
| reader retry 10%: per-button + screen-hash | 65% | 100% | 80% | 80% | 29% | 100% | **77%** | 70% | 77% | 0.94 | 2 |
| reader retry 10%: action repetition (k 3, W 4) | 70% | 70% | 45% | 55% | 35% | 75% | **59%** | 55% | 99% | 0.00 | 3 |
| reader retry 25%: screen-hash | 80% | 85% | 55% | 40% | 13% | 80% | **61%** | 44% | 97% | 0.03 | 2 |
| reader retry 25%: per-button + screen-hash | 90% | 100% | 75% | 75% | 33% | 100% | **81%** | 69% | 91% | 0.42 | 2 |
| reader retry 25%: action repetition (k 3, W 4) | 60% | 80% | 75% | 60% | 53% | 70% | **67%** | 61% | 98% | 0.03 | 3 |
| reader retry 40%: screen-hash | 75% | 80% | 50% | 45% | 8% | 50% | **54%** | 34% | 97% | 0.11 | 1 |
| reader retry 40%: per-button + screen-hash | 95% | 100% | 85% | 95% | 38% | 100% | **88%** | 78% | 79% | 1.06 | 1 |
| reader retry 40%: action repetition (k 3, W 4) | 90% | 80% | 85% | 75% | 77% | 95% | **84%** | 82% | 100% | 0.03 | 3 |

## 95% intervals (2,000 bootstrap resamples of sessions)

* reader retry 10%: hard-case recall screen-hash 29% to 55%, per-button + screen-hash 60% to 83%; false alarms 0.00 to 0.00 vs 0.64 to 1.25 per 100 steps
* reader retry 25%: hard-case recall screen-hash 34% to 61%, per-button + screen-hash 60% to 84%; false alarms 0.00 to 0.08 vs 0.22 to 0.64 per 100 steps
* reader retry 40%: hard-case recall screen-hash 25% to 51%, per-button + screen-hash 72% to 92%; false alarms 0.03 to 0.22 vs 0.78 to 1.39 per 100 steps
