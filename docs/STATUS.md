# Status (plain English)

*Updated by every research run. Last update: 2026-12-18 ~06:20 UTC (continuous run 62).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tested last run's fix for missed popups (learn what each web address normally looks like).
- On the test set where popups had been missed, it caught all of them, with almost no extra false alarms. On five
  website test sets it changed nothing.
- **But** on the brand-new test set (the one that decides), the detector already caught every popup without the fix, so
  it could not show a gain. By our own rule it is **not adopted**; it stays available as an option, switched off.
- Popups are missed rarely anyway (4 of 60 sessions across three fresh test sets).

**Next run:** write up the real-app results on the corrected test data (three test sets together, with error bars),
then choose the next research direction.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
