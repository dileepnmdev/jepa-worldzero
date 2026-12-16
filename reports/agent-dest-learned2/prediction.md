# Learned destination model, slice 2: prediction on held-out normal sessions

Retrieval accuracy = share of held-out clicks whose prediction is closest to its own after-screen among 64 (chance 1.6%).

| Setting | model | same as before (control) | button shuffled (control) | mean cosine | held-out clicks |
|---|---|---|---|---|---|
| A (run 37) | 26.0% | 22.0% | 8.6% | 0.278 | 860 |
| B (longer, slower target) | 24.8% | 21.6% | 7.9% | 0.215 | 860 |
| C (B, 128-d) | 17.0% | 20.9% | 5.8% | 0.106 | 860 |

Chosen (best held-out retrieval): **A (run 37)**. Test-site scores: `dest_learned.md` in this folder.
