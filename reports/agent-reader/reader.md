# Scripted robot vs less scripted 'reader' agent (site B)

Sessions: {'scripted 512x512': {'clean': 90, 'trap': 180, 'stuck_steps': 1989}, 'scripted zoom 125%': {'clean': 90, 'trap': 120, 'stuck_steps': 1344}, 'reader 512x512': {'clean': 90, 'trap': 120, 'stuck_steps': 1272}, 'reader zoom 125%': {'clean': 90, 'trap': 120, 'stuck_steps': 1271}}.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| scripted 512x512: screen-hash | 83% | 100% | 63% | 67% | 60% | 93% | **78%** | 73% | 81% | 0.86 | 1 |
| scripted 512x512: per-button + screen-hash | 90% | 100% | 90% | 90% | 70% | 97% | **89%** | 86% | 76% | 1.61 | 1 |
| scripted 512x512: action repetition (k 3, W 4) | 30% | 33% | 40% | 3% | 10% | 20% | **23%** | 11% | 80% | 0.00 | 5 |
| scripted zoom 125%: screen-hash | 30% | 95% | 35% | 45% | 45% | 25% | **46%** | 38% | 79% | 0.39 | 1 |
| scripted zoom 125%: per-button + screen-hash | 45% | 100% | 75% | 65% | 75% | 90% | **75%** | 77% | 72% | 1.25 | 2 |
| scripted zoom 125%: action repetition (k 3, W 4) | 15% | 25% | 15% | 5% | 30% | 15% | **18%** | 17% | 82% | 0.17 | 5 |
| reader 512x512: screen-hash | 75% | 100% | 55% | 85% | 14% | 90% | **73%** | 63% | 94% | 0.19 | 1 |
| reader 512x512: per-button + screen-hash | 95% | 100% | 100% | 100% | 50% | 95% | **92%** | 82% | 87% | 0.56 | 1 |
| reader 512x512: action repetition (k 3, W 4) | 80% | 90% | 80% | 75% | 64% | 100% | **82%** | 80% | 100% | 0.00 | 3 |
| reader zoom 125%: screen-hash | 75% | 80% | 50% | 45% | 8% | 50% | **54%** | 34% | 97% | 0.11 | 1 |
| reader zoom 125%: per-button + screen-hash | 95% | 100% | 85% | 95% | 38% | 100% | **88%** | 78% | 79% | 1.06 | 1 |
| reader zoom 125%: action repetition (k 3, W 4) | 90% | 80% | 85% | 75% | 77% | 95% | **84%** | 82% | 100% | 0.03 | 3 |

## 95% intervals (2,000 bootstrap resamples of sessions)

* scripted 512x512: hard-case recall screen-hash 64% to 82%, per-button + screen-hash 78% to 93%; false alarms 0.58 to 1.14 vs 1.25 to 2.00 per 100 steps
* scripted zoom 125%: hard-case recall screen-hash 26% to 51%, per-button + screen-hash 66% to 87%; false alarms 0.22 to 0.58 vs 0.92 to 1.61 per 100 steps
* reader 512x512: hard-case recall screen-hash 55% to 81%, per-button + screen-hash 75% to 94%; false alarms 0.08 to 0.33 vs 0.33 to 0.81 per 100 steps
* reader zoom 125%: hard-case recall screen-hash 25% to 51%, per-button + screen-hash 72% to 92%; false alarms 0.03 to 0.22 vs 0.78 to 1.39 per 100 steps
