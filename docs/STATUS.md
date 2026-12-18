# Status (plain English)

*Updated by every research run. Last update: 2026-12-18 ~18:30 UTC (continuous run 68).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** measured last run's problem (the notes app's content changing over time) and tested one fix.
- **Measured:** on the bad recording, screens really do drift away from what the detector learned at the start. Turning
  the "usual destination" rule off, or learning from sessions spread over time, brings false alarms from about 6 down to
  0.7-0.8 per 100 steps. The first app (Datasette) shows no drift at all.
- **The fix (keep learning while running) failed** our pre-set test: it made the detector miss more problems on the
  practice websites, because it also learned from bad moments. Not adopted.
- **A fresh recording of the notes app behaved well:** 100% caught at 0.83 false alarms per 100 steps. So the bad
  recording looks like an outlier; why it drifted so much is the next question.

**Next run:** compare screenshots from the bad and the good recording to find what changed, then decide on a fix.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
