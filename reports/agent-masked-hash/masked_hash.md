# Screen-hash that ignores always-moving areas (no training), warm-up mask from: all steps

Settings fixed in advance: {'moving_frac': 0.3, 'max_changed': 1, 'n': 3}. Patches marked always-moving (of 64): {'A': 60, 'B (unseen)': 42}.

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Site A: screen-hash | 30% | 100% | 50% | 20% | 40% | 30% | **45%** | 30% | 82% | 0.75 | 1 |
| Site A: ignore moving areas, warm-up | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 46% | 7.83 | 0 |
| Site A: ignore moving areas, online | 70% | 100% | 70% | 50% | 60% | 90% | **73%** | 67% | 51% | 3.92 | 2 |
| Site B (unseen): screen-hash | 60% | 100% | 60% | 60% | 50% | 90% | **70%** | 67% | 77% | 0.75 | 1 |
| Site B (unseen): ignore moving areas, warm-up | 100% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 42% | 8.50 | 0 |
| Site B (unseen): ignore moving areas, online | 60% | 100% | 60% | 80% | 60% | 100% | **77%** | 80% | 45% | 5.25 | 0 |
| Site B (unseen): ignore moving areas, warm-up on A (zero-shot) | 40% | 100% | 50% | 50% | 50% | 40% | **55%** | 47% | 42% | 3.33 | 1 |

## Parameter grid (uses test results; for orientation only)

