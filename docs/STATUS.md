# Status (plain English)

*Updated by every research run. Last update: 2026-12-17 ~16:10 UTC (continuous run 55).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** fixed the weakness found last run. The detector reads the agent's notes ("what I'm trying to do") and now
treats "apply the filter" and "try again: apply the filter" as the same goal, because they share most of their words.
- **Tested fairly:** the pass/fail rule was written down before recording a brand-new messy test set.
- **Result on the new set:** dead buttons caught went from 75% to 95% (word-for-word matching: no gain at all). All stuck
  cases: 92% to 98%. False alarms did not go up (0.31 per 100 steps).
- **Adopted** as the detector's default. Older test sets: same or better, no extra false alarms.
- **Caveat:** our test agent's rewordings reuse the same words. A real agent may paraphrase with different words; untested.

**Next run:** test notes that are paraphrased with different words, to see whether this new matching still holds.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
