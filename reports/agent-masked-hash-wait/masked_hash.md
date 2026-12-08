# Screen-hash that ignores always-moving areas (no training), warm-up mask from: wait steps

Settings fixed in advance: {'moving_frac': 0.3, 'max_changed': 1, 'n': 3}. Patches marked always-moving (of 64): {'A': 24, 'B (unseen)': 14}.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Site A: screen-hash | 30% | 100% | 50% | 20% | 40% | 30% | **45%** | 30% | 82% | 0.75 | 1 |
| Site A: ignore moving areas, warm-up | 60% | 100% | 80% | 70% | 30% | 80% | **70%** | 60% | 73% | 1.83 | 1 |
| Site A: ignore moving areas, online | 70% | 100% | 70% | 50% | 60% | 90% | **73%** | 67% | 51% | 3.92 | 2 |
| Site B (unseen): screen-hash | 60% | 100% | 60% | 60% | 50% | 90% | **70%** | 67% | 77% | 0.75 | 1 |
| Site B (unseen): ignore moving areas, warm-up | 30% | 100% | 20% | 20% | 30% | 40% | **40%** | 30% | 81% | 0.17 | 1 |
| Site B (unseen): ignore moving areas, online | 60% | 100% | 60% | 80% | 60% | 100% | **77%** | 80% | 45% | 5.25 | 0 |
| Site B (unseen): ignore moving areas, warm-up on A (zero-shot) | 20% | 100% | 10% | 10% | 30% | 30% | **33%** | 23% | 80% | 0.08 | 1 |

