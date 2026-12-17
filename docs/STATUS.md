# Status (plain English)

*Updated by every research run. Last update: 2026-12-17 ~13:45 UTC (continuous run 54).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** stress-tested last run's win (reading the agent's notes). We made the test agent's notes much messier:
reworded more often, "try again: ..." on retries, switching goals more.
- **The gain mostly shrinks:** dead buttons caught went from 65% to only 70% with the notes (last run: 60% to 85%).
  Matching just the first three words of each note helps a bit (75%). Still no extra false alarms.
- **What it means:** the idea works, but only if the detector can tell that "apply the filter" and "try again: apply
  the filter" are the same goal. The current check compares notes word for word, which is too strict for real agents.

**Next run:** a looser comparison (do two notes share most of their words?), decided before seeing new data, tested
on a fresh messy recording.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
