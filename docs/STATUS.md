# Status (plain English)

*Updated by every research run. Last update: 2026-12-20 ~01:40 UTC (continuous run 84).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** tried "give pure waiting more time before alarming" to stop false alarms when an agent pauses.
- **Good:** false alarms on the pausing test fell from 2.06 to 0.81 per 100 steps.
- **Bad:** with a new test agent that mostly waits when it is stuck, fewer real problems were caught (92% -> 89%), and
  one practice set lost 1.7 points. Both broke the pass rules written down beforehand.
- **Decision:** not used. Pauses causing false alarms stays a known limit.
- **Next:** try the extra time only for a pause right at the start of a session.

**Three-app results (unchanged):** 93-96% of stuck sessions caught, 0.12-0.54 false alarms per 100 normal steps.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
