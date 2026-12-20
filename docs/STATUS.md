# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~12:00 UTC (continuous run 89).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** added a fourth real app, Wagtail (a free website editor: page tree, text editor, publish button), and
recorded one test set with it.
- **First result:** 98% of stuck sessions caught, 0.08 false alarms per 100 normal steps.
- **Warning sign:** only 55% of alarms fall inside the marked "stuck" stretches (the other apps: 81-98%). Either the
  detector fires at the wrong moments in fault sessions or our stuck markings are too short. Next run checks which,
  then records two more sets.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
