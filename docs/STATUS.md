# Status (plain English)

*Updated by every research run. Last update: 2026-12-17 ~09:20 UTC (continuous run 52).*

**Summary of everything so far:** `docs/AGENT_STUCK_RESULTS.md`. **How to use the detector:** `docs/STUCK_DETECTOR.md`.

**This run:** planned the next big step, on paper first (`docs/INTENT_SIGNAL.md`).
- **The idea:** the detector's remaining misses are agents that look busy (pages change) but aren't getting anywhere.
  Screens can't show that; knowing what the agent is trying to do can. Most AI agents already write a short note
  before each action ("apply the filter status = Late"). If the detector may optionally read those notes, "the same
  goal for many steps while nothing gets done" becomes visible.
- **Fair test designed:** the test agent's notes come only from its own plan, never from whether the site is broken,
  with deliberate noise (reworded notes, switching goals), so the test can't be rigged.
- **Started building it:** the test agent can now write those notes; checked that this doesn't change what it does.

**Next run:** record fresh sessions with notes and test the new check against a pass/fail rule already written down.

**Needs you (one of these, it unblocks the learned model for busy websites):**
1. **Allow downloads from huggingface.co for this cloud environment.** It's a single approval:
   ask me "allow huggingface downloads" in the chat. It's free.
2. **Or run the V-JEPA 2 test on free Google Colab** (`notebooks/colab_train_vjepa2.ipynb`).