## Parameter grid (uses test results; for orientation only)

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A warm-up frac=0.2 max_changed=0 N=2 | 80% | 100% | 90% | 90% | 80% | 100% | **90%** | 90% | 59% | 3.92 | 1 |
| A warm-up frac=0.2 max_changed=0 N=3 | 60% | 100% | 50% | 70% | 30% | 80% | **65%** | 60% | 82% | 1.58 | 3 |
| A warm-up frac=0.2 max_changed=0 N=4 | 40% | 70% | 40% | 40% | 20% | 60% | **45%** | 40% | 93% | 0.42 | 3 |
| A warm-up frac=0.2 max_changed=1 N=2 | 80% | 100% | 100% | 90% | 80% | 100% | **92%** | 90% | 56% | 4.33 | 1 |
| A warm-up frac=0.2 max_changed=1 N=3 | 60% | 100% | 80% | 70% | 30% | 80% | **70%** | 60% | 73% | 1.83 | 1 |
| A warm-up frac=0.2 max_changed=1 N=4 | 40% | 80% | 60% | 50% | 20% | 60% | **52%** | 43% | 91% | 0.50 | 1 |
| A warm-up frac=0.2 max_changed=2 N=2 | 90% | 100% | 100% | 90% | 80% | 100% | **93%** | 90% | 54% | 4.75 | 1 |
| A warm-up frac=0.2 max_changed=2 N=3 | 70% | 100% | 90% | 70% | 40% | 90% | **77%** | 67% | 72% | 1.83 | 1 |
| A warm-up frac=0.2 max_changed=2 N=4 | 50% | 100% | 70% | 50% | 20% | 60% | **58%** | 43% | 92% | 0.67 | 1 |
| A warm-up frac=0.3 max_changed=0 N=2 | 80% | 100% | 90% | 90% | 80% | 100% | **90%** | 90% | 59% | 3.92 | 1 |
| A warm-up frac=0.3 max_changed=0 N=3 | 60% | 100% | 50% | 70% | 30% | 80% | **65%** | 60% | 82% | 1.58 | 3 |
| A warm-up frac=0.3 max_changed=0 N=4 | 40% | 70% | 40% | 40% | 20% | 60% | **45%** | 40% | 93% | 0.42 | 3 |
| A warm-up frac=0.3 max_changed=1 N=2 | 80% | 100% | 100% | 90% | 80% | 100% | **92%** | 90% | 56% | 4.33 | 1 |
| A warm-up frac=0.3 max_changed=1 N=3 | 60% | 100% | 80% | 70% | 30% | 80% | **70%** | 60% | 73% | 1.83 | 1 |
| A warm-up frac=0.3 max_changed=1 N=4 | 40% | 80% | 60% | 50% | 20% | 60% | **52%** | 43% | 91% | 0.50 | 1 |
| A warm-up frac=0.3 max_changed=2 N=2 | 90% | 100% | 100% | 90% | 80% | 100% | **93%** | 90% | 54% | 4.75 | 1 |
| A warm-up frac=0.3 max_changed=2 N=3 | 70% | 100% | 90% | 70% | 40% | 90% | **77%** | 67% | 72% | 1.83 | 1 |
| A warm-up frac=0.3 max_changed=2 N=4 | 50% | 100% | 70% | 50% | 20% | 60% | **58%** | 43% | 92% | 0.67 | 1 |
| A warm-up frac=0.5 max_changed=0 N=2 | 80% | 100% | 90% | 90% | 80% | 100% | **90%** | 90% | 59% | 3.92 | 1 |
| A warm-up frac=0.5 max_changed=0 N=3 | 60% | 100% | 50% | 70% | 30% | 80% | **65%** | 60% | 82% | 1.58 | 3 |
| A warm-up frac=0.5 max_changed=0 N=4 | 40% | 70% | 40% | 40% | 20% | 60% | **45%** | 40% | 93% | 0.42 | 3 |
| A warm-up frac=0.5 max_changed=1 N=2 | 80% | 100% | 100% | 90% | 80% | 100% | **92%** | 90% | 56% | 4.33 | 1 |
| A warm-up frac=0.5 max_changed=1 N=3 | 60% | 100% | 80% | 70% | 30% | 80% | **70%** | 60% | 73% | 1.83 | 1 |
| A warm-up frac=0.5 max_changed=1 N=4 | 40% | 80% | 60% | 50% | 20% | 60% | **52%** | 43% | 91% | 0.50 | 1 |
| A warm-up frac=0.5 max_changed=2 N=2 | 90% | 100% | 100% | 90% | 80% | 100% | **93%** | 90% | 54% | 4.75 | 1 |
| A warm-up frac=0.5 max_changed=2 N=3 | 70% | 100% | 90% | 70% | 40% | 90% | **77%** | 67% | 72% | 1.83 | 1 |
| A warm-up frac=0.5 max_changed=2 N=4 | 50% | 100% | 70% | 50% | 20% | 60% | **58%** | 43% | 92% | 0.67 | 1 |
| A online max_changed=0 N=2 | 80% | 100% | 80% | 80% | 80% | 90% | **85%** | 83% | 48% | 5.58 | 3 |
| A online max_changed=0 N=3 | 40% | 30% | 50% | 30% | 40% | 80% | **45%** | 50% | 54% | 1.67 | 3 |
| A online max_changed=0 N=4 | 30% | 30% | 20% | 10% | 10% | 60% | **27%** | 27% | 74% | 0.67 | 3 |
| A online max_changed=1 N=2 | 100% | 100% | 100% | 90% | 90% | 90% | **95%** | 90% | 44% | 7.92 | 1 |
| A online max_changed=1 N=3 | 70% | 100% | 70% | 50% | 60% | 90% | **73%** | 67% | 51% | 3.92 | 2 |
| A online max_changed=1 N=4 | 40% | 60% | 40% | 30% | 40% | 60% | **45%** | 43% | 68% | 1.92 | 1 |
| A online max_changed=2 N=2 | 100% | 100% | 100% | 90% | 90% | 100% | **97%** | 93% | 41% | 9.17 | 1 |
| A online max_changed=2 N=3 | 80% | 100% | 80% | 60% | 70% | 100% | **82%** | 77% | 49% | 4.75 | 2 |
| A online max_changed=2 N=4 | 50% | 70% | 50% | 40% | 40% | 60% | **52%** | 47% | 59% | 2.33 | 1 |
| B (unseen) warm-up frac=0.2 max_changed=0 N=2 | 90% | 100% | 40% | 100% | 70% | 100% | **83%** | 90% | 53% | 2.58 | 1 |
| B (unseen) warm-up frac=0.2 max_changed=0 N=3 | 60% | 100% | 30% | 90% | 50% | 80% | **68%** | 73% | 84% | 0.67 | 1 |
| B (unseen) warm-up frac=0.2 max_changed=0 N=4 | 50% | 90% | 10% | 40% | 30% | 60% | **47%** | 43% | 88% | 0.08 | 2 |
| B (unseen) warm-up frac=0.2 max_changed=1 N=2 | 100% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 45% | 4.75 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=1 N=3 | 80% | 100% | 60% | 100% | 70% | 100% | **85%** | 90% | 77% | 1.00 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=1 N=4 | 60% | 90% | 50% | 50% | 40% | 100% | **65%** | 63% | 85% | 0.25 | 1 |
| B (unseen) warm-up frac=0.2 max_changed=2 N=2 | 100% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 42% | 5.92 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=2 N=3 | 80% | 100% | 80% | 100% | 70% | 100% | **88%** | 90% | 75% | 1.17 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=2 N=4 | 60% | 90% | 60% | 50% | 40% | 100% | **67%** | 63% | 84% | 0.25 | 0 |
| B (unseen) warm-up frac=0.3 max_changed=0 N=2 | 50% | 100% | 20% | 60% | 50% | 40% | **53%** | 50% | 61% | 1.17 | 2 |
| B (unseen) warm-up frac=0.3 max_changed=0 N=3 | 10% | 100% | 10% | 20% | 30% | 10% | **30%** | 20% | 82% | 0.17 | 2 |
| B (unseen) warm-up frac=0.3 max_changed=0 N=4 | 0% | 90% | 10% | 0% | 30% | 0% | **22%** | 10% | 87% | 0.00 | 1 |
| B (unseen) warm-up frac=0.3 max_changed=1 N=2 | 70% | 100% | 50% | 80% | 60% | 90% | **75%** | 77% | 55% | 2.33 | 2 |
| B (unseen) warm-up frac=0.3 max_changed=1 N=3 | 30% | 100% | 20% | 20% | 30% | 40% | **40%** | 30% | 81% | 0.17 | 1 |
| B (unseen) warm-up frac=0.3 max_changed=1 N=4 | 10% | 90% | 20% | 0% | 30% | 0% | **25%** | 10% | 83% | 0.08 | 1 |
| B (unseen) warm-up frac=0.3 max_changed=2 N=2 | 100% | 100% | 70% | 100% | 80% | 100% | **92%** | 93% | 47% | 4.17 | 1 |
| B (unseen) warm-up frac=0.3 max_changed=2 N=3 | 70% | 100% | 50% | 100% | 50% | 100% | **78%** | 83% | 81% | 0.83 | 1 |
| B (unseen) warm-up frac=0.3 max_changed=2 N=4 | 60% | 90% | 20% | 50% | 30% | 100% | **58%** | 60% | 85% | 0.17 | 1 |
| B (unseen) warm-up frac=0.5 max_changed=0 N=2 | 30% | 100% | 10% | 10% | 40% | 0% | **32%** | 17% | 69% | 0.50 | 2 |
| B (unseen) warm-up frac=0.5 max_changed=0 N=3 | 0% | 90% | 0% | 0% | 10% | 0% | **17%** | 3% | 77% | 0.00 | 2 |
| B (unseen) warm-up frac=0.5 max_changed=0 N=4 | 0% | 90% | 0% | 0% | 10% | 0% | **17%** | 3% | 100% | 0.00 | 2 |
| B (unseen) warm-up frac=0.5 max_changed=1 N=2 | 40% | 100% | 30% | 20% | 60% | 0% | **42%** | 27% | 67% | 0.67 | 2 |
| B (unseen) warm-up frac=0.5 max_changed=1 N=3 | 10% | 90% | 10% | 0% | 30% | 0% | **23%** | 10% | 82% | 0.00 | 2 |
| B (unseen) warm-up frac=0.5 max_changed=1 N=4 | 0% | 90% | 10% | 0% | 30% | 0% | **22%** | 10% | 93% | 0.00 | 1 |
| B (unseen) warm-up frac=0.5 max_changed=2 N=2 | 50% | 100% | 30% | 40% | 60% | 0% | **47%** | 33% | 59% | 1.00 | 2 |
| B (unseen) warm-up frac=0.5 max_changed=2 N=3 | 20% | 100% | 20% | 10% | 30% | 0% | **30%** | 13% | 86% | 0.00 | 1 |
| B (unseen) warm-up frac=0.5 max_changed=2 N=4 | 0% | 90% | 20% | 0% | 30% | 0% | **23%** | 10% | 93% | 0.00 | 1 |
| B (unseen) online max_changed=0 N=2 | 90% | 100% | 80% | 90% | 80% | 100% | **90%** | 90% | 36% | 8.42 | 0 |
| B (unseen) online max_changed=0 N=3 | 50% | 90% | 40% | 60% | 20% | 50% | **52%** | 43% | 37% | 4.08 | 0 |
| B (unseen) online max_changed=0 N=4 | 10% | 80% | 20% | 0% | 10% | 30% | **25%** | 13% | 44% | 1.75 | 0 |
| B (unseen) online max_changed=1 N=2 | 90% | 100% | 100% | 100% | 80% | 100% | **95%** | 93% | 38% | 8.83 | 0 |
| B (unseen) online max_changed=1 N=3 | 60% | 100% | 60% | 80% | 60% | 100% | **77%** | 80% | 45% | 5.25 | 0 |
| B (unseen) online max_changed=1 N=4 | 20% | 100% | 50% | 30% | 40% | 60% | **50%** | 43% | 56% | 2.58 | 0 |
| B (unseen) online max_changed=2 N=2 | 90% | 100% | 100% | 100% | 80% | 100% | **95%** | 93% | 37% | 9.42 | 0 |
| B (unseen) online max_changed=2 N=3 | 60% | 100% | 70% | 80% | 60% | 100% | **78%** | 80% | 43% | 5.75 | 0 |
| B (unseen) online max_changed=2 N=4 | 30% | 100% | 50% | 40% | 50% | 80% | **58%** | 57% | 55% | 3.00 | 1 |
