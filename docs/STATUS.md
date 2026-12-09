# Status (plain English)

*Updated by every research run. Last update: 2026-12-09 ~22:00 UTC (continuous run 22).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`.

**This run:** repeated the latest tests on two other practice websites.
- **The three simple rules together** reach the same level there: 77–78% of hard stuck cases,
  with no extra false alarms from the third rule.
- **The "going round in circles" rule** helped much less on those sites, and on one of them it
  raised false alarms about 28-fold. So it shouldn't be switched on by default.
- False alarm levels differ a lot from site to site (0.06 vs 1.08 per 100 steps). The reason
  isn't checked yet.

**Best simple detector:** the three rules together. Next I'll package it as one small,
tested piece of code, as the baseline any AI model has to beat.

**Overall picture:** simple rules are still the best detectors in our tests. Our AI world model
doesn't beat them yet, and the test that could change that (a pretrained model) is blocked.

**Needs you (one of these):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
