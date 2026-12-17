# Status (plain English)

*Updated by every research run. Last update: 2026-12-17 ~19:50 UTC (continuous run 57).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tried comparing the agent's notes by letter groups as well as words, to catch paraphrases. It was tested
fairly (rule written down first, fresh recording) and **rejected**: it caught nothing extra.
- **Also learned:** on the new recording, reading the notes helped only a little (dead buttons 55% to 60%; last run 50%
  to 75%). When an agent rewords its goal freely, the notes help less, and the gain swings a lot between test sets.
- Nothing changed in the detector this run. No extra false alarms anywhere.

**Next run:** stop tuning the notes and look directly at why dead buttons get missed on the real app (diagnosis first,
then one fix decided in advance).

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
