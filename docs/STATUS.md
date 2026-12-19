# Status (plain English)

*Updated by every research run. Last update: 2026-12-19 ~11:20 UTC (continuous run 77).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** fixed the dark-mode problem, and the fix is now switched on.
- **How it works:** the detector looks at the first 3 screens of each session. If they all look unlike anything it saw
  while learning, the one rule that remembers "where each button leads" sits out that session.
- **Result:** learned in light mode, used in dark mode: 0.06 false alarms per 100 steps (was about 7), 93% of stuck
  sessions still caught.
- **Safety check passed:** on all 14 earlier test sets (3 real apps, practice sites) the results are exactly the same as
  before, so it never switched on by mistake. The pass/fail rule was written down before the test.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Next run:** test other look changes the fix may not notice: a different window size or zoom level.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
