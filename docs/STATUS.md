# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~03:30 UTC (continuous run 85).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** gave extra time only to a pause right at the start of a session (before the agent does anything).
- **Result:** false alarms on the "agent pauses at the start" test fell from 2.06 to 0.81 per 100 steps; every other
  test (16 sets, including the patient agent) gave exactly the same numbers. So it is now switched on.
- **Honest caveat:** only one test set has such start pauses, so this is narrow evidence. Pauses in the middle of a
  session can still cause false alarms.
- **Next:** check how a patient agent (one that waits when stuck) does on the other two real apps.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
