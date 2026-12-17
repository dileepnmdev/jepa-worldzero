# Status (plain English)

*Updated by every research run. Last update: 2026-12-17 ~23:50 UTC (continuous run 59).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** fixed last run's problem in our test recordings. A "dead button" session now stops counting as stuck once
the test agent gets to its goal another way, by typing the page address. Re-recorded fresh test data with the fix.
- Only the dead-button sessions changed, as expected (their stuck stretch is now about 6 steps, not 11).
- **With honest labels:** the detector catches 60% of dead-button problems and 90% of all problems, with very few false
  alarms (0.14 per 100 steps).
- **Correction:** reading the agent's notes did not help here at all. The gains reported in runs 53-57 were mostly caused
  by the faulty labels. The note-reading stays switched on because it never caused false alarms, but its benefit is now unproven.

**Next run:** re-check the original note-reading result (cleaner notes) on honest labels, then move on.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
