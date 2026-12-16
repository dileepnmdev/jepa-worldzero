# Destination rule: variants to cut false alarms

Thresholds T (bits) per site and variant: {'site2 hard dynamic': {'V0 plain': 20.0, 'V1 99th pct': 28.0, 'V2 same button': 20.0, 'V3 known page': 20.0, 'V4 same button + known page': 20.0}, 'site2 hard dynamic2': {'V0 plain': 42.0, 'V1 99th pct': 53.960000000000036, 'V2 same button': 42.0, 'V3 known page': 42.0, 'V4 same button + known page': 42.0}, 'B zoom r40': {'V0 plain': 2.0, 'V1 99th pct': 5.0, 'V2 same button': 2.0, 'V3 known page': 2.0, 'V4 same button + known page': 2.0}, 'B zoom r25': {'V0 plain': 2.0, 'V1 99th pct': 6.0, 'V2 same button': 2.0, 'V3 known page': 2.0, 'V4 same button + known page': 2.0}, 'B 512': {'V0 plain': 1.0, 'V1 99th pct': 6.830000000000041, 'V2 same button': 1.0, 'V3 known page': 1.0, 'V4 same button + known page': 1.0}, 'C': {'V0 plain': 1.0, 'V1 99th pct': 14.0, 'V2 same button': 1.0, 'V3 known page': 1.0, 'V4 same button + known page': 1.0}, 'E': {'V0 plain': 2.949999999999932, 'V1 99th pct': 12.789999999999964, 'V2 same button': 2.949999999999932, 'V3 known page': 2.949999999999932, 'V4 same button + known page': 2.949999999999932}, 'site2 hard': {'V0 plain': 3.0, 'V1 99th pct': 18.539999999999964, 'V2 same button': 3.0, 'V3 known page': 3.0, 'V4 same button + known page': 3.0}}

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| site2 hard dynamic: three rules | 90% | 100% | 90% | 85% | 15% | 100% | **80%** | 67% | 92% | 0.19 | 1 |
| site2 hard dynamic: V0 plain alone | 55% | 100% | 75% | 90% | 75% | 100% | **82%** | 88% | 96% | 0.03 | 2 |
| site2 hard dynamic: three rules + V0 plain | 90% | 100% | 100% | 95% | 75% | 100% | **93%** | 90% | 91% | 0.22 | 1 |
| site2 hard dynamic: V1 99th pct alone | 55% | 100% | 75% | 75% | 15% | 100% | **70%** | 63% | 99% | 0.00 | 2 |
| site2 hard dynamic: three rules + V1 99th pct | 90% | 100% | 100% | 90% | 20% | 100% | **83%** | 70% | 92% | 0.19 | 1 |
| site2 hard dynamic: V2 same button alone | 55% | 100% | 75% | 90% | 60% | 100% | **80%** | 83% | 100% | 0.00 | 2 |
| site2 hard dynamic: three rules + V2 same button | 90% | 100% | 100% | 95% | 60% | 100% | **91%** | 85% | 93% | 0.19 | 1 |
| site2 hard dynamic: V3 known page alone | 55% | 100% | 65% | 80% | 65% | 100% | **78%** | 82% | 96% | 0.03 | 3 |
| site2 hard dynamic: three rules + V3 known page | 90% | 100% | 90% | 85% | 65% | 100% | **88%** | 83% | 91% | 0.22 | 1 |
| site2 hard dynamic: V4 same button + known page alone | 55% | 100% | 65% | 80% | 55% | 100% | **76%** | 78% | 100% | 0.00 | 3 |
| site2 hard dynamic: three rules + V4 same button + known page | 90% | 100% | 90% | 85% | 55% | 100% | **87%** | 80% | 92% | 0.19 | 1 |
| site2 hard dynamic2: three rules | 90% | 100% | 75% | 90% | 25% | 100% | **80%** | 72% | 76% | 0.64 | 2 |
| site2 hard dynamic2: V0 plain alone | 80% | 100% | 85% | 90% | 15% | 80% | **75%** | 62% | 97% | 0.19 | 2 |
| site2 hard dynamic2: three rules + V0 plain | 95% | 100% | 100% | 95% | 40% | 100% | **88%** | 78% | 77% | 0.81 | 1 |
| site2 hard dynamic2: V1 99th pct alone | 60% | 95% | 65% | 85% | 10% | 65% | **63%** | 53% | 99% | 0.06 | 2 |
| site2 hard dynamic2: three rules + V1 99th pct | 95% | 100% | 95% | 95% | 35% | 100% | **87%** | 77% | 77% | 0.69 | 1 |
| site2 hard dynamic2: V2 same button alone | 80% | 100% | 85% | 90% | 10% | 80% | **74%** | 60% | 100% | 0.00 | 2 |
| site2 hard dynamic2: three rules + V2 same button | 95% | 100% | 100% | 95% | 35% | 100% | **88%** | 77% | 78% | 0.64 | 1 |
| site2 hard dynamic2: V3 known page alone | 80% | 100% | 65% | 85% | 15% | 80% | **71%** | 60% | 100% | 0.08 | 3 |
| site2 hard dynamic2: three rules + V3 known page | 95% | 100% | 80% | 90% | 40% | 100% | **84%** | 77% | 78% | 0.69 | 1 |
| site2 hard dynamic2: V4 same button + known page alone | 80% | 100% | 65% | 85% | 10% | 80% | **70%** | 58% | 100% | 0.00 | 3 |
| site2 hard dynamic2: three rules + V4 same button + known page | 95% | 100% | 80% | 90% | 35% | 100% | **83%** | 75% | 77% | 0.64 | 2 |
| B zoom r40: three rules | 95% | 100% | 85% | 75% | 55% | 100% | **85%** | 77% | 89% | 0.50 | 2 |
| B zoom r40: V0 plain alone | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 92% | 0.28 | 2 |
| B zoom r40: three rules + V0 plain | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 85% | 0.75 | 1 |
| B zoom r40: V1 99th pct alone | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 98% | 0.08 | 2 |
| B zoom r40: three rules + V1 99th pct | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 88% | 0.56 | 1 |
| B zoom r40: V2 same button alone | 100% | 95% | 100% | 95% | 100% | 100% | **98%** | 98% | 98% | 0.06 | 2 |
| B zoom r40: three rules + V2 same button | 100% | 100% | 100% | 95% | 100% | 100% | **99%** | 98% | 89% | 0.56 | 2 |
| B zoom r40: V3 known page alone | 80% | 100% | 60% | 45% | 100% | 90% | **79%** | 78% | 93% | 0.19 | 3 |
| B zoom r40: three rules + V3 known page | 95% | 100% | 85% | 75% | 100% | 100% | **92%** | 92% | 86% | 0.69 | 2 |
| B zoom r40: V4 same button + known page alone | 80% | 95% | 60% | 40% | 100% | 85% | **77%** | 75% | 99% | 0.06 | 3 |
| B zoom r40: three rules + V4 same button + known page | 95% | 100% | 85% | 75% | 100% | 100% | **92%** | 92% | 89% | 0.56 | 2 |
| B zoom r25: three rules | 95% | 100% | 75% | 75% | 40% | 95% | **80%** | 70% | 88% | 0.50 | 1 |
| B zoom r25: V0 plain alone | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 96% | 0.19 | 2 |
| B zoom r25: three rules + V0 plain | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 88% | 0.69 | 1 |
| B zoom r25: V1 99th pct alone | 100% | 100% | 95% | 95% | 95% | 90% | **96%** | 93% | 99% | 0.03 | 2 |
| B zoom r25: three rules + V1 99th pct | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 91% | 0.53 | 1 |
| B zoom r25: V2 same button alone | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 99% | 0.00 | 2 |
| B zoom r25: three rules + V2 same button | 100% | 100% | 95% | 95% | 95% | 100% | **98%** | 97% | 90% | 0.50 | 1 |
| B zoom r25: V3 known page alone | 85% | 100% | 75% | 65% | 95% | 90% | **85%** | 83% | 97% | 0.00 | 2 |
| B zoom r25: three rules + V3 known page | 95% | 100% | 85% | 75% | 95% | 95% | **91%** | 88% | 88% | 0.50 | 1 |
| B zoom r25: V4 same button + known page alone | 85% | 100% | 75% | 65% | 95% | 90% | **85%** | 83% | 99% | 0.00 | 3 |
| B zoom r25: three rules + V4 same button + known page | 95% | 100% | 85% | 75% | 95% | 95% | **91%** | 88% | 90% | 0.50 | 1 |
| B 512: three rules | 100% | 100% | 100% | 95% | 55% | 100% | **92%** | 83% | 78% | 0.81 | 1 |
| B 512: V0 plain alone | 100% | 100% | 100% | 100% | 100% | 90% | **98%** | 97% | 95% | 0.42 | 2 |
| B 512: three rules + V0 plain | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.19 | 1 |
| B 512: V1 99th pct alone | 95% | 100% | 100% | 100% | 65% | 35% | **82%** | 67% | 98% | 0.08 | 2 |
| B 512: three rules + V1 99th pct | 100% | 100% | 100% | 100% | 75% | 100% | **96%** | 92% | 78% | 0.89 | 1 |
| B 512: V2 same button alone | 100% | 100% | 100% | 100% | 95% | 90% | **98%** | 95% | 100% | 0.08 | 2 |
| B 512: three rules + V2 same button | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 80% | 0.89 | 1 |
| B 512: V3 known page alone | 90% | 100% | 75% | 80% | 95% | 85% | **88%** | 87% | 96% | 0.14 | 2 |
| B 512: three rules + V3 known page | 100% | 100% | 100% | 95% | 95% | 100% | **98%** | 97% | 78% | 0.94 | 1 |
| B 512: V4 same button + known page alone | 90% | 100% | 75% | 80% | 90% | 85% | **87%** | 85% | 100% | 0.03 | 2 |
| B 512: three rules + V4 same button + known page | 100% | 100% | 100% | 95% | 90% | 100% | **98%** | 95% | 80% | 0.83 | 1 |
| C: three rules | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| C: V0 plain alone | 90% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 96% | 0.39 | 2 |
| C: three rules + V0 plain | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 96% | 0.44 | 1 |
| C: V1 99th pct alone | 75% | 100% | 90% | 100% | 90% | 100% | **92%** | 97% | 100% | 0.03 | 2 |
| C: three rules + V1 99th pct | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 100% | 0.08 | 2 |
| C: V2 same button alone | 85% | 100% | 100% | 100% | 90% | 100% | **96%** | 97% | 99% | 0.06 | 2 |
| C: three rules + V2 same button | 95% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 99% | 0.11 | 1 |
| C: V3 known page alone | 25% | 100% | 35% | 55% | 10% | 5% | **38%** | 23% | 100% | 0.00 | 3 |
| C: three rules + V3 known page | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| C: V4 same button + known page alone | 25% | 100% | 35% | 55% | 10% | 5% | **38%** | 23% | 100% | 0.00 | 3 |
| C: three rules + V4 same button + known page | 90% | 100% | 100% | 90% | 40% | 100% | **87%** | 77% | 100% | 0.06 | 2 |
| E: three rules | 95% | 100% | 95% | 100% | 35% | 100% | **88%** | 78% | 84% | 1.08 | 1 |
| E: V0 plain alone | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 88% | 0.83 | 2 |
| E: three rules + V0 plain | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 77% | 1.86 | 1 |
| E: V1 99th pct alone | 80% | 100% | 70% | 95% | 75% | 100% | **87%** | 90% | 99% | 0.08 | 2 |
| E: three rules + V1 99th pct | 95% | 100% | 95% | 100% | 75% | 100% | **94%** | 92% | 84% | 1.17 | 1 |
| E: V2 same button alone | 100% | 95% | 100% | 100% | 95% | 100% | **98%** | 98% | 98% | 0.14 | 2 |
| E: three rules + V2 same button | 100% | 100% | 100% | 100% | 95% | 100% | **99%** | 98% | 84% | 1.22 | 1 |
| E: V3 known page alone | 85% | 100% | 80% | 65% | 50% | 50% | **72%** | 55% | 98% | 0.17 | 3 |
| E: three rules + V3 known page | 95% | 100% | 95% | 100% | 55% | 100% | **91%** | 85% | 83% | 1.25 | 1 |
| E: V4 same button + known page alone | 85% | 95% | 80% | 65% | 50% | 45% | **70%** | 53% | 100% | 0.00 | 3 |
| E: three rules + V4 same button + known page | 95% | 100% | 95% | 100% | 55% | 100% | **91%** | 85% | 84% | 1.08 | 1 |
| site2 hard: three rules | 80% | 100% | 90% | 85% | 30% | 100% | **81%** | 72% | 94% | 0.25 | 1 |
| site2 hard: V0 plain alone | 95% | 100% | 95% | 100% | 95% | 100% | **98%** | 98% | 92% | 0.36 | 2 |
| site2 hard: three rules + V0 plain | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 88% | 0.61 | 1 |
| site2 hard: V1 99th pct alone | 65% | 100% | 65% | 100% | 95% | 100% | **88%** | 98% | 99% | 0.00 | 2 |
| site2 hard: three rules + V1 99th pct | 85% | 100% | 90% | 100% | 95% | 100% | **95%** | 98% | 94% | 0.25 | 1 |
| site2 hard: V2 same button alone | 95% | 100% | 95% | 100% | 95% | 100% | **98%** | 98% | 100% | 0.03 | 2 |
| site2 hard: three rules + V2 same button | 95% | 100% | 100% | 100% | 95% | 100% | **98%** | 98% | 95% | 0.28 | 1 |
| site2 hard: V3 known page alone | 60% | 100% | 75% | 50% | 55% | 80% | **70%** | 62% | 95% | 0.08 | 3 |
| site2 hard: three rules + V3 known page | 85% | 100% | 100% | 90% | 60% | 100% | **89%** | 83% | 92% | 0.33 | 1 |
| site2 hard: V4 same button + known page alone | 60% | 100% | 75% | 45% | 50% | 70% | **67%** | 55% | 100% | 0.03 | 3 |
| site2 hard: three rules + V4 same button + known page | 85% | 100% | 100% | 85% | 55% | 100% | **88%** | 80% | 95% | 0.28 | 1 |