| Detector | dead_button | blocking_modal | infinite_spinner | silent_fail_toast | bounce_back | busy_but_stuck | All | Hard 3 | Precision | False alarms /100 steps | Median delay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A warm-up frac=0.2 max_changed=0 N=2 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 100% | 2.50 | 0 |
| A warm-up frac=0.2 max_changed=0 N=3 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 100% | 2.50 | 0 |
| A warm-up frac=0.2 max_changed=0 N=4 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 100% | 2.50 | 0 |
| A warm-up frac=0.2 max_changed=1 N=2 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 100% | 2.50 | 0 |
| A warm-up frac=0.2 max_changed=1 N=3 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 100% | 2.50 | 0 |
| A warm-up frac=0.2 max_changed=1 N=4 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 100% | 2.50 | 0 |
| A warm-up frac=0.2 max_changed=2 N=2 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 100% | 2.50 | 0 |
| A warm-up frac=0.2 max_changed=2 N=3 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 100% | 2.50 | 0 |
| A warm-up frac=0.2 max_changed=2 N=4 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 100% | 2.50 | 0 |
| A warm-up frac=0.3 max_changed=0 N=2 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 40% | 8.83 | 0 |
| A warm-up frac=0.3 max_changed=0 N=3 | 90% | 100% | 100% | 100% | 90% | 100% | **97%** | 97% | 51% | 5.75 | 1 |
| A warm-up frac=0.3 max_changed=0 N=4 | 90% | 100% | 100% | 100% | 70% | 100% | **93%** | 90% | 58% | 4.33 | 1 |
| A warm-up frac=0.3 max_changed=1 N=2 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 38% | 10.08 | 0 |
| A warm-up frac=0.3 max_changed=1 N=3 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 46% | 7.83 | 0 |
| A warm-up frac=0.3 max_changed=1 N=4 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 50% | 6.58 | 0 |
| A warm-up frac=0.3 max_changed=2 N=2 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 44% | 8.42 | 0 |
| A warm-up frac=0.3 max_changed=2 N=3 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 48% | 7.42 | 0 |
| A warm-up frac=0.3 max_changed=2 N=4 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 52% | 6.33 | 0 |
| A warm-up frac=0.5 max_changed=0 N=2 | 80% | 100% | 100% | 90% | 80% | 100% | **92%** | 90% | 53% | 5.25 | 1 |
| A warm-up frac=0.5 max_changed=0 N=3 | 60% | 100% | 60% | 70% | 30% | 80% | **67%** | 60% | 70% | 2.08 | 2 |
| A warm-up frac=0.5 max_changed=0 N=4 | 40% | 70% | 50% | 50% | 20% | 60% | **48%** | 43% | 91% | 0.67 | 2 |
| A warm-up frac=0.5 max_changed=1 N=2 | 90% | 100% | 100% | 90% | 80% | 100% | **93%** | 90% | 49% | 5.83 | 1 |
| A warm-up frac=0.5 max_changed=1 N=3 | 60% | 100% | 80% | 70% | 30% | 80% | **70%** | 60% | 66% | 2.58 | 1 |
| A warm-up frac=0.5 max_changed=1 N=4 | 40% | 90% | 70% | 50% | 20% | 60% | **55%** | 43% | 87% | 0.92 | 1 |
| A warm-up frac=0.5 max_changed=2 N=2 | 100% | 100% | 100% | 90% | 80% | 100% | **95%** | 90% | 45% | 6.58 | 1 |
| A warm-up frac=0.5 max_changed=2 N=3 | 70% | 100% | 90% | 70% | 40% | 90% | **77%** | 67% | 60% | 3.08 | 1 |
| A warm-up frac=0.5 max_changed=2 N=4 | 50% | 100% | 80% | 50% | 20% | 60% | **60%** | 43% | 80% | 1.08 | 1 |
| A online max_changed=0 N=2 | 80% | 100% | 80% | 80% | 80% | 90% | **85%** | 83% | 48% | 5.58 | 3 |
| A online max_changed=0 N=3 | 40% | 30% | 50% | 30% | 40% | 80% | **45%** | 50% | 54% | 1.67 | 3 |
| A online max_changed=0 N=4 | 30% | 30% | 20% | 10% | 10% | 60% | **27%** | 27% | 74% | 0.67 | 3 |
| A online max_changed=1 N=2 | 100% | 100% | 100% | 90% | 90% | 90% | **95%** | 90% | 44% | 7.92 | 1 |
| A online max_changed=1 N=3 | 70% | 100% | 70% | 50% | 60% | 90% | **73%** | 67% | 51% | 3.92 | 2 |
| A online max_changed=1 N=4 | 40% | 60% | 40% | 30% | 40% | 60% | **45%** | 43% | 68% | 1.92 | 1 |
| A online max_changed=2 N=2 | 100% | 100% | 100% | 90% | 90% | 100% | **97%** | 93% | 41% | 9.17 | 1 |
| A online max_changed=2 N=3 | 80% | 100% | 80% | 60% | 70% | 100% | **82%** | 77% | 49% | 4.75 | 2 |
| A online max_changed=2 N=4 | 50% | 70% | 50% | 40% | 40% | 60% | **52%** | 47% | 59% | 2.33 | 1 |
| B (unseen) warm-up frac=0.2 max_changed=0 N=2 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 47% | 8.33 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=0 N=3 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 53% | 8.08 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=0 N=4 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 56% | 7.33 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=1 N=2 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 47% | 8.33 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=1 N=3 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 53% | 8.08 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=1 N=4 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 56% | 7.33 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=2 N=2 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 47% | 8.33 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=2 N=3 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 53% | 8.08 | 0 |
| B (unseen) warm-up frac=0.2 max_changed=2 N=4 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 56% | 7.33 | 0 |
| B (unseen) warm-up frac=0.3 max_changed=0 N=2 | 100% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 33% | 10.42 | 0 |
| B (unseen) warm-up frac=0.3 max_changed=0 N=3 | 90% | 100% | 100% | 100% | 70% | 100% | **93%** | 90% | 35% | 8.58 | 0 |
| B (unseen) warm-up frac=0.3 max_changed=0 N=4 | 90% | 90% | 80% | 100% | 50% | 100% | **85%** | 83% | 40% | 5.42 | 0 |
| B (unseen) warm-up frac=0.3 max_changed=1 N=2 | 100% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 40% | 9.00 | 0 |
| B (unseen) warm-up frac=0.3 max_changed=1 N=3 | 100% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 42% | 8.50 | 0 |
| B (unseen) warm-up frac=0.3 max_changed=1 N=4 | 100% | 90% | 100% | 100% | 90% | 100% | **97%** | 97% | 45% | 6.75 | 0 |
| B (unseen) warm-up frac=0.3 max_changed=2 N=2 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 46% | 8.58 | 0 |
| B (unseen) warm-up frac=0.3 max_changed=2 N=3 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 48% | 7.92 | 0 |
| B (unseen) warm-up frac=0.3 max_changed=2 N=4 | 100% | 100% | 100% | 100% | 100% | 100% | **100%** | 100% | 52% | 7.00 | 0 |
| B (unseen) warm-up frac=0.5 max_changed=0 N=2 | 100% | 100% | 70% | 100% | 90% | 100% | **93%** | 97% | 41% | 4.75 | 0 |
| B (unseen) warm-up frac=0.5 max_changed=0 N=3 | 70% | 100% | 40% | 100% | 50% | 90% | **75%** | 80% | 71% | 1.33 | 0 |
| B (unseen) warm-up frac=0.5 max_changed=0 N=4 | 50% | 90% | 30% | 60% | 40% | 90% | **60%** | 63% | 84% | 0.33 | 1 |
| B (unseen) warm-up frac=0.5 max_changed=1 N=2 | 100% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 37% | 7.25 | 0 |
| B (unseen) warm-up frac=0.5 max_changed=1 N=3 | 80% | 100% | 80% | 100% | 80% | 100% | **90%** | 93% | 53% | 3.75 | 0 |
| B (unseen) warm-up frac=0.5 max_changed=1 N=4 | 60% | 90% | 60% | 70% | 60% | 100% | **73%** | 77% | 64% | 1.58 | 0 |
| B (unseen) warm-up frac=0.5 max_changed=2 N=2 | 100% | 100% | 100% | 100% | 90% | 100% | **98%** | 97% | 37% | 8.17 | 0 |
| B (unseen) warm-up frac=0.5 max_changed=2 N=3 | 80% | 100% | 80% | 100% | 80% | 100% | **90%** | 93% | 50% | 4.67 | 0 |
| B (unseen) warm-up frac=0.5 max_changed=2 N=4 | 60% | 90% | 70% | 80% | 60% | 100% | **77%** | 80% | 61% | 1.92 | 0 |
| B (unseen) online max_changed=0 N=2 | 90% | 100% | 80% | 90% | 80% | 100% | **90%** | 90% | 36% | 8.42 | 0 |
| B (unseen) online max_changed=0 N=3 | 50% | 90% | 40% | 60% | 20% | 50% | **52%** | 43% | 37% | 4.08 | 0 |
| B (unseen) online max_changed=0 N=4 | 10% | 80% | 20% | 0% | 10% | 30% | **25%** | 13% | 44% | 1.75 | 0 |
| B (unseen) online max_changed=1 N=2 | 90% | 100% | 100% | 100% | 80% | 100% | **95%** | 93% | 38% | 8.83 | 0 |
| B (unseen) online max_changed=1 N=3 | 60% | 100% | 60% | 80% | 60% | 100% | **77%** | 80% | 45% | 5.25 | 0 |
| B (unseen) online max_changed=1 N=4 | 20% | 100% | 50% | 30% | 40% | 60% | **50%** | 43% | 56% | 2.58 | 0 |
| B (unseen) online max_changed=2 N=2 | 90% | 100% | 100% | 100% | 80% | 100% | **95%** | 93% | 37% | 9.42 | 0 |
| B (unseen) online max_changed=2 N=3 | 60% | 100% | 70% | 80% | 60% | 100% | **78%** | 80% | 43% | 5.75 | 0 |
| B (unseen) online max_changed=2 N=4 | 30% | 100% | 50% | 40% | 50% | 80% | **58%** | 57% | 55% | 3.00 | 1 |
