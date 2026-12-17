# Status (plain English)

*Updated by every research run. Last update: 2026-12-17 ~21:40 UTC (continuous run 58).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** looked into why the detector misses "dead button" problems on the real app. The main cause is our test
data, not the detector:
- When buttons stop working, our test agent often types the page's address directly. That works, so the agent is no longer
  really stuck, but our recording still marks it as stuck until it gives up (30 of 40 such sessions).
- So the dead-button percentages on the real app (runs 47-57) are unreliable, in both directions. The other kinds of
  problems should not be affected.
- Also checked: the looser note-matching from run 55 caused no false alarms on 180 normal sessions.

**Next run:** fix the recording so a session stops counting as stuck once the agent gets to its goal another way, then
re-measure dead buttons.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
