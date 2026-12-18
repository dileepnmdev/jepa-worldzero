# Status (plain English)

*Updated by every research run. Last update: 2026-12-18 ~23:15 UTC (continuous run 71).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** checked what the detector misses on the two real apps, by how long the agent was actually stuck.
- **When the agent is stuck for 5 or more steps, the detector catches 97% (Datasette) and 98% (notes app).**
- On the notes app, almost every miss is a moment of only 1-2 steps where the agent moved on right away.
- On Datasette, "dead button" cases are a real weak spot (about 7 in 10 caught even when stuck 3+ steps): in the missed
  ones the agent barely presses the dead button and mostly goes around it, so the screen gives little sign of trouble.

**Next run:** start on a third real app of a different kind, to check the detector still works without changes.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
