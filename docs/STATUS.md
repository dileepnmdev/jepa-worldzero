# Status (plain English)

*Updated by every research run. Last update: 2026-12-17 ~17:50 UTC (continuous run 56).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** stress test of last run's improvement. The test agent now sometimes describes its goal in different words
("count orders per city" instead of "group orders by city").
- **It still helps:** dead buttons caught went from 50% (without reading notes) to 75%; all stuck cases 90% to 96%.
  False alarms almost unchanged (0.31 to 0.33 per 100 steps).
- **Smaller gain than before**, because some paraphrases share too few words to be recognised as the same goal.

**Next run:** try also comparing notes by letter groups (catches "group by" vs "groups"), with the pass/fail rule
written down in advance and a fresh recording.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
